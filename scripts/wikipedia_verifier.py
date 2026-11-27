"""Vérifie une liste de titres Wikipédia proposés et écrit les liens retenus.

Usage : python3 -I scripts/wikipedia_verifier.py data/brut/wikipedia_candidats.json > data/brut/wikipedia_verifie.json
Entrée : liste de {terme, motif, titre}. Sortie : liste de {terme, motif, url, langue, titre_final}
et, en fin de liste, les écartés avec la raison (clé "ecarte").
L'API de Wikipédia (/w/, /api/) est interdite aux robots par robots.txt : on lit les pages /wiki/,
autorisées. Une page est retenue si elle existe, n'est pas une page d'homonymie et contient le mot
de contrôle éventuel (CONTROLE). À défaut, on essaie les titres de repli (REPLIS), en français puis en anglais.
"""
import html, json, os, re, sys, urllib.error, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from commun import brut

REPLIS = {  # terme -> titres à essayer ensuite, (titre, langue)
    "Nathan Davis": [("Nathan Davis (traveller)", "en")],
    "Évariste Pricot de Sainte-Marie": [("Jean-Baptiste Evariste Charles Pricot de Sainte-Marie", "en")],
    "Magenta (cuirassé)": [("Magenta (navire)", "fr"), ("French ironclad Magenta", "en")],
    "Statut des Juifs (Vichy)": [("Lois sur le statut des Juifs", "fr"), ("Statut des Juifs", "fr")],
    "Coran bleu": [("Coran bleu de Kairouan", "fr"), ("Blue Quran", "en")],
    "Sabra al-Mansuriya": [("Sabra al-Mansuriyya", "en"), ("Al-Mansuriya", "en")],
    "Temple de Junon Caelestis": [("Temple of Juno Caelestis (Dougga)", "en")],
    "Musée national du Bardo": [("Musée national du Bardo (Tunisie)", "fr")],
    "Hadrumète (Sousse)": [("Hadrumète", "fr")],
    "Jean Émile Humbert": [("Jean Emile Humbert", "en")],
    "Caspar Reuvens": [("Caspar Reuvens", "en")],
    "Maurice d'Hérisson": [("Maurice d'Irisson d'Hérisson", "fr"), ("Maurice d'Irisson d'Hérisson", "en")],
    "Jewish Museum (New York)": [("Jewish Museum of New York", "fr"), ("Jewish Museum (Manhattan)", "en")],
    "Penn Museum": [("Musée d'archéologie et d'anthropologie de l'université de Pennsylvanie", "fr"), ("Penn Museum", "en")],
    "Alfred Louis Delattre": [("Alfred-Louis Delattre", "fr")],
}
CONTROLE = {"Nathan Davis": "Carthage", "Thomas Reade": "Tunis", "Magenta (cuirassé)": "Toulon",
            "Byrsa": "Carthage", "Maurice d'Hérisson": "Tunisie", "Jean Émile Humbert": "Carthage"}

def lire(titre, langue):
    url = f"https://{langue}.wikipedia.org/wiki/" + urllib.parse.quote(titre.replace(" ", "_"))
    try:
        p = brut(url)
    except urllib.error.HTTPError:
        return None
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', p)
    t = re.search(r"<title>(.*?) [—-] Wikip", p)
    homonymie = ("homonymie" in p[:200000].lower() and 'id="homonymie"' in p) or "disambigbox" in p or "Cette page d’homonymie" in p or "Cette page d'homonymie" in p
    return {"url": canon.group(1) if canon else url, "titre": html.unescape(t.group(1)) if t else titre,
            "homonymie": homonymie, "texte": p}

out, ecartes = [], []
for c in json.load(open(sys.argv[1], encoding="utf-8")):
    essais = [(c["titre"], "fr")] + REPLIS.get(c["terme"], []) + [(c["titre"], "en")]
    retenu, raisons = None, []
    for titre, langue in essais:
        r = lire(titre, langue)
        if r is None: raisons.append(f"{langue}:{titre} absent"); continue
        if r["homonymie"]: raisons.append(f"{langue}:{titre} homonymie"); continue
        mot = CONTROLE.get(c["terme"])
        if mot and mot not in r["texte"]: raisons.append(f"{langue}:{titre} sans « {mot} »"); continue
        retenu = {"terme": c["terme"], "motif": c["motif"], "url": r["url"], "langue": langue, "titre_final": r["titre"]}
        break
    if retenu: out.append(retenu)
    else: ecartes.append({"terme": c["terme"], "ecarte": " ; ".join(raisons)})
    print(c["terme"], "->", retenu["url"] if retenu else "ÉCARTÉ " + " ; ".join(raisons), file=sys.stderr, flush=True)
json.dump(out + ecartes, sys.stdout, ensure_ascii=False, indent=1)
