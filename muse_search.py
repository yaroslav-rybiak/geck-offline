import os, re, sqlite3, sys
from pathlib import Path
root=Path(__file__).resolve().parent
db=sqlite3.connect(':memory:')
db.execute("create virtual table passages using fts5(file,body,tokenize='porter unicode61')")
library = Path(os.environ.get('MUSE_LIBRARY', root/'Extracted/Wikipedia')).expanduser()
files = sorted(library.glob('*/*.md'))
for file in files:
    header, separator, article = file.read_text().partition('\n---\n')
    if not separator:
        article = header
    elif 'English Wikipedia ·' in header:
        article = re.split(r'^## (?:See also|References|External links)\s*$', article, maxsplit=1, flags=re.M)[0]
    paragraphs = article.split('\n\n')
    chunk=''
    pieces=[]
    for para in paragraphs:
        while len(para)>1350:
            end=para.rfind(' ',900,1350)
            if end<900: end=1350
            pieces.append(para[:end])
            para=para[end-150:]
        pieces.append(para)
    for para in pieces+['']:
        if chunk and (not para or len(chunk)+len(para)>1100):
            db.execute('insert into passages values (?,?)',(file.name,chunk.strip()))
            chunk=''
        if para:
            chunk+=para+'\n\n'
    if chunk.strip(): db.execute('insert into passages values (?,?)',(file.name,chunk.strip()))

stop=set('get me my we you scenario the a an in at of from on or and to was were are about what does how why is can for by which when that this it its our do have has with only using documents workspace supplied information each answer please provide give source cite'.split())
# Each rule adds one search concept, regardless of how many synonyms it has.
concepts = [
    (r'\b(?:clean|safe|potable|drinking|purify|treat|filter) water\b|\bwater\b.{0,40}\b(?:drink|drinkable|safe|potable)\b',
     'drinking water|water purification|potable water|water treatment|disinfecting water|boiling|filtration|disinfection'),
    (r'\b(?:disaster|emergency|catastrophe|crisis)\b', 'emergency|disaster'),
    (r'\b(?:city|urban|municipal)\b', 'urban|municipal|city'),
    (r'\b(?:blackout|power (?:is )?(?:out|off|went out|goes out)|no electricity|lost power)\b',
     'power outage|blackout|power failure'),
    (r'\b(?:leg|arm|wrist|ankle|bone) (?:is |was |looks |may be )?(?:broken|fractured)\b|\b(?:broken|broke|fractured) (?:my |a |his |her |their )?(?:bones?|leg|arm|wrist|ankle)\b',
     'bone fracture|fracture|splint|immobilization'),
    (r'\b(?:heart stopped|cardiac arrest|cpr)\b', 'cardiopulmonary resuscitation|cpr|cardiac arrest'),
]


def ranked_passages(question, automatic=False, practical=False):
    normalized = ' '.join(re.findall('[a-z0-9]+', question.lower())[:128])
    words = list(dict.fromkeys(w for w in normalized.split() if w not in stop and len(w)>1))[:48]
    if automatic:
        filler = set('hello hi thanks thank help tell write make need want know could would should think your there here today now like some more much after before about else any good'.split())
        words = [word for word in words if word not in filler]
    if not words:
        return []
    groups = [terms.split('|') for pattern, terms in concepts if re.search(pattern, normalized)]
    phrases = dict.fromkeys(words + [term for group in groups for term in group])
    query = ' OR '.join(f'"{term}"' for term in phrases)
    rows = db.execute('select file,body,bm25(passages,0.35,1) from passages '
                      'where passages match ? order by 3 limit 150', (query,)).fetchall()

    def score(row):
        file, body, rank = row
        title = Path(file).stem.lower().replace('_', ' ')
        passage = title + ' ' + body.lower()
        coverage = sum(any(term in passage for term in group) for group in groups)
        title_match = title in phrases or f' {title} ' in f' {normalized} '
        if automatic and not title_match:
            # A single incidental body match is weak evidence in ordinary chat.
            matches = set(words).intersection(re.findall('[a-z0-9]+', passage))
            if len(matches) < 2 and coverage < 2 and matches.isdisjoint(title.split()):
                return 0
        bonus = 0
        if practical and title_match:
            if re.search(r'\b(immobilization|first aid|aftershocks|hazards|emergency|precautions|preparedness)\b', body, re.I):
                bonus = 7
            if body.startswith(('**Figure caption**', '|')):
                bonus -= 8
        return -rank + 6 * coverage + 8 * title_match + bonus

    # Reserve room for other articles when expansion introduces new topics.
    ranked = []
    counts = {}
    scored = [(score(row), row) for row in rows]
    for relevance, (file, body, _) in sorted(scored, key=lambda pair: pair[0], reverse=True):
        if not relevance:
            break
        if groups and counts.get(file, 0) >= 3:
            continue
        ranked.append((file, body))
        counts[file] = counts.get(file, 0) + 1
        if len(ranked) == 8:
            break
    return ranked


def search(prompt, automatic=False):
    # Give each distinct problem a turn before filling the budget with
    # secondary matches. Keep the whole question for context across clauses.
    questions = []
    for line in prompt.splitlines():
        clauses = re.split(r'[,;.!?]+|\b(?:and|but)\b', line, flags=re.I)
        parts = [part.strip() for part in clauses if part.strip()]
        if len(parts) > 1:
            questions.extend(parts)
        questions.append(line)
    lists = []
    seen = set()
    practical = bool(re.search(r'what (?:can|should|do) (?:i|we) do|help me|what now', prompt, re.I))
    for question in list(dict.fromkeys(questions))[:24]:
        rows = ranked_passages(question, automatic, practical)
        if rows and rows[0] not in seen:
            seen.add(rows[0])
            lists.append(rows)
        if len(lists) >= 8:
            break
    found={}
    for i in range(max(map(len, lists), default=0)):
        for rows in lists:
            if len(rows)<=i: continue
            file,body=rows[i]
            excerpt = f'[{file}]\n{body}'
            if sum(len(value)+2 for value in found.values())+len(excerpt)<=6100:
                found[file,body]=excerpt
    return '\n\n'.join(found.values())

if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit('Usage: python3 muse_search.py "Question?"')
    if not files:
        raise SystemExit(f'No Markdown files under {library}/*/*.md')
    print(search(' '.join(sys.argv[1:])) or 'No matching passages.')
