#!/usr/bin/env bash
# start_server.sh - sets up a Python venv, installs requirements, initializes DB, and starts the Flask app

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

# Default venv dir
VENV_DIR=".venv"

echo "Using project root: $ROOT_DIR"

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment in $VENV_DIR..."
  python3 -m venv "$VENV_DIR"
fi

source "$VENV_DIR/bin/activate"

echo "Installing dependencies (this may take a moment)..."
pip install --upgrade pip >/dev/null
if [ -f requirements.txt ]; then
  pip install -r requirements.txt
else
  echo "Warning: requirements.txt not found. Continuing without installing packages."
fi

# Initialize database if init script exists
if [ -f init_data.py ]; then
  echo "Initializing database (init_data.py)..."
  python init_data.py || echo "init_data.py exited with non-zero status"
fi

echo "Starting Flask app (app.py) in background..."
# Start the app in background and redirect output to logs
nohup python app.py > server.log 2>&1 &
PID=$!
echo "Server started with PID $PID. Logs: $ROOT_DIR/server.log"

echo "Waiting for server to be available at http://localhost:8080..."
for i in {1..15}; do
  if curl -sSf http://localhost:8080 >/dev/null; then
    echo "Server is up. Opening in default browser..."
    # macOS open
    open http://localhost:8080 || true
    exit 0
  fi
  sleep 1
done

echo "Server did not respond within timeout. Check $ROOT_DIR/server.log for details."
exit 1
