from pathlib import Path
import fitz

root = Path(__file__).resolve().parent
for pdf in root.glob('*.pdf'):
    folder = root / pdf.stem
    folder.mkdir(exist_ok=True)
    with fitz.open(pdf) as doc:
        for page in doc:
            n = page.number + 1
            lines = [l for b in page.get_text('dict', flags=0)['blocks'] for l in b['lines']
                     if l['dir'][0] > .9]
            split = 444 if pdf.stem == 'Canadian_Red_Cross' else page.rect.width / 2
            columns = not any(l['bbox'][0] < split-60 and l['bbox'][2] > split+60 for l in lines)
            blocks = []
            for right in range(1 + columns):
                for line in lines:
                    x,y,_,_ = line['bbox']
                    if columns and (x >= split) != right:
                        continue
                    value = ''.join(s['text'] for s in line['spans']).strip()
                    if value:
                        blocks.append(value)
            body = '\n\n'.join(b for b in blocks if b)
            if body:
                (folder / f'{pdf.stem}_p{n:03}.md').write_text(f'{pdf.name} · PDF page {n}\n---\n{body}\n')
