#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! command -v python3.12 >/dev/null; then
  echo 'Installa Python 3.12 con brew install python@3.12 e riapri questo file.'
  exit 1
fi
# L’ambiente è separato sia da Python di sistema sia dall’editor.
base="$HOME/Library/Application Support/GE Football Analysis"
venv="$base/py312"
mkdir -p "$base"
if [ ! -x "$venv/bin/python" ]; then
  python3.12 -m venv "$venv"
fi
py="$venv/bin/python"
if ! cmp -s analisi/requirements.txt "$base/requirements-ge.txt" || ! "$py" analisi/server.py --test >/dev/null 2>&1; then
  echo 'Prima configurazione delle librerie GE. Serve la connessione Internet.'
  "$py" -m pip install -r analisi/requirements.txt
  "$py" -m pip check
  "$py" analisi/server.py --test
  cp analisi/requirements.txt "$base/requirements-ge.txt"
fi
exec "$py" analisi/server.py "$@"
