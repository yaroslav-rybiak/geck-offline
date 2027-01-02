import os, re, sqlite3, sys
from pathlib import Path
from typing import NamedTuple
root=Path(__file__).resolve().parent
db=sqlite3.connect(':memory:')
db.execute("create virtual table passages using fts5(file,body,tokenize='porter unicode61')")
library = Path(os.environ.get('MUSE_LIBRARY', root/'Extracted/Wikipedia')).expanduser()
if library.resolve() == (root/'Extracted').resolve():
    library = root/'Extracted/Wikipedia'
def installed(category, pattern='*/*.md'):
    local = list((root/'Extracted'/category).glob(pattern))
    names = {p.name for p in local}
    bundled = (root/'Library'/category).glob(pattern)
    return sorted(local + [p for p in bundled if p.name not in names])


files = sorted(library.glob('*/*.md'))
manuals = []
if library.resolve() == (root/'Extracted/Wikipedia').resolve():
    manuals = installed('Manuals')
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

collections = ('Practical', 'Regional', 'Medical', 'Reference', 'Community', 'Survival')
guides = []
if library.resolve() == (root/'Extracted/Wikipedia').resolve():
    for category in collections:
        guides.extend(installed(category))
files.extend(guides)
personal_names = {p.name for p in manuals if p.parent.name == 'Personal'}
field_names = {p.name for p in guides if p.parent.parent.name == 'Survival'}
community = {p.name for p in guides if p.parent.parent.name == 'Community'}
db.create_function('community_guide', 1, community.__contains__)
civilization = []
if library.resolve() == (root/'Extracted/Wikipedia').resolve():
    civilization = installed('Civilization', '*/*/*.md')
files.extend(civilization)
db.execute("create virtual table technical using fts5(subject UNINDEXED,file UNINDEXED,body,tokenize='porter unicode61')")
editions = {}
for path in civilization:
    header, _, body = path.read_text().partition('\n---\n')
    editions[path.name] = header.split('\n')[0]
    # Overlap at line boundaries to retain local qualifications and units.
    lines = body.splitlines(keepends=True)
    start = 0
    while start < len(lines):
        end = start + 1
        size = len(lines[start])
        while end < len(lines) and size + len(lines[end]) <= 1100:
            size += len(lines[end])
            end += 1
        # Keep an equation with its variable definitions when the normal
        # boundary lands on the 'where' line or inside the definitions.
        if any(line.strip().lower() == 'where:' for line in lines[max(start,end-6):end+1]):
            while end < len(lines) and size + len(lines[end]) <= 1600:
                size += len(lines[end])
                end += 1
        excerpt = ''.join(lines[start:end]).strip()
        if excerpt:
            db.execute('insert into technical values (?,?,?)',
                       (path.parent.parent.name, path.name, excerpt))
        if end == len(lines):
            break
        start = max(start + 1, end - 2)
if len({p.name for p in files}) != len(files):
    raise ValueError('Duplicate citation filenames in library')
db.execute("create virtual table guides using fts5(file,body,tokenize='porter unicode61')")
for path in guides:
    raw = path.read_text()
    body = raw.partition('\n---\n')[2] or raw
    chunk = ''
    for paragraph in body.split('\n\n') + ['']:
        if chunk and (not paragraph or len(chunk)+len(paragraph)>900 or paragraph.startswith('## ')):
            db.execute('insert into guides values (?,?)', (path.name,chunk.strip()))
            chunk=''
        if paragraph:
            chunk+=paragraph+'\n'

