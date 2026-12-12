"""Coordonnées des lieux de la carte (docs/carte.html), toutes sourcées.

- Lieux d'origine en Tunisie : gazetier Pleiades (pleiades.stoa.org, CC BY 3.0),
  sauf Kairouan, absente de Pleiades : Natural Earth (domaine public).
- Villes des musées : Natural Earth, couche « populated places » 1:10m (domaine public).
- Fond de carte (côtes, frontières) : Natural Earth 1:110m et 1:50m (domaine public).

Un lieu dont aucune de ces sources ne donne les coordonnées reste sans coordonnées :
la page le liste sous la carte, sans le placer.

Usage :
  python3 -I scripts/lieux.py --pleiades places.csv --ne dossier_natural_earth
      reconstruit data/lieux.json et docs/fond_carte.json à partir des fichiers sources
      (places.csv du dépôt isawnyu/pleiades.datasets, data/gis/ ;
       ne_10m_populated_places_simple, ne_110m_land, ne_50m_land, ne_50m_admin_0_countries
       en GeoJSON, dépôt nvkelso/natural-earth-vector, geojson/).
  python3 -I scripts/lieux.py
      contrôle seulement : chaque fiche trouve-t-elle son lieu ? puis recopie
      data/lieux.json dans docs/lieux.json.
"""
import argparse, csv, json, math, os, re, shutil, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PLEIADES = "https://pleiades.stoa.org/places/"
NE = "https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/"

# Lieux d'origine. « motif » est cherché dans le champ site_origine de la fiche (insensible à la casse) ;
# quand plusieurs lieux correspondent, celui qui apparaît le plus tôt dans le texte l'emporte.
ORIGINES = [
    ("carthage", "Carthage", r"Carthag|Byrsa|Dermech|Malga|Bordj.?Djedid|Sainte-Monique|tophet", ("pleiades", "314921")),
    ("utique", "Utique", r"Utique|Utica|Bou Chat", ("pleiades", "315248")),
    ("sousse", "Sousse (Hadrumète)", r"Hadrum|Sousse", ("pleiades", "324716")),
    ("dougga", "Dougga (Thugga)", r"Dougga|Thugga", ("pleiades", "315223")),
    ("el-jem", "El Jem (Thysdrus)", r"El D?jem|Thysdrus", ("pleiades", "324835")),
    ("le-kef", "Le Kef (Sicca Veneria)", r"Le Kef|Sicca", ("pleiades", "315152")),
    ("agbia", "Agbia (Aïn Hedja)", r"Agbia|Aïn Hedja", ("pleiades", "314857")),
    ("tunis", "Tunis", r"\bTunis\b|Tunès|Qallaline|Sidi Ghrib", ("pleiades", "315233")),
    ("nabeul", "Nabeul (Neapolis)", r"Nabeul", ("pleiades", "315093")),
    ("djerba", "Djerba", r"Djerba", ("pleiades", "344440")),
    ("kairouan", "Kairouan", r"Kairouan|Qairawan|Qayrawan", ("ne", "Qairouan|Tunisia")),
    ("sabra", "Sabra al-Mansuriya", r"Sabra", None),
]
# Mentions qui ne permettent pas de placer l'objet, même si un nom de lieu y figure.
NON_LOCALISE = r"Kairouan non mentionné|pages restantes sont conservées|Algérie ou Tunisie|Afrique proconsulaire \(sites|Suas"
# Attribution incertaine : le lieu est retenu mais signalé comme tel.
INCERTAIN = r"\?|probabl|peut-être|possibly|attribu|suppos|selon|dit provenir|incertain|réput|rattache|style|environs|poco credibile|doublet"

