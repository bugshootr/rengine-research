#!/data/data/com.termux/files/usr/bin/bash
# Porneste SearXNG pe http://127.0.0.1:8888. Lasa sesiunea deschisa;
# research.py il rulezi intr-o a doua sesiune Termux (glisezi din stanga -> New session).
cd "$(dirname "$0")/.."
export SEARXNG_SETTINGS_PATH="$(pwd)/searxng/settings.yml"
export SEARXNG_SECRET="$(cat "$HOME/.searxng_secret")"
termux-wake-lock 2>/dev/null || true   # Android sa nu opreasca Termux in fundal
cd "$HOME/searxng"
exec python searx/webapp.py
