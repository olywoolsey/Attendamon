#!/bin/bash
set -e

echo "📦 Applying database migrations..."
uv run alembic upgrade head

echo "🛰️ Launching FastAPI..."
uv run fastapi run main.py --host 0.0.0.0 --port 8000