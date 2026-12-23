#!/bin/bash
# Launcher for the upstream video editor. Leaves the offline edition independent.
set -eu
cd "$(dirname "$0")/.."
export PATH="/opt/homebrew/opt/ffmpeg-full/bin:/usr/local/opt/ffmpeg-full/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
fail() {
  printf '%s\n' "$1" "Puoi usare GE/GE_Football_Analysis.html anche senza il modulo video avanzato."
  exit 1
}
python=""
for candidate in python3.12 python3.13 python3.11 python3; do
  if command -v "$candidate" >/dev/null && "$candidate" -c 'import sys, tkinter; assert sys.version_info >= (3,11)' 2>/dev/null; then
    python="$candidate"
    break
  fi
done
[ -n "$python" ] || fail "Il modulo video richiede Python 3.11 o superiore con Tk."
for executable in ffmpeg ffprobe; do
  command -v "$executable" >/dev/null || fail "Manca $executable. Installa FFmpeg con ffprobe."
done
if [ ! -x .venv-ge/bin/python ]; then
  "$python" -m venv .venv-ge
fi
if ! .venv-ge/bin/python -c 'import fastapi, uvicorn' 2>/dev/null; then
  printf '%s\n' "Prima apertura. Installazione di FastAPI e Uvicorn nell’ambiente isolato .venv-ge."
  .venv-ge/bin/python -m pip install -r requirements.txt
fi
exec .venv-ge/bin/python run.py
