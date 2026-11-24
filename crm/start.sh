#!/usr/bin/env bash
# Start the BusinessSimplifier Lead CRM (local only).
# Usage:  ./start.sh          (port 8765)
#         ./start.sh 9000     (custom port)
cd "$(dirname "$0")"
PORT="${1:-8765}"

echo ""
echo "  Starting the Lead CRM…"
echo "  It will open in your browser at http://127.0.0.1:$PORT"
echo ""

# open the browser shortly after the server starts
( sleep 2; open "http://127.0.0.1:$PORT" >/dev/null 2>&1 || true ) &

exec python3 app.py --port "$PORT"