# Villes des musées : clé = champ ville_pays de la fiche ; nom et pays tels que Natural Earth les écrit.
VILLES = {
    "Londres, Royaume-Uni": "London|United Kingdom", "Paris, France": "Paris|France",
    "Leyde, Pays-Bas": None, "Philadelphie, États-Unis": "Philadelphia|United States of America",
    "New York, États-Unis": "New York|United States of America", "Massa Lombarda (Ravenne), Italie": None,
    "Doha, Qatar": "Doha|Qatar", "Alger, Algérie": "Algiers|Algeria", "Toronto, Canada": "Toronto|Canada",
    "Vienne, Autriche": "Vienna|Austria", "Berlin, Allemagne": "Berlin|Germany",
    "Los Angeles, États-Unis": "Los Angeles|United States of America", "Boston, États-Unis": "Boston|United States of America",
    "Florence, Italie": "Florence|Italy", "Cambridge, Royaume-Uni": "Cambridge|United Kingdom",
    "Stockholm, Suède": "Stockholm|Sweden", "Ann Arbor, États-Unis": "Ann Arbor|United States of America",
    "Atlanta, États-Unis": "Atlanta|United States of America", "Marseille, France": "Marseille|France",
    "Turin, Italie": "Turin|Italy", "Dublin, Irlande": "Dublin|Ireland", "Cambridge (MA), États-Unis": None,
    "Washington, États-Unis": "Washington,  D.C.|United States of America", "Raleigh, États-Unis": "Raleigh|United States of America",
    "Chantilly, France": None, "Chicago, États-Unis": "Chicago|United States of America",
    "Cleveland, États-Unis": "Cleveland|United States of America", "Budapest, Hongrie": "Budapest|Hungary",
    "Copenhague, Danemark": "København|Denmark", "Princeton, États-Unis": None, "Lille, France": "Lille|France",
    "Toulouse, France": "Toulouse|France", "Rouen, France": "Rouen|France", "Metz, France": "Metz|France",
    "Laon, France": None, "Allemagne": None,
}

# Projections (équirectangulaire, corrigée par le cosinus de la latitude moyenne), en pixels SVG.
VUES = {
    "monde": {"lon": [-125, 60], "lat": [22, 62], "largeur": 900},
    "tunisie": {"lon": [7.3, 11.7], "lat": [32.9, 37.6], "largeur": 420},
}

def proj(v):
    c = math.cos(math.radians(sum(v["lat"]) / 2))
    k = v["largeur"] / ((v["lon"][1] - v["lon"][0]) * c)
    v["k"], v["c"], v["hauteur"] = round(k, 4), round(c, 6), round((v["lat"][1] - v["lat"][0]) * k, 1)
    return lambda lon, lat: ((lon - v["lon"][0]) * c * k, (v["lat"][1] - lat) * k)

def chemins(geojson, v, garder=lambda p: True, tol=0.6):
    """Polygones projetés en chemins SVG, limités à la vue, simplifiés au demi-pixel."""
    P = proj(v); out = []
    def anneau(r):
        pts = [P(*c[:2]) for c in r]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        if max(xs) < 0 or min(xs) > v["largeur"] or max(ys) < 0 or min(ys) > v["hauteur"]:
            return ""
        s, last = [], None
        for x, y in pts:
            if last and abs(x - last[0]) < tol and abs(y - last[1]) < tol:
                continue
            s.append(f"{x:.1f},{y:.1f}"); last = (x, y)
        return "M" + "L".join(s) + "Z" if len(s) > 2 else ""
    for f in geojson["features"]:
        if not garder(f["properties"]):
            continue
        g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = "".join(anneau(r) for poly in polys for r in poly)
        if d:
            out.append(d)
    return out

