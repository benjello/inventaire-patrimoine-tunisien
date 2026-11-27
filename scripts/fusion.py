"""Fusionne des lots bruts (data/brut/<lot>.json) dans data/fiches.json, docs/fiches.json et data/fiches.csv.

Usage : python3 -I scripts/fusion.py <lot>.json [<lot2>.json ...]
Ne renumérote jamais : les nouvelles fiches prennent les identifiants suivants. Une fiche de même URL et même titre qu'une fiche existante est ignorée.
"""
import json, csv, re, sys
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
base=json.load(open(R+'data/fiches.json'))
seen={(f['url_fiche'],f['titre']) for f in base}  # une même page peut décrire plusieurs objets (catalogues imprimés)
n=max(int(f['id'][3:]) for f in base)
cols=list(csv.reader(open(R+'data/fiches.csv')))[0]
def valeur(r):
    t=(r['titre']+' '+r.get('description','')).lower()
    weak=r.get('fiabilite') in ('C','D')
    if re.search(r'coran bleu|nourrice|hadina',t): return (2 if weak else 3), "Feuillet d'un Coran de Kairouan parmi les plus célèbres du monde islamique, dispersé entre plusieurs musées."
    if re.search(r'sabre|râtelier',t): return 3, "Objet votif provenant de la mosquée des Sabres de Kairouan, sorti d'un sanctuaire."
    if re.search(r'trajan|tibère|tibere|dionysos|bacchus|sérapis|serapis|onagre|cristal de roche|julia domna|orphée',t) and not re.search(r'monnaie|lampe',t): return 3, "Pièce majeure : statue, grande mosaïque ou ensemble rare, citée par le musée qui la conserve."
    for k,why in OVR.items():
        if k in r['url']: return why
    if re.search(r'tesson|fragment|fond de|bâton|éolipile|lampe à la colombe',t): return 1, "Fragment ou objet de série, intéressant comme témoin d'un site."
    return 2, "Objet publié par le musée, dont l'origine tunisienne est indiquée."
OVR={}
def periode(d):
    m=re.search(r'(1[5-9]\d\d|20\d\d)',d or '')
    if not m: return 'Inconnue'
    y=int(m.group(1)); return 'Avant 1881' if y<1881 else ('Protectorat' if y<=1956 else 'Après 1956')
added=0
for f in sys.argv[1:]:
    if f.endswith('.py'): continue
    for r in json.load(open(R+'data/brut/'+f)):
        if (r['url'],r['titre']) in seen: continue
        seen.add((r['url'],r['titre'])); n+=1; added+=1
        v,why=valeur(r)
        rec={k:r.get(k,'') for k in ['titre','type','epoque','datation','description','site_origine','institution','ville_pays','num_inventaire','expose','date_sortie','mode_sortie','acteurs','url_image','licence_image','fiabilite']}
        rec.update(id=f'TN-{n:04d}', url=r['url'], url_fiche=r['url'], bibliographie=r.get('biblio',''), historique=r.get('note',''),
                   valeur_patrimoniale=v, valeur_historique=why, periode_sortie=periode(r.get('date_sortie','')), lot=f.replace('.json',''))
        base.append(rec)
json.dump(base,open(R+'data/fiches.json','w'),ensure_ascii=False,indent=1)
json.dump(base,open(R+'docs/fiches.json','w'),ensure_ascii=False,indent=1)
with open(R+'data/fiches.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols+[c for c in ['historique','lot'] if c not in cols],extrasaction='ignore'); w.writeheader(); [w.writerow(x) for x in base]
print('ajoutées',added,'total',len(base))