# Field guides are short, single procedures. Select them before the technical
# fallback so e.g. "fall through ice" cannot be routed to a soil textbook.
field_topics = [
    (
        r'\b(?:house|home|building|apartment|kitchen|room|garage) (?:is |caught |on |is on )?fire\b|'
        r'(?:fire|smoke) (?:starts? |started |spreading )?in (?:the |our |my |a )?(?:house|home|apartment|kitchen|building)|'
        r'escape (?:a |the )?(?:fire|burning building)',
        'Home_fire_escape'),
    (
        r'(?:severe|heavy|life.threatening|uncontrolled|stop|profuse) (?:external )?bleeding|'
        r'bleeding (?:heavily|badly|a lot|profusely)|'
        r'blood (?:is )?(?:spurting|gushing)|tourniquet',
        'Severe_bleeding'),
    (
        r'heat ?(?:stroke|exhaustion|illness)|(?:confus|slurr|dizz)\w*.{0,40}(?:heat|hot sun)',
        'Heat_illness'),
    (r'\b(?:scald(?:ed|s)?|burn(?:ed|t)? (?:my|his|her|our|skin)|(?:treat|cool|thermal|bad|minor|severe|first aid for) (?:a |the )?burns?|burn first aid|(?:a|the|my) burn|burn(?:ed|t) (?:by|on|with))\b', 'Burn_first_aid'),
    (r'\b(?:wound care|cuts? and (?:scrapes|grazes)|cut (?:my|his|her) (?:hand|finger|arm|leg|foot))\b|'
     r'\b(?:clean|wash|treat|disinfect|dress|bandage|care for|infected)\w*.{0,30}\b(?:cut|wound|scrape|graze)s?\b', 'Wound_care'),
    (r'\bsplint(?:ing|s)?\b|(?:broke|fractur|injur)\w*.{0,16}\b(?:wrist|forearm)\b', 'Limb_splint'),
    (r'\b(?:medical evacuation|medevac|injured hiker|wilderness evacuation|evacuate an? injured)\b|'
     r'(?:injur|hurt|broke|rescue|evacuat)\w*.{0,50}(?:trail|backcountry|wilderness|mountains|cannot walk|can.t walk)|'
     r'(?:hik\w*|trail|backcountry|wilderness).{0,45}(?:evacuat|injur|cannot walk|can.t walk)', 'Wilderness_evacuation'),
    (r'\b(?:snow (?:shelter|trench|cave|windbreak)|quinzhee|igloo)s?\b|shelter.{0,25}\bsnow\b', 'Snow_shelter'),
    (r'\b(?:debris (?:shelter|hut)|leaf hut|natural shelter|lean.to)\b|'
     r'(?:shelter|overnight|camp|sleep).{0,46}(?:no |without |don.t have |lack ).{0,25}(?:tarp|tent|tools|gear|equipment)|'
     r'(?:no |without ).{0,20}(?:tent|tarp|gear|tools).{0,35}shelter', 'Debris_shelter'),
    (r'\b(?:dry area|dry terrain|arid|desert|dry country|drought|dry region)\b.{0,45}(?:drinking|water|thirst)|'
     r'(?:find|locate|obtain|source|get|out of).{0,24}\bwater\b.{0,42}\b(?:dry|arid|desert|drought|no rain|hasn.t rained)\b', 'Dry_country_water'),
    (r'\b(?:catch|harvest|collect|drink|treat|use|purify)\w*.{0,30}\brain(?: ?water)?\b|'
     r'\brain ?water\b.{0,35}(?:safe|drink|catch|collect|harvest|purif|treat)', 'Rain_collection'),
    (r'\b(?:navigat\w*|direction|north|find my way|orient\w*).{0,32}\b(?:without|no|lost|don.t have)\b.{0,24}(?:compass|equipment|gear|gps|map)|'
     r'\b(?:without|no|lost|don.t have)\b.{0,20}\b(?:compass|gps|map)\b.{0,42}(?:navigat|direction|find north|orient)|'
     r'\b(?:polaris|north star|shadow stick|natural navigation|navigate by (?:the )?(?:sun|stars))\b', 'Natural_navigation'),
    (r'\b(?:terrain (?:reading|interpretation)|read(?:ing)? (?:the )?terrain|contour (?:lines?|intervals?)|topo(?:graphic|graphical)? maps?)\b', 'Terrain_reading'),
    (r'\b(?:catch(?:ing)? (?:a |some )?fish|fish(?:ing)? from (?:the )?(?:bank|shore)|shore fishing|go fishing|fishing (?:rig|basics|line|knot)|bobber|clinch knot|how (?:do i|can i|to) fish)\b', 'Shore_fishing'),
    (r'\b(?:forag(?:e|ing)|wild (?:food|plants?|fruit|berries|greens)|(?:edible|poisonous|toxic) (?:berries|plants?|greens)|mushrooms?|toadstools?)\b|'
     r'\b(?:eat|edible|safe|poisonous)\b.{0,32}\b(?:berries|berry|plant|leaves)\b', 'Wild_food'),
    (r'(?:sharpen|hone|maintain|care for|dull)\w*.{0,30}\b(?:knife|knives|blade)\b|knife (?:maintenance|care|sharpening)|whetstone', 'Knife_care'),
    (r'\b(?:cordage|reverse wrap|twist\w* (?:plant )?fib(?:re|er)s)\b|(?:make|weave|braid|twist).{0,22}\b(?:rope|cord|string|twine)\b', 'Plant_cordage'),
    (r'(?:repair|mend|fix|sew|patch|torn|ripped|broken).{0,35}\b(?:pack|backpack|strap|webbing|buckle|gear|equipment)\b|'
     r'(?:strap|backpack|buckle|gear|equipment).{0,25}(?:repair|ripped|torn|broke|tear)', 'Gear_repair'),
    (r'\b(?:sheet bend|half hitch(?:es)?|camp(?:ing)? knots?|join (?:two )?(?:cords|ropes)|tie (?:a )?(?:rope|line) to (?:a )?(?:post|tree))\b', 'Camp_knots'),
    (r'(?:keep|preserv\w*|stor\w*).{0,22}food.{0,30}without (?:a |an )?(?:fridge|refrigerat\w*|electricity|power)|'
     r'\b(?:pantry storage|root cellar|shelf.stable food|food storage without power)\b', 'Pantry_storage'),
    (r'(?:dry|dehydrat|preserv)\w*.{0,25}\b(?:fruits?|apples?|pears?|plums?)\b|sun[ -]dry|'
     r'(?:preserv\w*|stor\w*).{0,22}food.{0,30}without (?:a )?(?:fridge|refrigeration|electricity|power)', 'Fruit_drying'),
    (r'\b(?:off.grid cook\w*|camp cooking|cooking outdoors|cook\w* (?:over|on) (?:a )?(?:campfire|camp stove))\b|'
     r'\b(?:reheat|heat|warm|cook)(?:ing)? (?:up )?(?:a |an |the |my |our |some |these )?'
     r'(?:can of|tin of|canned|tinned|sealed can|baked beans|beans|soup|chili|stew|meal|food)\b|'
     r'cook\w*.{0,40}(?:without (?:power|electricity|gas)|power outage|blackout|no power|off.grid)|'
     r'(?:power outage|no power|without electricity|blackout).{0,40}cook', 'Off_grid_cooking'),
    (r'(?:maintain|mend|repair|patch|sew|dry|layer|wash)\w*.{0,32}\b(?:clothing|clothes|shirt|jacket|trousers|pants|layers)\b|'
     r'\b(?:clothing (?:maintenance|repair|layers)|layering (?:clothes|clothing)|dress (?:for|in) (?:the )?cold)\b', 'Clothing_care'),
    (r'(?:care|maintain|repair|clean|dry|lace|wet|soaked)\w*.{0,30}\b(?:boots?|footwear|shoes?)\b|'
     r'\b(?:boots?|footwear|shoes?)\b.{0,28}(?:care|maintenance|wet|soaked|dry|clean|rub|lace)', 'Boot_care'),
    (r'\brip (?:current|tide)s?\b|\briptides?\b', 'Rip_current'),
    (r'\bcapsiz\w*|(?:kayak|canoe|boat).{0,25}(?:flip|tip|overturn|swamp)', 'Capsize'),
    (r'\bplbs?\b|personal locator beacons?|406 mhz beacon', 'Personal_locator_beacon'),
    (
        r'\b(?:grizzly|bear)s?\b.{0,38}(?:attack|charg|encounter|follow|stalk|approach|chase|nearby|outside|in (?:my |our )?camp)|'
        r'(?:meet|see|avoid|escape|encounter|attack|approach|surprise|survive).{0,36}\b(?:grizzly|bear)s?\b',
        'Bear_encounter'),
    (
        r'(?:bucket|emergency|temporary|makeshift) toilet|(?:sewer|sewage).{0,32}(?:down|outage|off|fail)|'
        r'toilet.{0,40}(?:without water|no water|flush|sewer|outage)',
        'Emergency_toilet'),
    (r'\bfire extinguishers?\b', 'Extinguisher_use'),
    (
        r'\b(?:fall|fell|fallen|break|broke|gone|go|went|slip)\w* (?:in|through|into) (?:the |thin |lake )*ice\b|'
        r'ice (?:gave way|broke beneath)|ice self[ -]rescue',
        'Ice_self_rescue'),
    (
        r'hypothermia|(?:soak\w*|wet|drenched).{0,55}(?:cold|freezing|warm|shiver|clothes)|'
        r'(?:cold|freezing|warm|shiver).{0,55}(?:wet|soaked|drenched)|'
        r'(?:stay|keep|get) warm (?:outside|outdoors|without (?:a )?fire)',
        'Cold_exposure'),
    (
        r'\blost\b.{0,40}(?:hik|trail|forest|woods|wilderness|mountain|backcountry|bush)|'
        r'(?:hik\w*|trail|forest|woods|wilderness|backcountry).{0,40}\blost\b|'
        r'lost (?:my|our) way|signal\w* (?:for |a |an )?(?:help|rescue|sos|helicopter|aircraft|plane)|'
        r'(?:whistle|mirror).{0,30}(?:rescue|signal|help)',
        'Lost_and_signalling'),
    (
        r'\btarp\b|(?:make|build|erect|improvise|emergency|survival|outdoor|wilderness|pitch)\w* (?:a |an |temporary |rain |survival |emergency )*shelter\b|'
        r'(?:sleep|overnight|camp).{0,35}without (?:a )?tent',
        'Tarp_shelter'),
    (r'\bbowline\b', 'Bowline'),
    (
        r'\bcompass\b.{0,40}(?:bearing|map|declination|navigat)|'
        r'(?:use|bearing|map|navigat\w*).{0,40}\bcompass\b|'
        r'(?:take|follow|find) a bearing',
        'Compass_bearing'),
    (
        r'(?:cross\w*|ford\w*)\b.{0,36}\b(?:river|creek|stream)\b|'
        r'\b(?:river|creek|stream)\b.{0,36}\b(?:cross\w*|ford)\b',
        'River_crossing'),
    (
        r'\b(?:stream|creek|river|lake|backcountry|pond)\b.{0,45}\b(?:drink\w*|filter\w*|boil\w*|purif\w*|potable|disinfect\w*)\b|'
        r'\b(?:drink\w*|filter\w*|treat\w*|purif\w*|boil\w*|disinfect\w*|potable|safe water)\b.{0,45}\b(?:stream|creek|river|lake|pond)\b',
        'Stream_water'),
    (
        r'\bbears?\b.{0,40}(?:food|smell|storage|canister|locker|hang|garbage)|'
        r'(?:food|trash|garbage|scented|toiletries).{0,45}\bbears?\b',
        'Bear_food_storage'),
    (
        r'\bcat ?holes?\b|wag bags?|(?:poop|toilet|human waste|bathroom|defecate).{0,40}(?:outdoors|woods|wild|camp|hik|backcountry)|'
        r'(?:camp|hik|backcountry|trail).{0,40}(?:toilet|poop|human waste|bathroom)',
        'Outdoor_sanitation'),
    (
        r'(?:pack|gear|kit|bring|take|carry|checklist|essentials|turnaround time).{0,40}\bhik(?:e|ing)\b|'
        r'\bhik(?:e|ing)\b.{0,40}(?:pack|gear|kit|bring|carry|checklist|essentials|turnaround time)|'
        r'ten essentials',
        'Day_hike_kit'),
]

