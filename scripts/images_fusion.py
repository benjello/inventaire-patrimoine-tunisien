"""Ajoute des images trouvées (data/brut/<lot>.json : [{id, url_image, licence_image, url_source}]) aux fiches existantes.
Ne remplace jamais une image déjà présente. Usage : python3 -I scripts/images_fusion.py <lot>.json"""
import json, csv, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
lot = json.load(open(R + 'data/brut/' + os.path.basename(sys.argv[1]), encoding='utf-8'))
base = json.load(open(R + 'data/fiches.json', encoding='utf-8'))
idx = {f['id']: f for f in base}
n = 0
for x in lot:
    f = idx.get(x.get('id'))
    if not f or f.get('url_image') or not x.get('url_image') or not x.get('licence_image'):
        continue
    if not x['url_image'].startswith('https://') or 'louvre.fr' in x['url_image'] or 'britishmuseum.org' in x['url_image']:
        continue
    f['url_image'] = x['url_image']
    f['licence_image'] = x['licence_image'] + (' · ' + x['url_source'] if x.get('url_source') else '')
    n += 1
cols = list(csv.reader(open(R + 'data/fiches.csv')))[0]
for p in ('data/fiches.json', 'docs/fiches.json'):
    json.dump(base, open(R + p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(R + 'data/fiches.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore'); w.writeheader(); [w.writerow(x) for x in base]
print(f'{n} images ajoutées')
