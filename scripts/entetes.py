"""Écrit l'en-tête commun (<head>) de chaque page du site : description, aperçu de partage (Open Graph, Twitter),
adresse canonique, versions linguistiques, icône d'onglet, polices servies par le site. Ajoute aussi le lien
« Aller au contenu » au début du corps, et écrit docs/sitemap.xml (à déclarer dans Google Search Console :
un site de projet GitHub Pages n'a pas de robots.txt à la racine du domaine).
Usage : python3 -I scripts/entetes.py. Les scripts qui génèrent des pages (histoires.py, traduire.py)
le relancent eux-mêmes. Pour une nouvelle page, l'ajouter à PAGES ci-dessous.
Le bloc est encadré par <!-- entete --> … <!-- /entete --> : il est remplacé à chaque passage, ne pas le modifier à la main."""
import datetime, html, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
BASE = 'https://benjello.github.io/inventaire-patrimoine-tunisien/'
NOM = {'fr': "Patrimoine tunisien à l'étranger", 'ar': 'التراث التونسي في الخارج', 'en': 'Tunisian heritage abroad'}
ALLER = {'fr': 'Aller au contenu', 'ar': 'انتقل إلى المحتوى', 'en': 'Skip to content'}
LOCALE = {'fr': 'fr_FR', 'ar': 'ar_TN', 'en': 'en_GB'}
LANGUES = ['fr', 'ar', 'en']

# chemin (sous docs/) : description
PAGES = {
    'index.html': "Inventaire sourcé des biens culturels sortis de Tunisie et conservés dans les musées étrangers.",
    'inventaire.html': "Les fiches de l'inventaire : objets sortis de Tunisie, musée qui les conserve, numéro d'inventaire et notice officielle.",
    'carte.html': "Carte des objets tunisiens conservés à l'étranger : lieux d'origine en Tunisie et villes des musées qui les détiennent.",
    'histoires.html': "Comment des objets ont quitté la Tunisie : récits sourcés, qui séparent ce qui est établi de ce qui reste discuté.",
    'textes.html': "Droit tunisien du patrimoine, conventions internationales et droit des pays qui détiennent les objets, avec leurs sources.",
    'presse.html': "Articles de presse sur le patrimoine tunisien conservé à l'étranger, les ventes contestées et les restitutions.",
    'methode.html': "Comment les fiches de l'inventaire sont réunies, vérifiées et classées, et quelles sources sont utilisées.",
    'contribuer.html': "Aider l'inventaire : signaler un objet, une photo, une archive ou un article, ou relire une traduction.",
    'ar/index.html': "جرد موثّق بالمصادر للممتلكات الثقافية التي خرجت من تونس وتحتفظ بها متاحف أجنبية.",
    'ar/histoires.html': "كيف غادرت قطع تونس: قصص موثّقة تفصل بين الثابت وما لا يزال محلّ نقاش.",
    'ar/contribuer.html': "ساعد الجرد: أبلغ عن قطعة أو صورة أو أرشيف أو مقال، أو راجع ترجمة.",
    'ar/inventaire.html': "بطاقات الجرد: قطع خرجت من تونس، والمتحف الذي يحتفظ بها، ورقم جردها، وبطاقتها الرسمية.",
    'ar/textes.html': "القانون التونسي للتراث، والاتفاقيات الدولية، وقانون البلدان التي تحتفظ بالقطع، مع مصادرها.",
    'ar/presse.html': "مقالات صحفية عن التراث التونسي المحفوظ في الخارج، والبيوع المتنازع عليها، والاسترجاع.",
    'ar/methode.html': "كيف تُجمع بطاقات الجرد ويُتحقّق منها وتُصنّف، وما المصادر المعتمدة.",
    'ar/carte.html': "خريطة القطع التونسية المحفوظة في الخارج: أماكن منشئها في تونس ومدن المتاحف التي تحتفظ بها.",
    'en/carte.html': "Map of Tunisian objects held abroad: places of origin in Tunisia and the cities of the museums that hold them.",
    'en/index.html': "A sourced inventory of cultural property that left Tunisia and is held in museums abroad.",
    'en/inventaire.html': "The inventory records: objects that left Tunisia, the museum that holds them, inventory number and official record.",
    'en/histoires.html': "How objects left Tunisia: sourced stories that separate what is established from what is still disputed.",
    'en/textes.html': "Tunisian heritage law, international conventions and the law of the countries holding the objects, with their sources.",
    'en/presse.html': "Press articles about Tunisian heritage held abroad, contested sales and restitutions.",
    'en/methode.html': "How the inventory records are gathered, checked and classified, and which sources are used.",
    'en/contribuer.html': "Help the inventory: report an object, a photo, an archive or an article, or review a translation.",
}