# Only suppress an overlapping background article when its own procedure
# is present. Other hazards in a mixed question still need their references.
field_replacements = {
    'boiling': ('Stream_water.md', 'Dry_country_water.md', 'Rain_collection.md', 'Burn_first_aid.md'),
    'drinking water': ('Dry_country_water.md', 'Rain_collection.md'),
    'water purification': ('Dry_country_water.md', 'Rain_collection.md'),
    'burn': ('Burn_first_aid.md',),
    'wound': ('Wound_care.md',),
    'rope': ('Camp_knots.md', 'Plant_cordage.md'),
    'compass': ('Compass_bearing.md', 'Natural_navigation.md'),
    'tent': ('Campfire.md', 'Tarp_shelter.md', 'Debris_shelter.md', 'Snow_shelter.md'),
    'fire extinguisher': ('Extinguisher_use.md',),
    'bleeding': ('Severe_bleeding.md',),
    'heat wave': ('Heat_illness.md',),
}


def field_guides(prompt):
    if not field_names:
        return []
    query = ' '.join(prompt.lower().split())
    names = [stem for pattern, stem in field_topics if re.search(pattern, query)]
    if re.search(r'\b(?:ate|eaten|swallowed|ingested|tasted|poisoning|ingestion)\b', query) and re.search(
            r'\b(?:mushrooms?|toadstools?|plants?|berries|berry|leaves|wild greens)\b', query):
        names.insert(0, 'Wild_food_poisoning')
    if 'Limb_splint' in names and re.search(r'\b(?:leg|shin|thigh|spine|neck|back|pelvis|femur)\b', query) and not re.search(
            r'\b(?:arm|wrist|forearm)\b', query):
        names.remove('Limb_splint')
    if 'Natural_navigation' in names and 'Compass_bearing' in names:
        names.remove('Compass_bearing')
    if 'Tarp_shelter' in names and ('Snow_shelter' in names or (
            'Debris_shelter' in names and not re.search(r'\b(?:with|using|only|have just) (?:a )?tarp\b', query))):
        names.remove('Tarp_shelter')
    if 'Ice_self_rescue' in names and 'Cold_exposure' not in names:
        names.append('Cold_exposure')

    ignition = re.search(
        r'\b(?:ferro(?:cerium)? ?rod|fire ?steel|flint (?:and|&) steel|bow[ -]drill|friction fire|fire[ -]?making|fire[ -]?starting|firelighting|tinder|kindling)\b', query)
    build = re.search(
        r'\b(?:mak(?:e|ing)|start(?:ing)?|build(?:ing)?|light(?:ing)?|ignit(?:e|ing)|get)\s+(?:(?:a|the|my|our|small|wood|cooking|survival) )*(?:camp ?)?fire\b', query)
    missing = (re.search(r'\b(?:matches|lighter)\b', query)
               and re.search(r'\b(?:fire|campfire|flame)\b', query))
    unsafe_site = re.search(
        r'\b(?:indoors?|inside|in (?:a |my |the )?(?:tent|car|garage|house|shelter)|fire ban|burn ban|gas leak|wildfire)\b', query)
    camp = re.search(
        r'\b(?:camp ?fire|firewood|keep (?:a |the )?fire (?:going|lit)|wet (?:kindling|firewood))\b', query)
    if 'Home_fire_escape' not in names and (ignition or build or missing or camp):
        names.append('Campfire')
        if not unsafe_site and (ignition or build or missing):
            names.append('Fire_without_matches')
            if not re.search(r'ferro|flint|fire ?steel', query) or 'drill' in query:
                names.append('Bow_drill')
    return [name+'.md' for name in names if name+'.md' in field_names]


