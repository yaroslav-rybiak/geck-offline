"""Install pinned, local-only reference pages. No network access with --offline."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

import fitz

ROOT = Path(__file__).resolve().parent
LIBRARY = ROOT / 'Civilization'


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1048576), b''):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError(f'{path.name} differs from reviewed edition. Check publisher and manifest.')


def original(key, item, offline):
    path = LIBRARY / item['subject'] / (key + '.pdf')
    if path.exists() or offline:
        verify(path, item['sha256'])
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as folder:
            tmp = Path(folder) / path.name
            subprocess.run(['curl', '--proto', '=https', '--retry', '2', '--max-time',
                            '900', '-fsSL', item['url'], '-o', str(tmp)], check=True)
            verify(tmp, item['sha256'])
            os.link(tmp, path)
    return path


def numbers(spec):
    for part in spec.split(','):
        start, _, end = part.partition('-')
        yield from range(int(start), int(end or start) + 1)


def extract(page, key):
    # Use the PDF's native flow within columns. Keep aligned cells separate.
    lines = []
    width, height = page.rect.width, page.rect.height
    for block in page.get_text('dict', flags=fitz.TEXT_PRESERVE_WHITESPACE)['blocks']:
        for line in block['lines']:
            x, y, right, bottom = line['bbox']
            text = ''.join(s['text'] for s in line['spans']).strip()
            if not text or text.startswith('Access for free at openstax.org'):
                continue
            if key != 'EPA_Well' and (y < 0.055*height or y > 0.945*height):
                continue
            if key == 'NRCS_Irrigation' and y < 96:
                continue
            if key == 'NRCS_Irrigation' and page.number == 75 and x < 280 and 220 < y < 270:
                continue  # Stacked fractions have interleaved text objects.
            if lines and abs(y-lines[-1][1]) < 2 and x > lines[-1][2]+4:
                prev = lines.pop()
                text = prev[3] + ' | ' + text
                x = prev[0]
            lines.append((x, y, right, text))
    if key in ('USDA_Wood','USGS_Groundwater','SARE_Soils','NRCS_Irrigation'):
        mid = width * (0.47 if key == 'NRCS_Irrigation' else 0.5)
        if not any(x < mid-35 and r > mid+35 for x,y,r,t in lines):
            lines.sort(key=lambda row: (row[0] >= mid, row[1]))
    body = '\n'.join(row[3] for row in lines)
    if key == 'NRCS_Irrigation' and page.number == 75:
        body = body.replace('where:', 'Fg = Fn / Ea     Cg = Cn / Ea\nwhere:', 1)
    if key == 'NRCS_Irrigation' and page.number == 74:
        body = re.sub(r'(?<=in inches\):)\n.*?\nwhere:', '\nFn = ETc + Aw − Pe − GW − ∆SW\nwhere:', body, flags=re.S)
    if key == 'SARE_Soils':
        body = re.split(r'^(?:SOURCES|REFERENCES|FURTHER READING)\s*$', body, flags=re.M)[0]
    if body.count('.....') > 4:
        return ''
    return re.sub(r'([a-z])-\n([a-z])', r'\1\2', body).strip()


def install(key, item, offline):
    pdf = original(key, item, offline)
    subjects = {item['subject']: item['pages'], **item.get('additional', {})}
    with fitz.open(pdf) as doc:
        for subject, pages in subjects.items():
            folder = LIBRARY / subject / key
            folder.mkdir(parents=True, exist_ok=True)
            count = 0
            for n in numbers(pages):
                body = extract(doc[n-1], key)
                if len(body) < 100:
                    continue
                path = folder / f'{key}_p{n:03}.md'
                link = Path(os.path.relpath(pdf, folder)).as_posix()
                header = (f"{item['title']} · PDF page {n}\n{item['url']}\n{item['rights']}\n"
                          f"[Check original layout, warnings and equations]({link}#page={n})")
                tmp = path.with_suffix('.part')
                tmp.write_text(f'{header}\n---\n{body}\n', encoding='utf-8')
                tmp.replace(path)
                count += 1
            print(subject, key, count, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('keys', nargs='*', help='Publication IDs, default all')
    args = parser.parse_args()
    manifest = json.loads((ROOT/'civilization.json').read_text())
    for key in args.keys or manifest:
        install(key, manifest[key], args.offline)
