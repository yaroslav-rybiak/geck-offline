from pathlib import Path
from bs4 import BeautifulSoup
import json,fitz,re
root=Path(__file__).resolve().parent
def clean(s):return ' '.join(s.split())
for k,url in json.loads((root/'sources.json').read_text()).items():
    folder=root/k
    folder.mkdir(exist_ok=True)
    if url.endswith('.pdf'):
        d=fitz.open(folder.with_suffix('.pdf'))
        for n,p in enumerate(d,1):
            if n<12 or n>=446: continue
            title=next(t for level,t,start in reversed(d.get_toc()) if start<=n)
            blocks=[clean(b[4]).replace('••','•') for b in p.get_text('blocks',flags=fitz.TEXT_DEHYPHENATE) if b[6]==0]
            body='\n\n'.join(b for b in blocks if b and not b.isdecimal())
            if len(body)<100 or body.count('.....')>4:continue
            (folder/f'{folder.name}_p{n:03}.md').write_text(f'Sphere Association © 2018 · The Sphere Handbook · {title} · PDF page {n}\n{url}\n---\n{body}\n')
        continue
    soup=BeautifulSoup(folder.with_suffix('.html').read_bytes(),'html.parser')
    title=clean(soup.title.get_text())
    main=soup.select_one('main') or soup.select_one('article')
    if not main:print('missing',k,title);continue
    for tag in main.select('nav,script,style,aside,footer,.wb-inv,.visually-hidden,.sr-only'):tag.decompose()
    lines=[];skip=False
    for node in main.select('h2,h3,h4,h5,p,li,tr,summary,label'):
        if node.find_parent(['li','tr']):continue
        t=clean(node.get_text(' ',strip=True))
        if not t:continue
        if node.name=='h2':
            if t in ['Page details','Contact','Translated resources','Related','Acknowledgement','Sources']:break
            skip=t.rstrip(':') in ['Explore pages in','On this page','Contents']
        if skip:continue
        if node.name=='tr':t=' | '.join(clean(c.get_text(' ')) for c in node.select('th,td'))
        if node.name in ('h2','h3','h4','h5','summary'):t='## '+t
        if node.name=='li':t='- '+t
        lines.append(t)
    body='\n\n'.join(lines)
    print(k,len(body),body[:56])
    if len(body)>300:(folder/(folder.name+'.md')).write_text(f'{title}\n{url}\n---\n{body}\n')
