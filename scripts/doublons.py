"""Liste les doublons probables de data/fiches.json, sans rien modifier.
Usage : python3 -I scripts/doublons.py
Critères : même numéro d'inventaire normalisé dans la même institution (ou institutions proches), ou titres très proches dans la même ville."""
import json, re, os, difflib, itertools
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(R, 'data/fiches.json')))
def nums(f):
    s = (f.get('num_inventaire') or '').upper()
    return {re.sub(r'[\s.,/_-]+', '', p) for p in re.split(r'[;()]', s) if re.search(r'\d', p)}
def inst(f): return re.sub(r'\W+', ' ', (f.get('institution') or '').lower()).split()[:3]
pairs = []
for a, b in itertools.combinations(d, 2):
    common = nums(a) & nums(b)
    if common and (set(inst(a)) & set(inst(b))):
        pairs.append(('numéro', a, b, ', '.join(sorted(common)))); continue
    if (a.get('ville_pays') or '') == (b.get('ville_pays') or '') and a['titre'] and \
       difflib.SequenceMatcher(None, a['titre'].lower(), b['titre'].lower()).ratio() > .92 and a['titre'] != b['titre']:
        pairs.append(('titre', a, b, ''))
for k, a, b, c in pairs:
    print(f"{k:7} {a['id']} | {b['id']} | {c} | {a['titre'][:40]} | {b['titre'][:40]} | {a.get('lot','initial')} / {b.get('lot','initial')}")
print(len(pairs), 'paires')
