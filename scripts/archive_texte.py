"""Télécharge le texte OCR (fichier *_djvu.txt) d'un livre d'archive.org et y cherche des mots-clés.

Usage : python3 -I scripts/archive_texte.py IDENTIFIANT "motif1|motif2" [contexte] [dossier_cache]
Sortie TSV : identifiant, n° de ligne, page estimée, extrait.
La page estimée suit les sauts de page (caractère \\f) du fichier OCR : c'est la page du scan, pas
forcément la page imprimée. Les règles d'accès de commun.py s'appliquent.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from commun import brut

ident, motif = sys.argv[1], re.compile(sys.argv[2])
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 2
cache = sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.expanduser("~"), ".cache", "inventaire-archive")
os.makedirs(cache, exist_ok=True)
chemin = os.path.join(cache, ident + "_djvu.txt")
if not os.path.exists(chemin):
    meta = json.loads(brut(f"https://archive.org/metadata/{ident}/files"))
    noms = [f["name"] for f in meta.get("result", []) if f["name"].endswith("_djvu.txt")]
    if not noms:
        sys.exit(f"pas de texte OCR pour {ident}")
    open(chemin, "w", encoding="utf-8").write(brut(f"https://archive.org/download/{ident}/{noms[0]}"))
texte = open(chemin, encoding="utf-8").read()
lignes, page = texte.split("\n"), 1
for i, l in enumerate(lignes):
    page += l.count("\f")
    if motif.search(l):
        ex = " / ".join(x.strip() for x in lignes[max(0, i - ctx): i + ctx + 1] if x.strip())
        print(f"{ident}\t{i + 1}\t{page}\t{ex[:600]}")