# Topic cues select relevant publications. Rank passages within each publication
# separately so a long handbook cannot crowd out a short household checklist.
guide_topics = [
    (r'camp(?:ing)? stove|indoor heating|carbon monoxide|warm.*car', 'Canada_Power_Outages', 'camping stoves|garage|indoors'),
    (r'ice storm|winter blackout|no heat|lost heat|freezing.*outage|'
     r'\A(?s:(?=.*\b(?:winter|freezing|cold)\b).*\b(?:power (?:is |went )?out(?:age)?|blackout|lost power)\b)|'
     r'stay warm(?! (?:outside|outdoors|in wet|without (?:a )?fire))|power outage.*cold', 'Alberta_Outages', 'extreme cold|blankets|camp stoves'),
    (r'hypothermia|frostbite|extreme cold|below zero|[−-]\d+\s*°?c\b', 'Canada_Extreme_Cold', 'hypothermia|shivering|immediate medical|## hypothermia'),
    (r'fridge|refrigerator|freezer|food safety|food.*(?:outage|electricity|power)|(?:outage|power|electricity).*food', 'Canada_Food_Safety', 'unopened refrigerator|freezer|hours'),
    (r'water.{0,24}(?:per person|litres|days)|how much water|limited bottled water|emergency kit|72.hour', 'Canada_Emergency_Kit', 'litres|water and food'),
    (r'no running water|without running water|knocked out.{0,60}running water|toilets?|sewage|sewer|sanitation', 'OSU_Sanitation', 'toilet system|twin-bucket|how to set up'),
    (r'hand.?wash|hygiene|wash (?:my |our )?hands', 'CDC_Hygiene', 'hands|soap'),
    (r'cellular|telecommunications|communications? plan|radio.*outage|networks? (?:down|offline)', 'Canada_Communications', 'radio|batteries'),
    (r'wildfire smoke|smoky air', 'Canada_Wildfire_Smoke', 'smoke|indoor'),
    (r'wildfires?|forest fires?', 'Alberta_Wildfire', 'evacuation|wildfire'),
    (r'evacuation (?:order|alert|plan)|evacuat.*alberta', 'Alberta_Evacuation','evacuation order|evacuation alert'),
    (r'blizzard|ice storm|winter storm|freezing rain', 'Alberta_Winter', 'ice storms|freezing rain'),
    (r'stranded|(?:stuck|trapped) in.*(?:car|vehicle)', 'Canada_Winter_Storms', 'if trapped|tail pipe'),
    (r'winter driving|driv.*snow|icy roads', 'Canada_Winter_Driving','winter driving|traction'),
    (r'(?:vehicle|car|winter).{0,15}kit', 'Canada_Car_Kit', 'car kit'),
    (r'canning|can(?:ned)? (?:vegetables|fruit|meat)|preserving food', 'Canada_Home_Canning','low-acid foods|pressure canner|vegetables'),
    (r'water shortage|water restriction', 'Alberta_Water_Shortage','water shortage'),
    (r'(?:refrigerat|power|outage).*(?:medicine|medication|drugs)|(?:medicine|medication|drugs).*(?:refrigerat|power|outage)', 'CDC_Refrigerated_Medicine','drugs'),
    (r'disabilit|assistive devices|accessibility', 'Canada_Accessibility','disabilities'),
]

