#!/bin/sh
# One command before each demo run: restore the clean memory snapshot (docs + telemetry + checkpoint,
# no corrections, no tickets) and restart EcoMind on http://localhost:8000
cd "$(dirname "$0")"
pkill -f "uvicorn app.server" 2>/dev/null; pkill -f "multiprocessing-fork" 2>/dev/null; sleep 2
SNAP=$(ls -t backups/cognee_clean_*.tgz 2>/dev/null | head -1)
if [ -n "$SNAP" ]; then
  rm -rf storage/cognee && tar xzf "$SNAP" -C storage && echo "Restored $SNAP"
else
  echo "No snapshot found, rebuilding memory (about 5 minutes)..." && .venv/bin/python -u -m scripts.reset_demo
fi
rm -f storage/tickets.json
nohup .venv/bin/uvicorn app.server:app --host 127.0.0.1 --port 8000 > storage/server.log 2>&1 &
for i in $(seq 1 60); do curl -s localhost:8000/api/tickets >/dev/null && break; sleep 1; done
echo "Economos is up: http://localhost:8000"
