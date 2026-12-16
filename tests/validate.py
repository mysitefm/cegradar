"""Adatellenőrző teszt a Cégradarhoz: python3 tests/validate.py (a projekt gyökeréből)."""
import json, sys, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = {"ellenőrzött", "egy forrás", "ellentmondó", "állítás", "cég álláspontja"}
errors, warns = [], []

def load(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)

def resolve(obj, path):
    cur = [obj]
    for p in path.split('.'):
        arr = p.endswith('[]'); k = p[:-2] if arr else p
        nxt = []
        for o in cur:
            v = o.get(k) if isinstance(o, dict) else None
            if arr and isinstance(v, list): nxt += v
            elif v is not None and not arr: nxt.append(v)
        cur = nxt
    return any(v not in (None, '', []) and not (isinstance(v, dict) and 'v' in v and v['v'] is None) for v in cur)

def walk_src(node, where, out):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == 'src':
                for s in ([v] if isinstance(v, str) else v): out.append((s, where))
            elif k == 'check' and v not in CHECKS:
                errors.append(f"{where}: ismeretlen ellenőrzési érték: {v}")
            else:
                walk_src(v, f"{where}.{k}", out)
    elif isinstance(node, list):
        for i, v in enumerate(node): walk_src(v, f"{where}[{i}]", out)

schema = load('data/schema-mi-erdekel.json')
index = load('data/companies.json')
ids = [c['id'] for c in index['companies']]
if len(ids) != len(set(ids)): errors.append('Duplikált cég-azonosító a listában')
for f in schema['fields']:
    if f['category'] not in schema['categories']: errors.append(f"Séma: ismeretlen kategória: {f['id']}")
for entry in index['companies']:
    c = load(entry['file']); cid = entry['id']
    if c['id'] != cid: errors.append(f"{cid}: az id nem egyezik a fájlban")
    refs = []; walk_src({k: v for k, v in c.items() if k != 'sources'}, cid, refs)
    for s, where in refs:
        if s not in c['sources']: errors.append(f"{where}: hiányzó forrás: {s}")
    used = {s for s, _ in refs}
    for k, s in c['sources'].items():
        if not re.match(r'^https?://', s.get('url', '')): errors.append(f"{cid}.{k}: hibás URL")
        if k not in used: warns.append(f"{cid}: nem hivatkozott forrás: {k}")
    ys = [y['year'] for y in c['financials']['years']]
    if ys != sorted(ys): errors.append(f"{cid}: az évek nincsenek sorrendben")
    for y in c['financials']['years']:
        for k in ('revenue', 'netProfit', 'ebitda', 'equity', 'totalAssets', 'fixedAssets', 'headcount'):
            cell = y.get(k)
            if cell is not None and not isinstance(cell.get('v'), (int, float)): errors.append(f"{cid} {y['year']}.{k}: nem szám")
    for r in c.get('risk', {}).get('scores', []):
        if not 1 <= r['score'] <= 5: errors.append(f"{cid}: kockázati pont 1–5 között legyen: {r['dim']}")
    if [r['dim'] for r in c.get('risk', {}).get('scores', [])] != schema['riskMethod']['dimensions']:
        errors.append(f"{cid}: a kockázati szempontok nem egyeznek a sémával")
    miss = [f['label'] for f in schema['fields'] if f['active'] and not resolve(c, f['path'])]
    print(f"{cid}: {len(schema['fields'])-len(miss)}/{len(schema['fields'])} adatpont kitöltve" + (f" | hiányzik: {', '.join(miss)}" if miss else ''))
for w in warns: print('FIGYELMEZTETÉS:', w)
for e in errors: print('HIBA:', e)
print('OK' if not errors else f'{len(errors)} hiba'); sys.exit(1 if errors else 0)
