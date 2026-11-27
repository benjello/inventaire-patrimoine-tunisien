"""Demande l'archivage d'URL sur la Wayback Machine et écrit un TSV (url, capture ou erreur).

Usage : python3 -I scripts/wayback.py liste_urls.txt sortie.tsv
Rythme : une demande toutes les 10 s ; en cas de limite de débit, attente progressive.
Les pages archive.org elles-mêmes renvoient HTTP 523 : c'est normal.
"""
import sys, time, urllib.error, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) inventaire-research/1.0"
urls = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
with open(sys.argv[2], "a", encoding="utf-8") as out:
    for u in urls:
        res = ""
        for i in range(4):
            try:
                req = urllib.request.Request("https://web.archive.org/save/" + u, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=240) as r:
                    res = r.geturl() if "/web/" in r.geturl() else "URL finale inattendue : " + r.geturl()
                break
            except urllib.error.HTTPError as e:
                if e.code in (429, 503, 520) and i < 3:
                    time.sleep(60 * (i + 1)); continue
                res = f"ÉCHEC HTTP {e.code}"; break
            except Exception as e:
                if i < 3:
                    time.sleep(30); continue
                res = f"ÉCHEC {e}"
        out.write(f"{u}\t{res}\n"); out.flush()
        print(u, res, flush=True)
        time.sleep(10)
