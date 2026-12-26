import os, re, sqlite3, sys
from pathlib import Path
root=Path(__file__).resolve().parent
db=sqlite3.connect(':memory:')
db.execute("create virtual table passages using fts5(file,body,tokenize='porter unicode61')")
library = Path(os.environ.get('MUSE_LIBRARY', root/'Extracted/Wikipedia')).expanduser()
files = sorted(library.glob('*/*.md'))
manuals = []
if library.resolve() == (root/'Extracted/Wikipedia').resolve():
    manuals = sorted((root/'Extracted/Manuals').glob('*/*.md'))
manual_names = {path.name for path in manuals}
files.extend(manuals)
for file in files:
    header, separator, article = file.read_text().partition('\n---\n')
    if not separator:
        article = header
    elif 'English Wikipedia ·' in header:
        article = re.split(r'^## (?:See also|References|External links)\s*$', article, maxsplit=1, flags=re.M)[0]
    if file.name in manual_names and article.count('.....') > 5:
        continue  # Contents and index pages
    if file.name in manual_names and len(article) <= 2900:
        db.execute('insert into passages values (?,?)', (file.name, article.strip()))
        continue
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
    (r'\b(?:earthquakes?|aftershocks?)\b', 'earthquake|aftershocks|after the shaking stops'),
    (r'\b(?:severe|heavy|life threatening) bleeding\b', 'life-threatening external bleeding|life-threatening bleeding'),
    (r'\b(?:clean|safe|potable|drinking|purify|treat|filter) water\b|\bwater\b.{0,40}\b(?:drink|drinkable|safe|potable)\b',
     'drinking water|water purification|potable water|water treatment|disinfecting water|boiling|filtration|disinfection'),
    (r'\b(?:disaster|emergency|catastrophe|crisis)\b', 'emergency|disaster'),
    (r'\b(?:city|urban|municipal)\b', 'urban|municipal|city'),
    (r'\b(?:blackout|power (?:is )?(?:out|off|went out|goes out)|no electricity|lost power)\b',
     'power outage|blackout|power failure'),
    (r'\b(?:leg|arm|wrist|ankle|bone) (?:is |was |looks |may be )?(?:broken|fractured)\b|\b(?:broken|broke|fractured) (?:my |a |his |her |their )?(?:bones?|leg|arm|wrist|ankle)\b',
     'bone fracture|fracture|splint|immobilization|broken bone|bone, muscle, and joint injuries'),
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
        if automatic and not title_match and not (practical and file in manual_names):
            # A single incidental body match is weak evidence in ordinary chat.
            matches = set(words).intersection(re.findall('[a-z0-9]+', passage))
            if len(matches) < 2 and coverage < 2 and matches.isdisjoint(title.split()):
                return 0
        bonus = 0
        if practical and file in manual_names:
            if re.search(r'\bearthquakes?\b', normalized) and 'aftershocks' in body.lower():
                bonus += 8
            if coverage and body.startswith(('Call\n', 'Care\n')):
                bonus += 12
            bonus += 12 + 4 * len(set(words).intersection(re.findall('[a-z0-9]+', body[:90].lower())))
        if practical and title_match:
            if re.search(r'\b(immobilization|first aid|aftershocks|hazards|emergency|precautions|preparedness)\b', body, re.I):
                bonus = 2
            if body.startswith(('**Figure caption**', '|')):
                bonus -= 8
        return -rank + 6 * coverage + (3 if practical else 8) * title_match + bonus

    # Reserve room for other articles when expansion introduces new topics.
    ranked = []
    counts = {}
    scored = [(score(row), row) for row in rows]
    for relevance, (file, body, _) in sorted(scored, key=lambda pair: pair[0], reverse=True):
        if not relevance:
            break
        if (groups or practical) and counts.get(file, 0) >= 3:
            continue
        ranked.append((file, body))
        counts[file] = counts.get(file, 0) + 1
        if len(ranked) == 8:
            break
    return ranked


def search(prompt, automatic=False, sources=None):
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
    # Reserve brief safety exceptions before longer general passages.
    notes = []
    flooding = re.search(r'\b(?:flood\w*|rising water|water is rising|water in (?:the |my )?basement)\b', prompt, re.I)
    if re.search(r'\b(?:generators?|carbon monoxide|co alarm|co detector)\b', prompt, re.I):
        notes.append('Generator_CO.md')
    if flooding:
        notes.append('Flood_Evacuation.md')
        if re.search(r'breaker|electric|basement|outlet|wiring|power', prompt, re.I):
            notes.append('Flood_Electrical.md')
        if re.search(r'drink|tap water|well water|water safe|water supply', prompt, re.I):
            notes.append('Flood_Drinking_Water.md')
    if re.search(r'earthquake|aftershock', prompt, re.I) and re.search(
            r'broken|fractur|injur|cannot move|can.t move|wheelchair|mobility', prompt, re.I):
        notes.append('CDC_Earthquake_Mobility.md')
    if 'Flood_Drinking_Water.md' not in notes and re.search(r'drinking water|safe water|water (?:safe|shortage|supply)', prompt, re.I):
        notes.append('CDC_Emergency_Water.md')
        if re.search(r'low|shortage|running out|ration|limited|scarce', prompt, re.I):
            notes.append('Red_Cross_Water_Supplies.md')
    reserved = manual_names.intersection(notes)
    for name in notes:
        if name in manual_names:
            row = db.execute('select body from passages where file=? limit 1', (name,)).fetchone()
            if row and len(row[0]) < 400:
                found[name,row[0]] = f'[{name}]\n{row[0]}'
                if sources is not None:
                    sources.append(name)
    # FEMA P-2064 splits earthquake instructions across PDF pages 10–11.
    # Include the preceding section with its own citation, within the budget.
    if ('FEMA_p010.md' in manual_names and 'FEMA_p011.md' in manual_names
            and re.search(r'earthquake|aftershock', prompt, re.I)
            and any(rows[0][0] == 'FEMA_p011.md' for rows in lists)):
        page = 'FEMA_p010.md'
        text = '\n'.join(row[0] for row in db.execute(
            'select body from passages where file=? order by rowid', (page,)))
        section = text.partition('\nEarthquake\n')[2].strip()
        if section and 'Do not run outside' in section and len(section) < 1500:
            found[page,section] = f'[{page}]\nEarthquake\n{section}'
            if sources is not None:
                sources.append(page)
    for i in range(max(map(len, lists), default=0)):
        for rows in lists:
            if len(rows)<=i: continue
            file,body=rows[i]
            # When targeted safety notes are available, avoid padding the
            # answer with articles matching only incidental words in the body.
            if automatic and file.startswith('Flood_') and file in manual_names and not flooding:
                continue
            if automatic and reserved and file not in manual_names:
                title = Path(file).stem.lower().replace('_', ' ')
                if not re.search(r'\b' + re.escape(title) + r'\b', prompt, re.I) and not any(
                        re.search(pattern, prompt, re.I) and title in terms.split('|')
                        for pattern, terms in concepts):
                    continue
            excerpt = f'[{file}]\n{body}'
            if sum(len(value)+2 for value in found.values())+len(excerpt)<=6100:
                found[file,body]=excerpt
                if sources is not None and file not in sources:
                    sources.append(file)
    return '\n\n'.join(found.values())

if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit('Usage: python3 muse_search.py "Question?"')
    if not files:
        raise SystemExit(f'No Markdown files under {library}/*/*.md')
    print(search(' '.join(sys.argv[1:])) or 'No matching passages.')
