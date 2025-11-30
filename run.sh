#!/bin/bash
echo "🚀 Starting Jarvis Ultra Backend..."
cd "$(dirname "$0")"
pip install -r Requirements.txt --no-cache-dir
uvicorn BACKENDSERVER:app --host 0.0.0.0 --port 8000 --reload