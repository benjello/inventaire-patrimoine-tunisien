"""Lit des pages de Wikimedia Commons autorisées par robots.txt (/wiki/File:… et /wiki/Category:…).

L'API de Commons (/w/api.php) est interdite aux robots par robots.txt : ce script la remplace.
Usage :
  python3 -I scripts/commons_pages.py fichier "File:Nom.jpg" ["File:…" …]   -> JSON : licence, auteur, description, miniature 960 px (largeurs standard de Wikimedia : 800 px est refusé)
  python3 -I scripts/commons_pages.py categorie "Category:Carthage Treasure"  -> liste des fichiers de la catégorie
"""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from commun import brut

BASE = "https://commons.wikimedia.org/wiki/"
nettoie = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def cellule(page, ident):
    m = re.search(r'id="' + ident + r'"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', page, re.S)
    return nettoie(m.group(1))[:600] if m else ""

def fichier(titre):
    url = BASE + urllib.parse.quote(titre.replace(" ", "_"))
    p = brut(url).replace("&#95;", "_")  # Commons échappe les « _ » dans les attributs
    orig = re.search(r'<div class="fullMedia">.*?href="(https://upload\.wikimedia\.org/wikipedia/commons/([0-9a-f])/([0-9a-f]{2})/([^"?]+))', p, re.S)
    licences = sorted(set(nettoie(x) for x in re.findall(r'class="licensetpl_short"[^>]*>(.*?)</span>', p, re.S)))
    vignette = ""
    if orig:
        nom = orig.group(4)
        vignette = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{orig.group(2)}/{orig.group(3)}/{nom}/960px-{nom}"
        if nom.lower().endswith((".tif", ".tiff", ".pdf", ".djvu")): vignette += ".jpg"
    return {"titre": titre, "url_commons": url, "original": orig.group(1) if orig else "", "url_image": vignette,
            "licence": " / ".join(licences), "auteur": cellule(p, "fileinfotpl_aut"),
            "description": cellule(p, "fileinfotpl_desc"), "source": cellule(p, "fileinfotpl_src"),
            "categories": re.findall(r'href="/wiki/Category:([^"]+)"', p)[:30]}

def categorie(titre):
    p = brut(BASE + urllib.parse.quote(titre.replace(" ", "_")))
    return sorted(set(urllib.parse.unquote(x).replace("_", " ") for x in re.findall(r'href="/wiki/(File:[^"]+)"', p)))

if __name__ == "__main__":
    mode, args = sys.argv[1], sys.argv[2:]
    res = [fichier(t) for t in args] if mode == "fichier" else {t: categorie(t) for t in args}
    json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
