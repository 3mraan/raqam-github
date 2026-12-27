#!/bin/sh
set -e
URL="https://github.com/__REPO__/releases/latest/download"
TMP="$(mktemp)"

case "$PREFIX" in
  *com.termux*)
    # Termux: Python is installed automatically
    command -v python3 >/dev/null 2>&1 || pkg install -y python </dev/null
    curl -fsSL "$URL/raqam.py" -o "$TMP"
    { echo "#!$(command -v python3)"; tail -n +2 "$TMP"; } > "$PREFIX/bin/raqam"
    chmod +x "$PREFIX/bin/raqam"
    rm -f "$TMP"
    echo "Done. Type: raqam"
    exit 0 ;;
esac

case "$(uname -s)-$(uname -m)" in
  Linux-x86_64) FILE=raqam-linux-x86_64 ;;
  Linux-aarch64|Linux-arm64) FILE=raqam-linux-aarch64 ;;
  Darwin-arm64) FILE=raqam-macos-arm64 ;;
  *) echo "Unsupported system: $(uname -sm)"; exit 1 ;;
esac

if [ "$(id -u)" = 0 ]; then BIN=/usr/local/bin; else BIN="$HOME/.local/bin"; fi
mkdir -p "$BIN"
curl -fsSL "$URL/$FILE" -o "$TMP"
chmod 755 "$TMP"
mv "$TMP" "$BIN/raqam"

case ":$PATH:" in
  *":$BIN:"*) echo "Done. Type: raqam" ;;
  *) echo "export PATH=\"$BIN:\$PATH\"" >> "$HOME/.profile"
     [ ! -f "$HOME/.bashrc" ] || echo "export PATH=\"$BIN:\$PATH\"" >> "$HOME/.bashrc"
     echo "Done. Open a new terminal and type: raqam" ;;
esac
