#!/bin/sh
set -eu
if [ "$#" -ne 1 ] || [ ! -r "$1" ] || [ ! -f "$1" ]; then
    echo 'Usage: ./start-model.sh /path/to/chat-model.gguf' >&2
    exit 1
fi
server=${LLAMA_SERVER:-llama-server}
if ! command -v "$server" >/dev/null 2>&1; then
    echo 'Set LLAMA_SERVER to the path of your llama-server executable.' >&2
    exit 1
fi
exec "$server" --model "$1" --alias muse-fast --host 127.0.0.1 --port 8001 -c 16384 -np 1