def bloc(chemin, titre, desc):
    lang = chemin[:2] if chemin[:3] in ('ar/', 'en/') else 'fr'
    ar = lang == 'ar'
    pre = '' if lang == 'fr' else '../'
    base_page = chemin[3:] if lang != 'fr' else chemin
    url = BASE + ('' if chemin == 'index.html' else chemin.replace('index.html', ''))
    e = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')
    img = BASE + ('apercu-ar.png' if ar else 'apercu.png')
    L = [
        '<!-- entete -->',
        '<meta name="description" content="%s">' % e(desc),
        '<link rel="canonical" href="%s">' % url,
        '<link rel="license" href="https://creativecommons.org/licenses/by/4.0/%s">' % {'fr': 'deed.fr', 'ar': 'deed.ar', 'en': ''}[lang],
    ]
    versions = [l for l in LANGUES if (base_page if l == 'fr' else l + '/' + base_page) in PAGES]
    if len(versions) > 1:
        adr = lambda l: BASE + ('' if l == 'fr' else l + '/') + ('' if base_page == 'index.html' else base_page)
        L += ['<link rel="alternate" hreflang="%s" href="%s">' % (l, adr(l)) for l in versions]
        L += ['<link rel="alternate" hreflang="x-default" href="%s">' % adr('fr')]
    L += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="%s">' % e(NOM[lang]),
        '<meta property="og:locale" content="%s">' % LOCALE[lang],
        '<meta property="og:title" content="%s">' % e(titre),
        '<meta property="og:description" content="%s">' % e(desc),
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:image" content="%s">' % img,
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="%s">' % e(NOM[lang]),
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#6b1f4f">',
        '<link rel="icon" href="%sfavicon.svg" type="image/svg+xml">' % pre,
        '<link rel="icon" href="%sfavicon-32.png" sizes="32x32" type="image/png">' % pre,
        '<link rel="apple-touch-icon" href="%sapple-touch-icon.png">' % pre,
        '<link rel="stylesheet" href="%spolices/polices.css">' % pre,
    ]
    if ar or base_page == 'contribuer.html':  # la page Participer affiche aussi des termes arabes
        L.append('<link rel="stylesheet" href="%spolices/polices-ar.css">' % pre)
    L.append('<!-- /entete -->')
    return '\n'.join(L)

def traiter(chemin, desc):
    p = R + 'docs/' + chemin
    t = open(p, encoding='utf-8').read()
    lang = chemin[:2] if chemin[:3] in ('ar/', 'en/') else 'fr'
    # anciens éléments remplacés par le bloc
    t = re.sub(r'<!-- entete -->.*?<!-- /entete -->\n?', '', t, flags=re.S)
    t = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*">\n?', '', t)
    t = re.sub(r'<meta name="description" content="[^"]*">\n?', '', t, count=1)
    m = re.search(r'<title>(.*?)</title>\n?', t)
    titre = html.unescape(m.group(1))
    t = t[:m.end()] + ('' if t[m.end()-1] == '\n' else '\n') + bloc(chemin, titre, desc) + '\n' + t[m.end():]
    # lien d'évitement, cible sur <main>
    lien = '<a class="aller" href="#contenu">%s</a>' % ALLER[lang]
    if 'class="aller"' in t:
        t = re.sub(r'<a class="aller" href="#contenu">[^<]*</a>', lien, t, count=1)
    else:
        t = t.replace('<body>', '<body>\n' + lien, 1)
    if not re.search(r'<main[^>]*\bid="contenu"', t):
        t = re.sub(r'<main\b', '<main id="contenu" tabindex="-1"', t, count=1)
    elif not re.search(r'<main id="contenu" tabindex="-1"', t):
        t = t.replace('<main id="contenu"', '<main id="contenu" tabindex="-1"', 1)
    open(p, 'w', encoding='utf-8').write(t)

def date_modif(chemin):
    try:
        d = subprocess.run(['git', '-C', R, 'log', '-1', '--format=%cs', '--', 'docs/' + chemin],
                           capture_output=True, text=True).stdout.strip()
    except OSError:
        d = ''
    return d or datetime.date.today().isoformat()

for chemin, desc in PAGES.items():
    traiter(chemin, desc)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for chemin in PAGES:
    url = BASE + ('' if chemin == 'index.html' else chemin.replace('index.html', ''))
    sm.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (url, date_modif(chemin)))
sm.append('</urlset>')
open(R + 'docs/sitemap.xml', 'w', encoding='utf-8').write('\n'.join(sm) + '\n')
print('en-têtes écrits :', len(PAGES), 'pages ; sitemap.xml à jour')
