"""Contrôle les liens croisés entre articles de presse, fiches et histoires.

Usage : python3 -I scripts/verifier_liens.py
Vérifie que :
- data/presse.json et docs/presse.json sont identiques (copie publiée à jour) ;
- chaque fiche (TN-xxxx) et chaque histoire citées par un article existent ;
- chaque histoire citée par une fiche de docs/histoires.json existe dans les fiches ;
- les identifiants d'articles sont uniques.
Liste aussi, pour information, les articles sans lien et les histoires sans article.
Code de sortie 1 en cas d'erreur.
"""
import json, os, sys
R = os.path.join(os.path.dirname(__file__), "..")
lire = lambda p: json.load(open(os.path.join(R, p), encoding="utf-8"))
err = []
presse = lire("data/presse.json")
if os.path.exists(os.path.join(R, "docs/presse.json")) and lire("docs/presse.json") != presse:
    err.append("docs/presse.json diffère de data/presse.json")
fiches = {f["id"] for f in lire("data/fiches.json")}
hist = lire("docs/histoires.json")
hist_ids = {h["id"] for h in hist}
ids = [a["id"] for a in presse]
for d in {i for i in ids if ids.count(i) > 1}:
    err.append(f"identifiant d'article en double : {d}")
for a in presse:
    for f in a.get("fiches", []):
        if f not in fiches: err.append(f"{a['id']} : fiche inconnue {f}")
    for h in a.get("histoires", []):
        if h not in hist_ids: err.append(f"{a['id']} : histoire inconnue {h}")
for h in hist:
    for f in h.get("fiches", []):
        if f not in fiches: err.append(f"histoire {h['id']} : fiche inconnue {f}")
sans_lien = [a["id"] for a in presse if not a.get("fiches") and not a.get("histoires")]
citees = {h for a in presse for h in a.get("histoires", [])}
print(f"{len(presse)} articles, {len(fiches)} fiches, {len(hist_ids)} histoires")
print("articles sans lien :", ", ".join(sans_lien) or "aucun")
print("histoires sans article :", ", ".join(sorted(hist_ids - citees)) or "aucune")
for e in err: print("ERREUR", e)
sys.exit(1 if err else 0)
