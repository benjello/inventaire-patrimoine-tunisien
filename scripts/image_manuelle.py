"""Affecte à une fiche une image copiée à la main depuis la notice d'un musée (affichée depuis le site du musée).
Usage : python3 -I scripts/image_manuelle.py TN-0002 <url_image> ["crédit"]"""
import json, csv, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
fid, url = sys.argv[1], sys.argv[2]
CREDITS = {'britishmuseum.org': '© The Trustees of the British Museum', 'gstatic.com': 'Image publiée par le musée sur Google Arts & Culture', 'googleusercontent.com': 'Image publiée par le musée sur Google Arts & Culture'}
credit = sys.argv[3] if len(sys.argv) > 3 else next((c for k, c in CREDITS.items() if k in url), '')
assert url.startswith('https://') and credit, 'URL https et crédit obligatoires'
base = json.load(open(R + 'data/fiches.json', encoding='utf-8'))
f = next(x for x in base if x['id'] == fid)
f['url_image'], f['licence_image'] = url, credit + " (image affichée depuis le site du musée)"
cols = list(csv.reader(open(R + 'data/fiches.csv')))[0]
for p in ('data/fiches.json', 'docs/fiches.json'):
    json.dump(base, open(R + p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(R + 'data/fiches.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore'); w.writeheader(); [w.writerow(x) for x in base]
print(fid, '→', f['titre'])