def guide_matches(prompt, fallback=True):
    if not guides:
        return
    words = list(dict.fromkeys(w for w in re.findall('[a-z]+',prompt.lower()) if len(w)>3 and w not in stop))[:40]
    if re.search(r'humanitarian|refugee|displaced|settlement|community shelter|emergency camp',prompt,re.I):
        terms = [w for w in words if w not in ('handbook','humanitarian','standards')]
        query = ' OR '.join(f'"{w}"' for w in (terms or ['humanitarian']))
        yield from db.execute("select file,body from guides where guides match ? and community_guide(file) order by bm25(guides,0,1) limit 3",(query,))
    selected = set()
    for pattern,stem,focus in guide_topics:
        if re.search(pattern,prompt,re.I):
            rows = db.execute('select file,body from guides where file=?',(stem+'.md',)).fetchall()
            def relevance(row):
                body=row[1].lower()
                return sum(w in body for w in words)+6*sum(term in body for term in focus.split('|'))
            if rows:
                selected.add(stem+'.md')
                file, excerpt = max(rows,key=relevance)
                # Keep separated safety conditions together even across section breaks.
                reminders = {
                    'Canada_Food_Safety': ('room temperature for', 'do not place frozen food outside'),
                    'Canada_Power_Outages': ('prepare to evacuate if your home becomes unsafe',),
                }
                for phrase in reminders.get(stem, ()):
                    for _, passage in rows:
                        for line in passage.splitlines():
                            if phrase in line.lower() and line not in excerpt:
                                excerpt += '\n' + line
                yield file, excerpt
    # Also find questions beyond the topic list. Require several matching
    # terms in a single excerpt for automatic inclusion.
    if fallback and not selected and len(words)>=2:
        query = ' OR '.join(f'"{w}"' for w in words)
        for file,body in db.execute("select file,body from guides where guides match ? and not community_guide(file) order by bm25(guides,0,1) limit 20",(query,)):
            matches = set(words).intersection(re.findall('[a-z]+',body.lower()))
            if file not in selected and len(matches)>=min(4,len(words)):
                yield file,body
                break

