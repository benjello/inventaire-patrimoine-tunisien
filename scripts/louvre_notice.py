"""Lit des notices du Louvre par leur identifiant ark (point d'accès .json, autorisé) et écrit des fiches.

Usage : python3 -I scripts/louvre_notice.py cl010260425 [cl0... ...] > sortie.json
La page de recherche collections.louvre.fr/recherche est protégée (vérification anti-robot) :
ce script ne l'utilise pas. Les images restent sur le site du Louvre (droits réservés) : on garde l'URL.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from commun import Bloque, json_url

fiches = []
for ark in sys.argv[1:]:
    url = f"https://collections.louvre.fr/ark:/53355/{ark}"
    try:
        d = json_url(url + ".json")
    except Bloque as e:
        print(f"arrêt : {e}", file=sys.stderr); break
    img = (d.get("image") or [{}])[0]
    acq = (d.get("acquisitionDetails") or [{}])[0]
    fiches.append({
        "url": url, "titre": d.get("title", ""), "num_inventaire": " ; ".join(o.get("value", "") for o in d.get("objectNumber", [])),
        "datation": d.get("displayDateCreated", ""), "description": d.get("description", ""),
        "site_origine": d.get("placeOfDiscovery", "") or d.get("provenance", ""),
        "provenance": d.get("provenance", ""), "lieu_creation": d.get("placeOfCreation", ""), "institution": "Musée du Louvre",
        "departement": d.get("collection", ""), "expose": d.get("currentLocation", ""),
        "mode_sortie": acq.get("mode", ""), "date_sortie": " ".join(x.get("value", "") for x in acq.get("dates", [])),
        "url_image": img.get("urlImage", ""), "licence_image": img.get("copyright", ""),
    })
json.dump(fiches, sys.stdout, ensure_ascii=False, indent=1)
