"""Teste l'accès à une liste de sites et ajoute le résultat au journal des tentatives.

Usage : python3 -I scripts/verifier_acces.py URL [URL...]
Écrit une ligne par URL dans JOURNAL.md (date, URL, résultat).
"""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from commun import Bloque, brut, robots_autorise

JOURNAL = os.path.join(os.path.dirname(__file__), "..", "JOURNAL.md")
for url in sys.argv[1:]:
    try:
        if not robots_autorise(url):
            res = "interdit par robots.txt (règle générale ou agents IA)"
        else:
            brut(url, verifier_robots=False)
            res = "accessible"
    except Bloque as e:
        res = f"bloqué : {e}"
    except Exception as e:
        res = f"erreur : {e}"
    ligne = f"| {datetime.date.today()} | {url} | verifier_acces.py | {res} | |"
    print(ligne)
    with open(JOURNAL, "a", encoding="utf-8") as f:
        f.write(ligne + "\n")
