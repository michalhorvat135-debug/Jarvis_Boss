#!/bin/bash
echo "♻️ Restarting Jarvis Ultra Backend..."
pkill -f "uvicorn BACKENDSERVER:app"
sleep 2
bash run.sh