def construire(pleiades_csv, ne_dir):
    csv.field_size_limit(10**9)
    want = {ref for *_, s in ORIGINES if s and s[0] == "pleiades" for ref in [s[1]]}
    pl = {}
    with open(pleiades_csv, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["id"] in want:
                pl[r["id"]] = (r["title"], float(r["representative_latitude"]), float(r["representative_longitude"]))
    pp = json.load(open(os.path.join(ne_dir, "ne_10m_populated_places_simple.geojson")))
    ne = {f"{p['name']}|{p['adm0name']}": p for p in (x["properties"] for x in pp["features"])}
    def coord(s):
        if not s:
            return {}
        if s[0] == "pleiades":
            t, la, lo = pl[s[1]]
            return {"lat": round(la, 4), "lon": round(lo, 4), "source": f"Pleiades, « {t} »", "url_source": PLEIADES + s[1]}
        p = ne[s[1]]
        return {"lat": round(p["latitude"], 4), "lon": round(p["longitude"], 4), "source": f"Natural Earth, « {p['name']} »", "url_source": NE}
    lieux = {
        "note": "Coordonnées générées par scripts/lieux.py ; ne pas modifier à la main.",
        "sources": {
            "pleiades": {"nom": "Pleiades, gazetier des lieux antiques", "url": "https://pleiades.stoa.org/", "licence": "CC BY 3.0"},
            "natural_earth": {"nom": "Natural Earth", "url": "https://www.naturalearthdata.com/", "licence": "Domaine public"},
        },
        "non_localise": NON_LOCALISE, "incertain": INCERTAIN,
        "origines": [{"id": i, "nom": n, "motif": m, **coord(s)} for i, n, m, s in ORIGINES],
        "villes": [{"cle": k, "nom": re.sub(r"\s*\(.*?\)", "", k.split(",")[0]) if k != "Cambridge (MA), États-Unis" else "Cambridge (Massachusetts)", **coord(("ne", v) if v else None)} for k, v in VILLES.items()],
    }
    json.dump(lieux, open(os.path.join(R, "data/lieux.json"), "w"), ensure_ascii=False, indent=1)
    land110 = json.load(open(os.path.join(ne_dir, "ne_110m_land.geojson")))
    pays50 = json.load(open(os.path.join(ne_dir, "ne_50m_admin_0_countries.geojson")))
    vm, vt = dict(VUES["monde"]), dict(VUES["tunisie"])
    fond = {
        "source": "Made with Natural Earth (domaine public)",
        "monde": {"vue": vm, "terres": chemins(land110, vm)},
        "tunisie": {"vue": vt, "tunisie": chemins(pays50, vt, lambda p: p["ADM0_A3"] == "TUN", tol=0.4),
                    "voisins": chemins(pays50, vt, lambda p: p["ADM0_A3"] != "TUN", tol=0.4)},
    }
    json.dump(fond, open(os.path.join(R, "docs/fond_carte.json"), "w"), ensure_ascii=False, separators=(",", ":"))

def controler():
    L = json.load(open(os.path.join(R, "data/lieux.json")))
    fiches = json.load(open(os.path.join(R, "data/fiches.json")))
    nl, inc = re.compile(L["non_localise"], re.I), re.compile(L["incertain"], re.I)
    mot = [(o, re.compile(o["motif"], re.I)) for o in L["origines"]]
    villes = {v["cle"]: v for v in L["villes"]}
    compte, sans, manque = {}, [], set()
    for f in fiches:
        s = f.get("site_origine") or ""
        m = [] if nl.search(s) else sorted((x.start(), o["id"]) for o, r in mot for x in [r.search(s)] if x)
        k = m[0][1] if m else "(non localisé)"
        compte[k] = compte.get(k, 0) + 1
        if k == "(non localisé)" and s:
            sans.append(f"{f['id']} {s}")
        if f.get("ville_pays") not in villes:
            manque.add(f.get("ville_pays"))
    print("Origines :", ", ".join(f"{k} {v}" for k, v in sorted(compte.items(), key=lambda x: -x[1])))
    print("Non localisés (texte présent) :", *sans, sep="\n  ")
    sc = [v["cle"] for v in L["villes"] if "lat" not in v]
    print("Villes sans coordonnées sourcées :", "; ".join(sc))
    if manque:
        print("ÉCHEC villes absentes de data/lieux.json :", "; ".join(map(str, manque)))
        return False
    return True

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--pleiades"); a.add_argument("--ne")
    o = a.parse_args()
    if o.pleiades and o.ne:
        construire(o.pleiades, o.ne)
    ok = controler()
    shutil.copyfile(os.path.join(R, "data/lieux.json"), os.path.join(R, "docs/lieux.json"))
    sys.exit(0 if ok else 1)
