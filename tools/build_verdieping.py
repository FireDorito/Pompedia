"""Zet verdieping/<boek-id>.txt om naar verdieping.json.

Formaat: '# Titel', 'I: intro', '## Deel', '- titel :: tekst', 'BRON: bron'.
Gebruik: python3 tools/build_verdieping.py
"""
import json, os, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
books = {b[0] for b in json.load(open(os.path.join(ROOT, 'books.json'), encoding='utf-8'))}
out = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'verdieping', '*.txt'))):
    bid = os.path.splitext(os.path.basename(f))[0]
    if bid not in books: sys.exit(f'{f}: onbekend boek-id')
    d = {'i': '', 'ch': [], 'src': []}; cur = None
    for n, line in enumerate(open(f, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('# '): continue
        if line.startswith('I: '): d['i'] = line[3:].strip()
        elif line.startswith('## '): cur = {'t': line[3:].strip(), 'c': []}; d['ch'].append(cur)
        elif line.startswith('- ') and ' :: ' in line and cur: cur['c'].append([x.strip() for x in line[2:].split(' :: ', 1)])
        elif line.startswith('BRON: '): d['src'].append(line[6:].strip())
        else: sys.exit(f'{f}:{n}: onbekende regel')
    d['w'] = len(' '.join([d['i']] + [x for c in d['ch'] for k in c['c'] for x in k]).split())
    out[bid] = d
    print(f'{bid}: {d["w"]} woorden')
json.dump(out, open(os.path.join(ROOT, 'verdieping.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
