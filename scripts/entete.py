"""En-tête commun du site (nom, menu, sélecteur de langue) dans les trois langues.
Les chaînes sont dans traduction/interface.json. Le français est à la racine de docs/, l'arabe dans docs/ar/, l'anglais dans docs/en/."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
I = json.load(open(R + 'traduction/interface.json', encoding='utf-8'))
LANGUES = [('fr', 'FR'), ('ar', 'عربي'), ('en', 'EN')]

def chemin(depuis, vers, page):
    """Lien relatif d'une page en langue `depuis` vers la même page en langue `vers`."""
    if depuis == vers: return page
    if depuis == 'fr': return vers + '/' + page
    return ('../' if vers == 'fr' else '../' + vers + '/') + page

def entete(lang, page):
    c = I[lang]
    nav = ''.join('<a href="%s"%s>%s</a>' % (p, ' aria-current="page"' if p == page else '', n) for p, n in zip(I['pages'], c['nav']))
    langs = ''.join('<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (chemin(lang, l, page), l, l, ' aria-current="true"' if l == lang else '', n) for l, n in LANGUES)
    return ('<header class="site"><div class="in"><a class="nom" href="index.html">%s</a><nav aria-label="%s">%s</nav>'
            '<div class="langs" aria-label="%s">%s</div></div></header>') % (c['nom'], c['menu'], nav, c['langue'], langs)

