#!/bin/sh
# Start kg/serve.py. AGENT_PUBLIC decides whether the LLM chat agent is offered:
#   AGENT_PUBLIC=1  pass AGENT_LITELLM_KEY through, so /api/agent works
#   anything else   blank the key (and the stub), so /api/agent/config reports
#                   "available": false and the page hides the assistant
# An empty-but-set variable matters: kg/agent/loop.py only falls back to a .env
# file for names that are NOT in the environment (and no .env is mounted anyway).
set -eu
if [ "${AGENT_PUBLIC:-0}" != "1" ]; then
    export AGENT_LITELLM_KEY=""
    export AGENT_STUB=""
    echo "entrypoint: AGENT_PUBLIC=${AGENT_PUBLIC:-0} -> agent disabled" >&2
else
    echo "entrypoint: AGENT_PUBLIC=1 -> agent enabled" >&2
fi
exec python /app/kg/serve.py --host 0.0.0.0 --port 8768 "$@"
