# R&D caseworker prototype: kg/serve.py (static site + read-only /sparql + /api/*).
# The image holds only Python and the deps. Code (kg/) and every built artefact
# are bind-mounted read-only by docker-compose.yml, so a re-export or a code
# change needs `docker compose restart app`, not a rebuild.
#
# Build from the repo root context: docker compose -f deploy/docker-compose.yml build
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

COPY deploy/requirements.txt /tmp/requirements.txt
RUN pip install --root-user-action=ignore -r /tmp/requirements.txt && rm /tmp/requirements.txt

# uid/gid 1000 = harry on the host, so the bind-mounted files (0644) and the
# named volumes below are readable/writable without chown games.
RUN groupadd --gid 1000 app && useradd --uid 1000 --gid 1000 --no-create-home --shell /usr/sbin/nologin app \
 && mkdir -p /app/kg/cache /app/kg/out/agent \
 && chown -R app:app /app/kg/cache /app/kg/out/agent

COPY --chmod=0755 deploy/entrypoint.sh /usr/local/bin/entrypoint.sh

USER app
WORKDIR /app
EXPOSE 8768

HEALTHCHECK --interval=30s --timeout=5s --start-period=60s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8768/api/status', timeout=4)"]

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
