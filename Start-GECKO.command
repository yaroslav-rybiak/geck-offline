#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

exec python3 -Bu gecko.py --prefer-muse "$@"
