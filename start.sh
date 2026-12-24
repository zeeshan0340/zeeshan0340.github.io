#!/bin/sh
set -eu
cd "$(dirname "$0")"
if command -v python3 >/dev/null && python3 -I -c 'import sys; sys.exit(sys.version_info[:2] < (3, 10))'; then
    exec python3 -I source/run.py
fi
echo 'Python 3.10 or newer is needed for Django. Opening the offline portfolio instead.'
if command -v open >/dev/null; then
    exec open Zeeshan_Portfolio.html
elif command -v xdg-open >/dev/null; then
    exec xdg-open Zeeshan_Portfolio.html
else
    echo 'Open Zeeshan_Portfolio.html in your web browser.'
fi
