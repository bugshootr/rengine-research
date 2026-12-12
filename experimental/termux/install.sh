#!/data/data/com.termux/files/usr/bin/bash
# Instalare o singura data, in Termux (Android). Dureaza 15-40 de minute
# (unele pachete se compileaza pe telefon). Tine telefonul la incarcat.
set -e
cd "$(dirname "$0")/.."
PIPE="$(pwd)"

echo "== Pachete Termux"
pkg update -y
pkg install -y python git clang make rust binutils pkg-config \
    libxml2 libxslt libyaml openssl libffi termux-api
pkg install -y python-lxml 2>/dev/null || echo "(python-lxml nu e in repo; lxml se compileaza cu pip)"

echo "== Dependente pipeline"
pip install requests pyperclip
pip install trafilatura || echo "ATENTIE: trafilatura nu s-a instalat; extragerea HTML nu va merge, restul da."
# motorul v2 (deep): PDF-uri si subtitrari YouTube. Pe telefon motorul foloseste embeddings
# lexicale (fara model de 530 MB) si nu are Agent Reach.
pip install pypdf yt-dlp || echo "ATENTIE: pypdf/yt-dlp lipsesc; PDF-urile/subtitrarile vor fi marcate esuate."
pip install numpy 2>/dev/null || pkg install -y python-numpy || echo "(numpy lipseste: merge si fara, doar mai incet)"

echo "== SearXNG (fara Docker)"
cd "$HOME"
[ -d searxng ] || git clone --depth 1 https://github.com/searxng/searxng.git
cd searxng
pip install setuptools wheel pyyaml msgspec typing_extensions
pip install --use-pep517 --no-build-isolation -e .

echo "== Cheie secreta"
[ -f "$HOME/.searxng_secret" ] || python -c "import secrets; print(secrets.token_hex(32))" > "$HOME/.searxng_secret"

chmod +x "$PIPE/termux/"*.sh
echo
echo "Gata. Porneste SearXNG cu:  bash $PIPE/termux/start-searxng.sh"
