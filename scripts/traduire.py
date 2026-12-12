"""Génère les pages traduites docs/ar/<page> et docs/en/<page> à partir des pages françaises de docs/.
Usage : python3 -I scripts/traduire.py [page.html ...] [--souple]

Les traductions sont dans traduction/chaines/<page>.<langue>.json : {"css": "...", "paires": [{"fr": ..., "ar"|"en": ...}, ...]}.
Chaque paire remplace un passage exact de la page française. L'en-tête (menu, langues) vient de traduction/interface.json,
les chemins vers les fichiers communs (site.css, fiches.json, data/…) sont corrigés automatiquement ;
le bloc <head> commun (description, partage, polices) est réécrit ensuite par scripts/entetes.py.
Si la page française a changé et qu'un passage est introuvable, le script s'arrête et liste les passages à mettre à jour
(--souple : écrit quand même la page, avec ces passages restés en français).
Récits de départ : généré par scripts/histoires.py (texte dans data/histoires_ar.json et data/histoires_en.json)."""
import json, os, re, sys, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entete import entete, R

CSS_AR = '''/* Arabe, de droite à gauche */
body,h1,h2,h3,h4,.site .nom,.btn,label,select,button,.sommaire b{font-family:"Noto Naskh Arabic","IBM Plex Sans",serif}
h1{line-height:1.35}h1 em{font-style:normal}
[lang="fr"],[lang="en"]{font-family:var(--body)}
.card{border-left:1px solid var(--rule);border-right:4px solid var(--c)}
.sommaire{border-left:0;border-right:2px solid var(--rule);padding-left:0;padding-right:14px}
@media (max-width:760px){.langs{right:auto;left:16px}.site .nom{padding-right:0;padding-left:150px}}'''

def chemins(t):
    """Les fichiers communs restent à la racine de docs/ : ../site.css, ../fiches.json, ../data/…
    Tout lien relatif href/src qui ne vise pas une page .html est préfixé par ../ ; de même pour fetch("x.json")."""
    t = re.sub(r'((?:href|src)=")(?!https?:|#|\.\./|/|mailto:|data:|\$\{)([^"]+)"',
               lambda m: m.group(0) if re.match(r'[^"?#]*\.html([?#].*)?$', m.group(2)) or m.group(2).startswith('?') else '%s../%s"' % (m.group(1), m.group(2)), t)
    t = re.sub(r'fetch\("(?!https?:|\.\./)([^"]+\.json)"', r'fetch("../\1"', t)
    return t.replace('.map(u=>fetch(u,', '.map(u=>fetch("../"+u,')

def generer(page, lang, souple):
    src = R + 'traduction/chaines/%s.%s.json' % (page[:-5], lang)
    d = json.load(open(src, encoding='utf-8'))
    t = open(R + 'docs/' + page, encoding='utf-8').read()
    t = t.replace('<html lang="fr">', '<html lang="%s"%s>' % (lang, ' dir="rtl"' if lang == 'ar' else ''), 1)
    t, n = re.subn(r'<header class="site">.*?</header>', lambda m: entete(lang, page), t, count=1, flags=re.S)
    if not n: sys.exit('%s : en-tête du site introuvable' % page)
    manque = []
    for p in d['paires']:
        if p['fr'] not in t: manque.append(p['fr']); continue
        t = t.replace(p['fr'], p[lang])
    if manque:
        print('%s (%s) : %d passage(s) introuvable(s) dans docs/%s, à mettre à jour dans %s :' % (page, lang, len(manque), page, src[len(R):]))
        for m in manque: print('  - ' + m[:110].replace('\n', ' '))
        if not souple: sys.exit(1)
    t = chemins(t)
    css = (CSS_AR + '\n' if lang == 'ar' else '') + d.get('css', '')
    if css.strip(): t = t.replace('</head>', '<style>\n%s\n</style>\n</head>' % css.strip(), 1)
    os.makedirs(R + 'docs/' + lang, exist_ok=True)
    open(R + 'docs/%s/%s' % (lang, page), 'w', encoding='utf-8').write(t)
    print('docs/%s/%s écrit' % (lang, page))

if __name__ == '__main__':
    souple = '--souple' in sys.argv
    pages = [a for a in sys.argv[1:] if a.endswith('.html')]
    fichiers = sorted(glob.glob(R + 'traduction/chaines/*.json'))
    faits = []
    for f in fichiers:
        nom, lang = os.path.basename(f)[:-5].rsplit('.', 1)
        if pages and nom + '.html' not in pages: continue
        generer(nom + '.html', lang, souple); faits.append(lang)
    if 'ar' in faits:  # tient à jour la liste des termes arabes à relire (docs/termes.json)
        subprocess.run([sys.executable, '-I', R + 'scripts/termes.py'], check=True)
    if faits:  # en-tête commun (description, partage, icône, polices, versions linguistiques) et sitemap
        subprocess.run([sys.executable, '-I', R + 'scripts/entetes.py'], check=True)
