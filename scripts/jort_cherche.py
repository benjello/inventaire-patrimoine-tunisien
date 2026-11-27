"""Cherche des mots-clés dans les pages OCR du JORT et liste les passages trouvés.

Usage : python3 -I scripts/jort_cherche.py dossier_txt "mot1|mot2|..." [contexte]
Exemple (textes visant les Juifs) :
  python3 -I scripts/jort_cherche.py ocr/ "يهود|اليهود|إسرائيلي|اسرائيلي|الإسرائيليين|الاسرائيليين|juif|israélite"
Sortie TSV : fichier, ligne, extrait. L'OCR est bruité : tout résultat est à vérifier sur le scan.
"""
import os, re, sys
dossier, motif = sys.argv[1], re.compile(sys.argv[2])
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 1
for f in sorted(os.listdir(dossier)):
    if not f.endswith(".txt"): continue
    lignes = open(os.path.join(dossier, f), encoding="utf-8", errors="replace").read().splitlines()
    for i, l in enumerate(lignes):
        if motif.search(l):
            extrait = " / ".join(x.strip() for x in lignes[max(0, i - ctx): i + ctx + 1] if x.strip())
            print(f"{f}\t{i + 1}\t{extrait[:400]}")
