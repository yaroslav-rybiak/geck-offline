#!/bin/zsh
set -eu
cd "${0:A:h}"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
export MUSE_LIBRARY="$PWD/Extracted"
export OLLAMA_HOST=127.0.0.1:11434
export NO_PROXY=localhost,127.0.0.1
server=/Applications/Ollama.app/Contents/Resources/llama-server
model="$PWD/Muse-Glimmer-1.5-30B-abliterated-Mix-12G.gguf"
[[ -x $server && -r $model && -f muse_bridge.py && -d /Applications/AnythingLLM.app ]] || { echo 'Check Ollama, AnythingLLM and the Muse model in the project folder.'; exit 1; }
command -v ollama >/dev/null
python3 -B -c 'import muse_search as m; print(len(m.files), "documents including", len(m.manuals), "manual pages and guidance notes plus", len(m.guides), "additional guide files and", len(m.civilization), "Civilization pages"); assert m.files'
if [[ ${1:-} == --check ]]; then exit 0; fi
for port in 8001 8002; do
  if nc -z 127.0.0.1 "$port"; then echo "Port $port is in use. Stop the previous launcher first."; exit 1; fi
done
ready() { curl -fsS --max-time 2 "http://127.0.0.1:$1/$2" >/dev/null 2>&1; }
if ! ready 11434 api/tags; then
  open -g -a Ollama
  for i in {1..60}; do ready 11434 api/tags && break; sleep 1; done
fi
ready 11434 api/tags || { echo 'Ollama did not start.'; exit 1; }
if ! ollama show nomic-embed-local >/dev/null 2>&1; then
  [[ -r nomic-embed-text-v1.5.Q4_K_M.gguf ]] || { echo 'Missing Nomic GGUF.'; exit 1; }
  spec=$(mktemp "$PWD/.Modelfile.XXXXXX")
  echo 'FROM ./nomic-embed-text-v1.5.Q4_K_M.gguf' > "$spec"
  { ollama create nomic-embed-local -f "$spec"; } always { rm -f "$spec"; }
fi
if ollama ps | grep -q '^muse-12g:'; then ollama stop muse-12g; fi
cleanup() {
  if [[ -n ${bridge_pid:-} ]]; then kill "$bridge_pid" 2>/dev/null || true; fi
  if [[ -n ${model_pid:-} ]]; then kill "$model_pid" 2>/dev/null || true; fi
}
trap cleanup EXIT
trap 'exit 130' INT TERM HUP
"$server" --model "$model" --alias muse-fast --host 127.0.0.1 --port 8001 -c 16384 -np 1 -ngl 99 -fa on --jinja --reasoning-effort low -ctk f16 -ctv f16 --temp 1 --top-p 0.95 --top-k 64 &
model_pid=$!
for i in {1..120}; do kill -0 "$model_pid" || exit 1; ready 8001 health && break; sleep 1; done
ready 8001 health || { echo 'Muse startup timed out.'; exit 1; }
python3 -Bu muse_bridge.py &
bridge_pid=$!
for i in {1..30}; do kill -0 "$bridge_pid" || exit 1; ready 8002 v1/models && break; sleep 1; done
ready 8002 v1/models || { echo 'Bridge startup timed out.'; exit 1; }
open -a AnythingLLM
echo 'Use Generic OpenAI at http://127.0.0.1:8002/v1 with muse-fast. Keep this window open. Ctrl-C stops the bridge and model.'
while kill -0 "$model_pid" && kill -0 "$bridge_pid"; do sleep 2; done
