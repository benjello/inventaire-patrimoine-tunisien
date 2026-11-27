"""Recherche de fichiers sur Wikimedia Commons et relevé de leur licence (API publique).

Usage : python3 -I scripts/commons.py "requête" [nombre]
Sortie JSON : titre, URL du fichier, page, licence, auteur, description.
"""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from commun import json_url

API = "https://commons.wikimedia.org/w/api.php?"
q, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 20
r = json_url(API + urllib.parse.urlencode(dict(action="query", list="search", srsearch=q, srnamespace=6, srlimit=n, format="json", formatversion=2)))
titres = [h["title"] for h in r["query"]["search"]]
res = []
for i in range(0, len(titres), 40):
    r = json_url(API + urllib.parse.urlencode(dict(action="query", titles="|".join(titres[i:i + 40]), prop="imageinfo",
                                                   iiprop="url|extmetadata", iiurlwidth=900, format="json", formatversion=2)))
    for p in r["query"]["pages"]:
        ii = p["imageinfo"][0]; em = ii.get("extmetadata", {})
        g = lambda k: re.sub("<[^>]+>", "", em.get(k, {}).get("value", "")).strip()
        res.append(dict(titre=p["title"], url=ii["url"], vignette=ii.get("thumburl", ""), page=ii["descriptionurl"],
                        licence=g("LicenseShortName"), auteur=g("Artist"), description=g("ImageDescription")[:300]))
json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
