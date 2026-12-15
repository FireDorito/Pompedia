"""Toont welke boeken als volgende een diepgaande samenvatting moeten krijgen.

Gebruik: python3 tools/next.py [aantal]   (standaard 3)
Eerst de korte samenvattingen die nog geen formaat v3 hebben, daarna nieuwe boeken,
om en om uit de categorieën zodat elk onderwerp gelijk groeit.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
books = json.load(open(os.path.join(ROOT, 'books.json'), encoding='utf-8'))
content = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
cats = []
for b in books:
    if b[3] not in cats: cats.append(b[3])
def roundrobin(ids):
    per = {c: [i for i in ids if i[3] == c] for c in cats}
    out, k = [], 0
    while any(len(v) > k for v in per.values()):
        for c in cats:
            if len(per[c]) > k: out.append(per[c][k])
        k += 1
    return out
old = roundrobin([b for b in books if b[0] in content and content[b[0]].get('v') != 3])
new = roundrobin([b for b in books if b[0] not in content])
for b in (old + new)[:n]:
    print(f'{b[0]}\t{b[1]}\t{b[2]}')
