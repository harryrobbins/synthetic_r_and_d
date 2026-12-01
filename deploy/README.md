# Deploying the R&D caseworker prototype (rand.surprisingly.ltd)

Two containers on ms:

| service       | what                                                                                         | reachable at                                   |
|---------------|----------------------------------------------------------------------------------------------|------------------------------------------------|
| `app`         | `kg/serve.py`: the static site, read-only `POST /sparql`, `/api/embed_search`, `/api/agent`   | `http://app:8768` (compose), `127.0.0.1:8769` (host) |
| `cloudflared` | `tunnel run` with `TUNNEL_TOKEN`; profile `tunnel`, starts only when asked                   | outbound only                                   |

The image holds only Python 3.12 and the pinned deps (`requirements.txt`). The code (`kg/`) and every built artefact are
bind-mounted **read-only**, so after a code change, `kg/build.py` or `kg/export.py` you run `docker compose restart app`,
not a rebuild. The only writable paths are two named volumes: `search-cache` (query embeddings cache, sqlite) and
`agent-log` (the agent's question log, `kg/out/agent/*.jsonl`). The repo-root `.env` is **not** mounted; the app sees
only the variables listed in `docker-compose.yml`.

LiteLLM: `app` joins the external `ai-proxy-net` network and calls `http://litellm:4000` (the `litellm` container
from `~/containers/ai-proxy`). Override with `LITELLM_PROXY_API_BASE` in `.env`. The Tailscale URL
`https://mini-harry.tail36fd5.ts.net` is **not** reachable from inside containers on ms (connection refused), so
keep the default here.

## 1. Build the artefacts (on the host, not in Docker)

They are not in git. Check they exist; if not, build them (the export takes several minutes):

```sh
ls kg/out/store caseworker/site/index.html caseworker/site/data/search_vectors.bin
uv run kg/build.py      # -> kg/out/store
uv run kg/export.py     # -> caseworker/site/
```

Also needed (in git): `kg/`, `claims/`, `fingerprint/wikiconcepts/explorer/data/`, `data/sic/`, and the directories
`kg/cache/` and `kg/out/agent/` must exist (they are volume mount points inside the read-only `kg` mount):
`mkdir -p kg/cache kg/out/agent`.

## 2. Configure

```sh
cd deploy
cp .env.example .env && chmod 600 .env
$EDITOR .env
```

- `LITELLM_PROXY_API_KEY` – virtual key for semantic search (embeddings).
- `AGENT_LITELLM_KEY` – the separate, budget-capped ($10) virtual key for the chat agent.
- `AGENT_PUBLIC` – `0` (default): the deploy does not offer the agent. The entrypoint blanks `AGENT_LITELLM_KEY`, so
  `/api/agent/config` reports `"available": false` and the page hides the assistant. `1`: offer it. Only set `1` with
  Cloudflare Access in front (section 5).
- `TUNNEL_TOKEN` – from step 4.

`deploy/.env` is git-ignored (the repo's `.env` rule covers it).

## 3. Build and run locally

```sh
cd deploy
docker compose build
docker compose up -d app          # app only; the tunnel is NOT started
docker compose ps                 # wait for (healthy)

curl -s http://127.0.0.1:8769/api/status
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8769/index.html
curl -s -X POST --data 'SELECT (COUNT(*) AS ?n) WHERE { ?s ?p ?o }' http://127.0.0.1:8769/sparql
curl -s http://127.0.0.1:8769/api/agent/config | head -c 120      # "available": false unless AGENT_PUBLIC=1
curl -s 'http://127.0.0.1:8769/api/embed_search?q=site%20diary&k=3'
```

Logs: `docker compose logs -f app`. Stop: `docker compose down` (the named volumes stay; add `-v` to drop them).

## 4. Create the tunnel and public hostname (Cloudflare dashboard)

There is no `cloudflared` CLI or `~/.cloudflared` cert on ms, so use the dashboard (remotely managed tunnel, like the
other stacks here). **Do step 5 (Access) before step 4c**, so the hostname is never live without a login in front.

1. Cloudflare dashboard → **Zero Trust → Networks → Tunnels → Create a tunnel** → type **Cloudflared** → name it
   e.g. `rand-caseworker` → Save.
2. On the "Install and run connector" page pick **Docker**; copy only the token (the long string after `--token`)
   into `deploy/.env` as `TUNNEL_TOKEN=...`. Do not run the command it shows.
3. **Public Hostname** tab → **Add a public hostname**: subdomain `rand`, domain `surprisingly.ltd`, path empty,
   service type **HTTP**, URL `app:8768`. Save. Cloudflare creates the proxied CNAME `rand → <tunnel-id>.cfargotunnel.com`.
4. Start it:

   ```sh
   cd deploy
   docker compose --profile tunnel up -d      # or set COMPOSE_PROFILES=tunnel in .env, then `docker compose up -d`
   docker compose logs cloudflared | grep -i 'registered tunnel connection'
   ```

5. Open https://rand.surprisingly.ltd in a private window: you should get the Access login first, then the site.

## 5. Put Cloudflare Access in front (strongly recommended)

Do not publish this without Access. Reasons:

- **Paid LLM endpoint.** `POST /api/agent` spends real money on every question (up to $0.50 each, against a separate
  key with a $10 budget). Anyone who finds the URL could drain it in minutes. `/api/embed_search` also makes paid
  embedding calls (rate-limited in code to 20 new queries a minute, but still open).
- **SPARQL endpoint.** `POST /sparql` runs arbitrary read-only SPARQL over the whole graph. Updates are refused, but
  an expensive query can tie up the server, and the full dataset can be pulled out.
- **It looks like a government service.** The site is styled like a GOV.UK/HMRC caseworker tool. It carries a
  prototype banner ("Synthetic test data only… Not a real HMRC service"), but out of context, or in a screenshot, it
  can still pass for a real HMRC system. Keep it to people you have invited.

Steps (Zero Trust dashboard):

1. **Zero Trust → Settings → Authentication → Login methods**: make sure **One-time PIN** is enabled (or add your
   identity provider, e.g. Google or GitHub).
2. **Zero Trust → Access → Applications → Add an application → Self-hosted.**
   - Application name `R&D caseworker prototype`; session duration e.g. 24 h.
   - Public hostname: subdomain `rand`, domain `surprisingly.ltd`, path empty (covers the whole site, including
     `/api/*` and `/sparql`).
   - Identity providers: One-time PIN (and/or your IdP); tick "Instant auth" if there is only one.
3. Add a policy: name `invited`, action **Allow**, include **Emails** → the addresses you want (or **Emails ending
   in** → `@yourdomain`). Do not use "Everyone".
4. Save. Check in a private window that you get the Cloudflare login page before the site, and that
   `curl -s -o /dev/null -w '%{http_code}' -X POST https://rand.surprisingly.ltd/sparql` returns 302/403, not 200.

Optional extras:

- **Keep the agent off** (`AGENT_PUBLIC=0`, the default) until Access is confirmed, then switch to `1` and
  `docker compose up -d app` to recreate the container.
- **Per-IP rate limit**: dashboard → `surprisingly.ltd` → **Security → WAF → Rate limiting rules → Create rule**:
  "If incoming requests match" *Hostname equals `rand.surprisingly.ltd`* **and** *URI Path starts with `/api/agent`*
  (add a second rule for `/sparql` and `/api/embed_search` if you like); characteristics: IP; e.g. 10 requests per
  1 minute; action Block for 10 minutes. (The Free plan allows one rule with a 10 s period; pick the `/api/agent`
  path for it.)

## Updating

| change                                   | do                                                      |
|------------------------------------------|---------------------------------------------------------|
| code in `kg/`, re-export, rebuilt store  | `docker compose restart app`                            |
| `requirements.txt` / `Dockerfile`        | `docker compose build && docker compose up -d app`      |
| `.env` values                            | `docker compose up -d app` (recreates with new env)     |
| take it offline                          | `docker compose stop cloudflared` (app keeps running)   |

Notes:

- `Store.read_only` opens the RocksDB store on a read-only bind mount (tested). It sees a snapshot: after
  `kg/build.py` rewrites the store, restart `app`.
- The tunnel ingress is `http://app:8768`; the host port (`APP_PORT`, default 8769, loopback only) is just for checks.
  The development server on `100.83.50.97:8768` (Tailscale) is separate and unaffected.
- Subnets `10.217.1.0/24` and `10.217.2.0/24` are set explicitly because ms has used up Docker's default pools
  (other stacks use 10.213–216.x).
