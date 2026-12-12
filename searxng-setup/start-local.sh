#!/bin/bash
# Porneste SearXNG local (fara Docker, fara admin) pe http://127.0.0.1:8888
cd "$(dirname "$0")"
export SEARXNG_SETTINGS_PATH="$(pwd)/settings-local.yml" PYTHONPATH="$(pwd)" PYTHONIOENCODING=utf-8
exec ./.venv/Scripts/python.exe -m searx.webapp
