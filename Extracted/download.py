"""Download missing public guides for offline use. Leave existing copies intact."""
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parent

def download(item):
    key, url = item
    path = (root / key).with_suffix('.pdf' if url.endswith('.pdf') else '.html')
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        temporary = path.with_suffix('.part')
        subprocess.run(['curl', '--proto', '=https', '--max-time', '90', '-fsSL',
                        url, '-o', str(temporary)], check=True)
        temporary.replace(path)
    print(key, path.stat().st_size)

if __name__ == '__main__':
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(download, json.loads((root/'sources.json').read_text()).items()))
