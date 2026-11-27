"""Relève dans l'OCR d'un volume de texte du Corpus Inscriptionum Semiticarum (CIS I)
la planche « (Tab. X.) » de chaque inscription numérotée, puis écarte les incohérences.

Usage : python3 -I scripts/cis_planches.py tome volume_djvu.txt [volume2.txt ...] > cis_tab.json
  tome : I ou II (les numéros < 438 relèvent du tome I, les autres du tome II).
Les volumes sont sur archive.org (fichier *_djvu.txt), par exemple CorpusInscriptionumSemiticarumI21.
Résultat « probable » : la planche est déduite de l'OCR, à vérifier.
"""
import bisect, json, re, sys
def roman(s):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}; t = 0
    for a, b in zip(s, s[1:] + " "):
        t += -v[a] if b != " " and v.get(b, 0) > v[a] else v[a]
    return t
tome, fichiers = sys.argv[1], sys.argv[2:]
res = {}
for f in fichiers:
    lignes = open(f, encoding="utf-8", errors="replace").read().splitlines()
    for i, l in enumerate(lignes):
        m = re.match(r"\s*\(Tab\.\s*([IVXLC]+)\s*[.,)]", l)
        if not m: continue
        for j in range(i - 1, max(0, i - 10), -1):
            n = re.fullmatch(r"(\d{1,4})(?:\s*(?:[A-Za-z]|bis))?\.?", lignes[j].strip())
            if n:
                k = int(n.group(1))
                if (k < 438) == (tome == "I"): res.setdefault(k, m.group(1))
                break
# garder la plus longue suite où la planche ne décroît pas quand le numéro croît
items = sorted((k, roman(t), t) for k, t in res.items())
idx, prev, tails = [], [-1] * len(items), []
for i, (k, r, t) in enumerate(items):
    j = bisect.bisect_right([items[x][1] for x in idx], r)
    if j: prev[i] = idx[j - 1]
    if j == len(idx): idx.append(i)
    else: idx[j] = i
garde, k = {}, idx[-1] if idx else -1
while k != -1:
    garde[items[k][0]] = {"tome": tome, "tab": items[k][2]}; k = prev[k]
json.dump({str(a): garde[a] for a in sorted(garde)}, sys.stdout, indent=0)