stop=set('get me my we you scenario the a an in at of from on or and to was were are about what does how why is can for by which when that this it its our do have has with only using documents workspace supplied information each answer please provide give source cite'.split())
# Each rule adds one search concept, regardless of how many synonyms it has.
concepts = [
    (r'\b(?:earthquakes?|aftershocks?)\b', 'earthquake|aftershocks|after the shaking stops'),
    (r'\b(?:severe|heavy|life threatening) bleeding\b', 'life-threatening external bleeding|life-threatening bleeding'),
    (r'\b(?:clean|safe|potable|drinking|drinkable|purify|treat|filter) water\b|\bwater\b.{0,40}\b(?:drink|drinkable|safe|potable)\b',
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


# Each entry describes a subject, vocabulary and related search terms.
# Several subjects can share a collection or use different parts of one book.
subjects = [
    ('Water_Engineering', 'groundwater|aquifer|water supply|hydrogeology|recharge|well water', 'pumping|recharge|water budget|ground water'),
    ('Public_Health', 'water well|well water|wellhead|septic|groundwater well|private well|wells', 'septic|contaminants|wells'),
    ('Agriculture', 'irrigation|irrigated|rainfall|evapotranspiration|crop water|agricultural land', 'net irrigation|application efficiency|crop evapotranspiration'),
    ('Agriculture', 'seed|seeds|germination|pollination', 'seed storage|storing seeds|germination'),
    ('Agriculture', 'soil|agriculture|farming|crops|crop|farmland|compost|tillage|food security', 'crop rotation|soil health|yield'),
    ('Energy', 'energy|electricity|power source|power generation|microgrid|solar|batteries|electrical grid', 'critical loads|load profile|energy storage|load profiles'),
    ('Environmental_Recovery', 'radiation|radioactive|radiological|fallout|remediation|decontamination', 'cleanup|contamination|monitoring|late phase'),
    ('Construction', 'housing|construction|buildings|framing|lumber|fasteners|building codes', 'wood frame|construction|buildings'),
    ('Materials_Science', 'wood|timber|materials science|moisture|drying|decay|mechanical properties', 'wood|strength|moisture content'),
    ('Demographics', 'population|demography|demographic|migration|fertility|mortality|urbanization', 'fertility|migration|mortality'),
    ('Manufacturing', 'manufacturing|fabrication|machining|tooling|3d printing|repair|additive', 'requirements|processes|equipment'),
    ('Economics', 'trade|labour|labor|markets|economic|economics|specialization|scarcity', 'comparative advantage|division of labor|opportunity cost'),
    ('Demographics', 'governance|government|education|schooling|schools|public health|healthcare|disease prevention', 'education|governance|authority'),
    ('Education', 'statistics|sampling|probability|variance|regression|confidence interval|standard deviation', 'sample|data'),
    ('Public_Health', 'immunity|immune|nutrition|metabolism|electrolytes|lymphatic', 'immune system|nutrition|fluid balance'),
]


def technical_matches(prompt):
    tokens = re.findall('[a-z0-9]+', prompt.lower())
    normalized = ' ' + ' '.join(tokens) + ' '
    specific = [w for w in dict.fromkeys(tokens) if len(w)>3 and w not in stop]
    for subject, cues, expansion in subjects:
        matched = [term for term in cues.split('|') if ' '+term+' ' in normalized]
        if not matched:
            continue
        related = expansion.split('|')
        terms = matched + related
        if len(specific) <= 15:
            terms += specific
        query = ' OR '.join(f'"{w}"' for w in dict.fromkeys(terms))
        rows = db.execute('select file, body from technical where technical match ? '
                          'and subject=? order by bm25(technical) limit 20', (query, subject))
        # Prefer passages containing the actual request over expansion alone.
        candidates = []
        for name, body in rows:
            text = ' '.join(body.lower().split())
            if not any(t in text for t in matched + related):
                continue
            score = sum(t in text for t in matched) + sum(t in text for t in related)
            if len(specific) > 15:
                score += sum(t in text for t in related if ' ' in t)
            if 'link it up' in text or 'visit this website' in text:
                score -= 5
            if body.count('|') > 12:
                score -= 2
            if len(specific) <= 15:
                score += len(set(specific).intersection(re.findall('[a-z]+', text)))
            candidates.append((score, name, body))
        if candidates:
            yield [(f,b) for _,f,b in sorted(candidates, key=lambda r:-r[0])]


def plan(prompt, sources, budget):
    if not civilization or re.search(
            r'earthquake|aftershock|flood|rising water|carbon monoxide|'
            r'bleeding|tourniquet|ice storm|hypothermia|power outage|right now|'
            r'broken (?:leg|arm)|emergency kit|gas leak|no heat|generator.{0,60}garage|'
            r'power (?:is )?out|lost power|no electricity|blackout|winter storm|'
            r'evacuat|wildfire|call 911|choking|unconscious', prompt, re.I):
        return ''
    groups = list(technical_matches(prompt))
    if not groups:
        # Unlisted vocabulary still reaches technical references, but only
        # with strong evidence. Avoid pulling in unrelated pages for chat.
        terms = list(dict.fromkeys(w for w in re.findall('[a-z]{4,}', prompt.lower())
                                   if w not in stop and w not in {'please','could','would','there','should','tell'}))
        if 2 <= len(terms) <= 6:
            query = ' AND '.join(f'"{w}"' for w in terms)
            rows = db.execute('select file,body from technical where technical match ? '
                              'order by bm25(technical) limit 5', (query,)).fetchall()
            if rows:
                groups.append(rows)
    if not groups or (len(groups) == 1 and re.search(
            r'\b(?:drinking water|water supply|safe water|power failure|emergency)\b', prompt, re.I)
            and not re.search(r'groundwater|aquifer|septic|microgrid', prompt, re.I)):
        return ''
    if re.search(r'\b(?:humanitarian|settlement|sanitation|refugee|displaced)\b', prompt, re.I):
        focus = ' '.join(w for w in re.findall('[a-z]+',prompt.lower()) if w in
                         {'sanitation','water','settlement','shelter','waste','health','hygiene','latrines','food'})
        if 'sanitation' in focus or 'latrines' in focus:
            focus = 'excreta contamination groundwater sanitation toilets'
        rows = list(guide_matches('humanitarian ' + focus))
        if rows:
            groups.insert(1, rows)
    limit = min(budget, 15500 if len(groups) >= 3 else 6100)
    seen, counts, output = set(), {}, []
    for _ in range(2):
        for rows in groups:
            for name, body in rows:
                book = re.sub(r'_p\d+\.md$', '', name)
                if name in seen or counts.get(book, 0) >= 2:
                    continue
                label = editions.get(name, '')
                excerpt = f'[{name}]\n{label}\n{body}'
                if sum(len(v)+2 for v in output)+len(excerpt) > limit:
                    continue
                seen.add(name)
                counts[book] = counts.get(book, 0)+1
                if sources is not None:
                    sources.append(name)
                output.append(excerpt)
                break
    return '\n\n'.join(output)


def suspected_leg_fracture(prompt):
    return bool(re.search(
        r'\b(?:broken|broke|fractured?|snapped)\s+(?:(?:my|his|her|their|a|the|left|right|lower|upper)\s+){0,3}(?:leg|shin|femur|tibia|fibula)\b|'
        r'\b(?:leg|shin|femur|tibia|fibula)\b[^.!?;\n]{0,32}\b(?:broken|fractur\w*|snapped)\b',
        prompt, re.I))


class Mobility(NamedTuple):
    fracture: bool
    limited: bool


def mobility(prompt):
    fracture = suspected_leg_fracture(prompt)
    limited = fracture or bool(re.search(
        r"\b(?:can(?:not|['’]t| not)|unable to|too weak to) (?:safely )?"
        r"(?:walk|move(?! (?:my|the|a|his|her) (?!legs?\b))|stand|get up|use (?:the )?stairs|bear weight)\b|"
        r"\b(?:wheelchair|bedridden|bedbound|immobile|(?:limited|reduced|impaired) mobility)\b",
        prompt, re.I))
    return Mobility(fracture, limited)


def applicable_outage_text(body, restricted, fracture, cold):
    # The regional article mixes winter, summer and household chores in one
    # passage. Keep actual source sentences, never attribute our own advice.
    if cold:
        body = re.split(r'In extreme heat\s*:', body, flags=re.I)[0]
    sentences = re.split(r'(?<=[.!?])\s+', body)
    return ' '.join(sentence for sentence in sentences if not (
        (restricted and re.search(
            r'lowest (?:level|floor)|downstairs|drain excess water|allowing faucets to drip|'
            r'check your breaker panel|unplugging appliances', sentence, re.I))
        or (fracture and re.search(r'\bdrink (?:water|fluids)', sentence, re.I))))


def search(prompt, automatic=False, sources=None, budget=15500, *, limits=None):
    fracture, limited = limits or mobility(prompt)
    cold = bool(re.search(r'\b(?:cold|winter|freezing|stay warm|no heat|ice storm)\b', prompt, re.I))
    field = field_guides(prompt)
    context = '' if fracture or field else plan(prompt, sources, budget)
    if context:
        return context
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
        # With limited mobility, the practical-search boost for a single word
        # like "home" can inject an unrelated walk-around inspection checklist.
        focused = not limited or any(re.search(pattern, question, re.I) for pattern, _ in concepts)
        rows = ranked_passages(question, automatic, practical and focused)
        if rows and rows[0] not in seen:
            seen.add(rows[0])
            lists.append(rows)
        if len(lists) >= 8:
            break
    found={}
    # Reserve brief safety exceptions before longer general passages.
    notes = ['Broken_Leg_First_Aid.md'] if fracture else []
    flooding = re.search(r'\b(?:flood\w*|rising water|water is rising|water in (?:the |my )?basement)\b', prompt, re.I)
    if re.search(r'\b(?:generators?|carbon monoxide|co alarm|co detector)\b', prompt, re.I):
        notes.append('Generator_CO.md')
    if flooding:
        notes.append('Flood_Evacuation.md')
        if re.search(r'breaker|electric|basement|outlet|wiring|power', prompt, re.I):
            notes.append('Flood_Electrical.md')
        if re.search(r'drink|tap water|well water|water safe|water supply', prompt, re.I):
            notes.append('Flood_Drinking_Water.md')
    if re.search(r'earthquake|aftershock', prompt, re.I) and (limited or re.search(r'broken|fractur|injur', prompt, re.I)):
        notes.append('CDC_Earthquake_Mobility.md')
    snow_water = (re.search(r'\b(?:snow|snowmelt|meltwater)\b', prompt, re.I)
                  and re.search(r'\b(?:drink\w*|potable|thirsty|hydration|eat(?:ing)? snow|snow (?:for|into) water)\b', prompt, re.I))
    if not fracture and snow_water and 'Snow_Drinking_Water.md' in manual_names:
        notes.append('Snow_Drinking_Water.md')
    elif not fracture and 'Flood_Drinking_Water.md' not in notes and (snow_water or re.search(
            r'(?:drinking|drinkable|potable|safe) water|water (?:safe|shortage|supply|to drink)', prompt, re.I)):
        notes.append('CDC_Emergency_Water.md')
        if re.search(r'low|shortage|running out|ration|limited|scarce', prompt, re.I):
            notes.append('Red_Cross_Water_Supplies.md')
    reserved = manual_names.intersection(notes)
    for name in notes:
        if name in manual_names:
            row = db.execute('select body from passages where file=? limit 1', (name,)).fetchone()
            if row and len(row[0]) <= 600:
                found[name,row[0]] = f'[{name}]\n{row[0]}'
                if sources is not None:
                    sources.append(name)
    # FEMA P-2064 splits earthquake instructions across PDF pages 10–11.
    # Include the preceding section with its own citation, within the budget.
    if (not limited and 'FEMA_p010.md' in manual_names and 'FEMA_p011.md' in manual_names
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
    guide_rows = [row for name in field for row in db.execute(
        'select file,body from guides where file=? order by rowid', (name,))]
    guide_rows.extend(guide_matches(prompt, fallback=not (reserved or field)))
    for file, body in guide_rows:
        if file == 'Alberta_Outages.md' and (limited or flooding or cold):
            body = applicable_outage_text(body, limited or flooding, fracture, cold)
            if not body.strip():
                continue
        excerpt = f'[{file}]\n{body}'
        if sum(len(v)+2 for v in found.values())+len(excerpt)<=6100:
            found[file,body]=excerpt
            if sources is not None and file not in sources:
                sources.append(file)
    # Do not pad targeted emergency guidance with encyclopedic background
    # on the same topics or secondary matches from unrelated disaster chapters.
    focused_emergency = automatic and limited and bool(found)
    covered = set()
    if focused_emergency:
        for name, _ in found:
            covered.update({
                'Broken_Leg_First_Aid.md': ('Bone_fracture.md', 'Drinking_water.md', 'Boiling.md', 'Water_purification.md'),
                'CDC_Earthquake_Mobility.md': ('Earthquake.md', 'Aftershock.md'),
                'Alberta_Outages.md': ('Power_outage.md',),
            }.get(name, ()))
    for i in range(max(map(len, lists), default=0)):
        for rows in lists:
            if len(rows)<=i: continue
            file,body=rows[i]
            if file in covered or (focused_emergency and i > 0 and file.startswith('FEMA_p')):
                continue
            if file == "Broken_Leg_First_Aid.md" and not fracture:
                continue
            if fracture and file in {'CDC_Emergency_Water.md', 'Red_Cross_Water_Supplies.md',
                                     'Snow_Drinking_Water.md'}:
                continue
            if limited and file == 'FEMA_p017.md' and not re.search(r'wildfire|forest fire', prompt, re.I):
                # This page combines wildfire chores, winter travel and heating.
                body = body.partition('Winter Storm')[2].partition('• Take refuge')[0]
                _, heading, rest = body.partition('• Avoid carbon monoxide')
                if not cold or not heading:
                    continue
                body = heading + rest
            if limited and file == 'FEMA_p031.md':
                # Keep the warnings about re-entry, omit the walking inspection.
                body = re.sub(r'Use a flashlight to inspect.*?structural damage\.', '', body, flags=re.S)
            if limited and file == 'FEMA_p010.md' and 'Earthquake' in body:
                continue
            if limited and file == 'FEMA_p011.md':
                # Generic walk-out directions presume mobility. Retain the
                # aftershock and trapped-person paragraphs with their citation.
                body = body.partition('Expect aftershocks')[2]
                if not body:
                    continue
                body = 'Expect aftershocks' + body.split('• If you are in an area')[0]
            if fracture and file in manual_names:
                # Keep the EMS criteria. Generic joint-injury care can conflict
                # with first aid for a suspected leg fracture.
                body = re.split(r'Treat the injury using the RICE method', body, flags=re.I)[0].strip()
                if not body or re.search(r'\bElevate\s*[—–-]', body, re.I):
                    continue
            # When targeted safety notes are available, avoid padding the
            # answer with articles matching only incidental words in the body.
            if (automatic and field and file in manual_names and file not in reserved
                    and file not in personal_names and not fracture):
                # Generic manual matches (e.g. "cross" in Red Cross) should
                # not displace the matched field procedure or safety notes.
                continue
            if automatic and (snow_water or limited) and file == 'Generator_CO.md' and file not in reserved:
                continue
            if automatic and file == 'Snow_Drinking_Water.md' and not snow_water:
                continue
            if automatic and file.startswith('Flood_') and file in manual_names and not flooding:
                continue
            if automatic and (reserved or guide_rows) and file not in manual_names:
                title = Path(file).stem.lower().replace('_', ' ')
                if any(name in field for name in field_replacements.get(title, ())):
                    continue
                if 'Snow_Drinking_Water.md' in reserved and title in ('boiling', 'drinking water', 'water purification'):
                    continue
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
    question = ' '.join(sys.argv[1:])
    print(search(question, automatic=bool(field_guides(question))) or 'No matching passages.')
