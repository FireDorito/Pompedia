"""Zet samenvattingen/<boek-id>.txt om naar content.json (formaat v3).

Gebruik: python3 tools/build.py   (vanuit de root van de repository)
Controleert elk bestand en stopt met een foutmelding als iets niet klopt.
"""
import json, os, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
books = {b[0]: b for b in json.load(open(os.path.join(ROOT, 'books.json'), encoding='utf-8'))}
content_path = os.path.join(ROOT, 'content.json')
content = json.load(open(content_path, encoding='utf-8'))

# Labels koppelen boeken aan de antwoorden uit de kennismaking (TH en ST in index.html).
LABELS = set('''piekeren tegenslag stress zin beleggen geldgedrag vermogen economie focus leiden overtuigen leren
idee proberen groeien bedrijf liefde gesprek contact zelfkennis slaap voeding gezond geschiedenis natuur denken macht
gewoontes kiezen durven tijd'''.split())
STIJL = {'verhaal', 'praktisch', 'diep', 'onderzoek'}

def labels(path, n, s):
    a, _, st = s.partition('|')
    t = [x.strip() for x in a.split(',') if x.strip()]
    st = st.strip()
    if not 1 <= len(t) <= 4 or set(t) - LABELS or st not in STIJL:
        sys.exit(f'{path}:{n}: T: verwacht 1 tot 4 labels en een stijl, zoals "T: focus, tijd | praktisch" (zie FORMAT.md)')
    return t + [st]

def parse(path):
    bid = os.path.splitext(os.path.basename(path))[0]
    if bid not in books:
        sys.exit(f'{path}: onbekend boek-id {bid}')
    d = {'v': 3, 'h': '', 'k': '', 'o': '', 'p': [], 'ch': [], 'les': [], 'doe': [], 'vraag': []}
    cur = None
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('# '):
            continue
        def pair(s):
            if ' :: ' not in s:
                sys.exit(f'{path}:{n}: verwacht "titel :: tekst"')
            a, b = s.split(' :: ', 1)
            return [a.strip(), b.strip()]
        if line.startswith('H: '): d['h'] = line[3:].strip()
        elif line.startswith('T: '): d['t'] = labels(path, n, line[3:])
        elif line.startswith('K: '): d['k'] = line[3:].strip()
        elif line.startswith('O: '): d['o'] = line[3:].strip()
        elif line.startswith('P: '): d['p'].append(pair(line[3:]))
        elif line.startswith('## '):
            cur = {'t': line[3:].strip(), 'c': []}; d['ch'].append(cur)
        elif line.startswith('- '):
            if cur is None: sys.exit(f'{path}:{n}: kaart zonder hoofdstuk (## ...)')
            cur['c'].append(pair(line[2:]))
        elif line.startswith('LES: '): d['les'].append(pair(line[5:]))
        elif line.startswith('DOE: '): d['doe'].append(line[5:].strip())
        elif line.startswith('VRAAG: '): d['vraag'].append(line[7:].strip())
        else: sys.exit(f'{path}:{n}: onbekende regel: {line[:60]}')
    for key in ('h', 'k', 'o'):
        if not d[key]: sys.exit(f'{path}: {key.upper()}: ontbreekt')
    if not d.get('t'): sys.exit(f'{path}: T: ontbreekt (zie FORMAT.md)')
    if len(d['ch']) < 4 or any(len(c['c']) < 2 for c in d['ch']):
        sys.exit(f'{path}: minimaal 4 hoofdstukken met elk minimaal 2 kaarten')
    if not d['les'] or not d['doe'] or not d['vraag']:
        sys.exit(f'{path}: LES, DOE en VRAAG zijn verplicht')
    words = len(' '.join([d['o']] + [x for c in d['ch'] for k in c['c'] for x in k] + [x for l in d['les'] for x in l]).split())
    d['w'] = words
    return bid, d

n = 0
for f in sorted(glob.glob(os.path.join(ROOT, 'samenvattingen', '*.txt'))):
    bid, d = parse(f)
    content[bid] = d; n += 1
    print(f'{bid}: {books[bid][1]} ({d["w"]} woorden)')
json.dump(content, open(content_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'{n} samenvattingen verwerkt, {len(content)} boeken in content.json')
