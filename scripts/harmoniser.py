"""Harmonise le mode et la période de sortie des fiches (listes fermées).

Usage : python3 -I scripts/harmoniser.py [--controle]

- `mode_sortie` prend une valeur de MODES ; le texte d'origine est gardé dans `mode_sortie_detail`.
- `periode_sortie` prend une valeur de PERIODES ; `periode_sortie_base` dit sur quoi elle repose.
- Rien n'est inventé : une valeur n'est donnée que si la fiche (date, mode, passage cité de la source)
  la justifie. Une formule de doute (« probable », « peut-être », « (?) », « à confirmer »…) donne « Inconnu ».
- Le script est idempotent : il repart toujours de `mode_sortie_detail` quand il existe.
- Écrit data/fiches.json, docs/fiches.json, data/fiches.csv et docs/data/fiches.csv (fichier téléchargeable).
- `--controle` n'écrit rien et échoue si une fiche sort des listes fermées.

Les cas qui ne suivent pas les règles générales sont dans MODE_FICHE et PERIODE_FICHE, chacun avec sa raison.
"""
import csv, json, os, re, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'

# Valeur fermée -> définition (reprise dans METHODE.md et sur la page Méthode).
MODES = {
    'Fouille ou découverte': "objet trouvé lors de fouilles ou d'une découverte, puis emporté par le fouilleur ou pour son institution",
    'Partage de fouille': "part des trouvailles attribuée officiellement à l'institution étrangère",
    'Enlèvement': "prélèvement sur un monument en place",
    'Présent diplomatique': "don du souverain ou du gouvernement tunisien à un État ou à un souverain étranger",
    'Acquisition en mission': "acquisition faite au cours d'une mission scientifique, sans autre précision (terme du Louvre)",
    'Achat': "achat par le musée ou par un intermédiaire nommé",
    'Don': "don au musée ou à un intermédiaire nommé",
    'Legs': "legs au musée",
    'Transfert': "déplacement vers une autre institution ou un autre territoire, sans vente ni don documentés",
    'Ancien fonds': "présent dans les collections sans date ni mode d'entrée, ainsi qualifié par le musée",
    'Inconnu': "la source ne dit rien, ou seulement une hypothèse",
}
PERIODES = {
    'Antiquité': "sorti de Tunisie dans l'Antiquité",
    'Avant 1881': "sorti avant le traité du Bardo",
    'Protectorat': "sorti entre 1881 et 1956",
    'Avant 1956 (sans précision)': "sorti au plus tard pendant le Protectorat, sans qu'on sache si c'est avant ou après 1881",
    'Après 1956': "sorti après l'indépendance",
    'Inconnue': "aucune date ne permet de situer la sortie",
}
BASES = {'sortie': "date de la sortie elle-même", 'entrée': "date d'entrée dans une collection hors de Tunisie : la sortie a eu lieu au plus tard à cette date", '': ''}

# Le premier maillon documenté compte : « trouvée par X, puis achetée par l'État » est une fouille.
DEPART = {'Fouille ou découverte', 'Partage de fouille', 'Enlèvement', 'Présent diplomatique'}
DOUTE = re.compile(r"\(\?\)|probable|peut-être|vraisemblablement|déduction|à confirmer", re.I)

MODE_FICHE = {
    'TN-0088': ('Inconnu', "credit line « Family Collection » : le mode d'entrée n'est pas précisé (historique)"),
    'TN-0200': ('Achat', "sortie de Tunisie dans l'Antiquité ; trouvée à Marseille en 1845 et achetée au maçon par le musée"),
    'TN-0253': ('Don', "catalogue Smith 1904 cité dans l'historique : « Presented by J. Scott Tucker »"),
}
PERIODE_FICHE = {
    'TN-0046': ('Inconnue', '', "aucune date sur la fiche"),
    'TN-0047': ('Inconnue', '', "aucune date sur la fiche"),
    'TN-0078': ('Protectorat', 'sortie', "carreau fait pour l'exposition d'Amsterdam de 1883 et acheté à l'exposition"),
    'TN-0079': ('Protectorat', 'sortie', "carreau fait pour l'exposition d'Amsterdam de 1883"),
    'TN-0099': ('Protectorat', 'sortie', "vendu à Tunis en 1906 au Dr Glaisher (Cambridge)"),
    'TN-0100': ('Protectorat', 'sortie', "vendu à Tunis en 1906 au Dr Glaisher (Cambridge)"),
    'TN-0136': ('Inconnue', '', "fouillée avant 1914, achetée en 1973 : date de sortie inconnue"),
    'TN-0138': ('Inconnue', '', "trouvée dans les années 1940, sortie non datée"),
    'TN-0141': ('Avant 1881', 'entrée', "collection Humbert achetée par l'État néerlandais en 1821"),
    'TN-0142': ('Avant 1881', 'entrée', "arrivée aux Pays-Bas vers 1821-1824"),
    'TN-0143': ('Avant 1881', 'entrée', "arrivée aux Pays-Bas vers 1821-1824"),
    'TN-0144': ('Avant 1881', 'entrée', "arrivée aux Pays-Bas vers 1821-1824"),
    'TN-0145': ('Avant 1881', 'entrée', "arrivée aux Pays-Bas vers 1821-1824"),
    'TN-0146': ('Avant 1881', 'entrée', "arrivée aux Pays-Bas vers 1821-1824"),
    'TN-0147': ('Inconnue', '', "date « probable »"),
    'TN-0150': ('Avant 1881', 'sortie', "exposée à Vienne en 1873, offerte en 1874"),
    'TN-0152': ('Avant 1881', 'sortie', "fouille du consul Falbe, début du XIXe siècle"),
    'TN-0154': ('Inconnue', '', "seulement « avant 1963 »"),
    'TN-0166': ('Inconnue', '', "seulement « après 1858 »"),
    'TN-0171': ('Inconnue', '', "date déduite du numéro, à confirmer"),
    'TN-0172': ('Inconnue', '', "date déduite du numéro, à confirmer"),
    'TN-0173': ('Avant 1881', 'sortie', "mission de Pagni à Tunis, 1667-1668"),
    'TN-0174': ('Avant 1881', 'sortie', "mission de Pagni à Tunis, 1667-1668"),
    'TN-0175': ('Avant 1956 (sans précision)', 'entrée', "collection Venturini donnée en 1886"),
    'TN-0176': ('Avant 1956 (sans précision)', 'entrée', "envois de 1878-1886"),
    'TN-0181': ('Avant 1881', 'entrée', "don à Venturini vers 1874"),
    'TN-0182': ('Avant 1881', 'entrée', "don à Venturini vers 1874"),
    'TN-0183': ('Inconnue', '', "date déduite du numéro, à confirmer"),
    'TN-0184': ('Inconnue', '', "date déduite du numéro, à confirmer"),
    'TN-0185': ('Inconnue', '', "date suivie d'un point d'interrogation"),
    'TN-0188': ('Avant 1881', 'entrée', "publiée au catalogue de Leyde de Leemans (1842), cité dans l'historique"),
    'TN-0192': ('Avant 1956 (sans précision)', 'entrée', "léguée au British Museum en 1897"),
    'TN-0193': ('Avant 1956 (sans précision)', 'entrée', "léguée au British Museum en 1897"),
    'TN-0196': ('Protectorat', 'sortie', "don des autorités archéologiques françaises de Tunisie (donc sous le Protectorat), enregistré au British Museum en 1927"),
    'TN-0200': ('Antiquité', 'sortie', "pierre transportée dans l'Antiquité, trouvée à Marseille en 1845"),
    'TN-0201': ('Inconnue', '', "« Antiquité ou époque inconnue »"),
    'TN-0216': ('Inconnue', '', "sens de « (1880-1886) » non précisé par la source"),
    'TN-0217': ('Inconnue', '', "découverte en 1894, sortie non datée"),
    'TN-0222': ('Inconnue', '', "seulement « après 1872 »"),
    'TN-0225': ('Inconnue', '', "lot : trois lampes sans date d'entrée"),
}


def mode(texte):
    t = (texte or '').strip()
    l = t.lower()
    if not t or DOUTE.search(t) or re.match(r"(inconnu|mode d.acquisition inconnu|non indiqué)", l):
        return 'Inconnu'
    for motif, cat in [(r'présent diplomatique|don à l.empereur', 'Présent diplomatique'),
                       (r'enlèvement', 'Enlèvement'),
                       (r'partage de fouille', 'Partage de fouille'), (r'ancien fonds|fonds ancien', 'Ancien fonds'),
                       (r'acquisition en mission', 'Acquisition en mission'),
                       (r'fouille|découvert|trouvée', 'Fouille ou découverte'), (r'transfert', 'Transfert')]:
        if re.search(motif, l):
            return cat
    # sinon, le premier mot de la chaîne : « vente à Tunis puis legs » est un achat
    vus = []
    for motif, cat in [(r'\bachat|\bachet|\bvente', 'Achat'), (r'\bdon(s|ation|née?s?)?\b|presented', 'Don'), (r'\blegs\b|\blégu', 'Legs')]:
        m = re.search(motif, l)
        if m:
            vus.append((m.start(), cat))
    return min(vus)[1] if vus else 'Inconnu'


def tranche(y):
    return 'Avant 1881' if y < 1881 else ('Protectorat' if 1881 < y <= 1956 else ('Après 1956' if y > 1956 else None))


def periode(date, cat):
    """Renvoie (période, base) d'après la date de sortie et le mode harmonisé."""
    d = (date or '').strip()
    m = re.fullmatch(r'(avant )?(\d{4})(?:-(\d{1,4}))?', d)
    if not m:
        return 'Inconnue', ''
    y1 = int(m.group(2))
    y2 = int(m.group(2)[:4 - len(m.group(3))] + m.group(3)) if m.group(3) else y1
    if m.group(1):  # « avant 1898 » : terme
        return ('Avant 1881', 'entrée') if y1 <= 1881 else (('Avant 1956 (sans précision)', 'entrée') if y1 <= 1956 else ('Inconnue', ''))
    if cat in DEPART:
        a, b = tranche(y1), tranche(y2)
        return (a, 'sortie') if a and a == b else ('Avant 1956 (sans précision)', 'sortie') if y2 <= 1956 else ('Inconnue', '')
    # sinon la date est celle de l'entrée dans une collection : la sortie a eu lieu au plus tard ce jour-là
    if y2 < 1881:
        return 'Avant 1881', 'entrée'
    if y2 <= 1956:
        return 'Avant 1956 (sans précision)', 'entrée'
    return 'Inconnue', ''


def harmoniser(f):
    texte = f.get('mode_sortie_detail') or f.get('mode_sortie', '')
    cat = MODE_FICHE.get(f['id'], (mode(texte),))[0]
    f['mode_sortie'] = cat
    f['mode_sortie_detail'] = '' if (texte or '').strip().lower() == cat.lower() else (texte or '').strip()
    if f['id'] in PERIODE_FICHE:
        f['periode_sortie'], f['periode_sortie_base'] = PERIODE_FICHE[f['id']][:2]
    else:
        f['periode_sortie'], f['periode_sortie_base'] = periode(f.get('date_sortie', ''), cat)
    return f


def controle(base):
    err = [f"{f['id']} : {k}={f.get(k)!r}" for f in base for k, liste in
           [('mode_sortie', MODES), ('periode_sortie', PERIODES), ('periode_sortie_base', BASES)] if f.get(k, '') not in liste]
    return err


def ecrire(base):
    json.dump(base, open(R + 'data/fiches.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(base, open(R + 'docs/fiches.json', 'w'), ensure_ascii=False, indent=1)
    cols = list(csv.reader(open(R + 'data/fiches.csv')))[0]
    for c in ['mode_sortie_detail', 'periode_sortie_base', 'historique', 'lot']:
        if c not in cols:
            i = cols.index('mode_sortie') + 1 if c == 'mode_sortie_detail' else (cols.index('periode_sortie') + 1 if c == 'periode_sortie_base' else len(cols))
            cols.insert(i, c)
    for chemin in ['data/fiches.csv', 'docs/data/fiches.csv']:
        with open(R + chemin, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
            w.writeheader()
            [w.writerow(x) for x in base]


if __name__ == '__main__':
    base = json.load(open(R + 'data/fiches.json'))
    if '--controle' in sys.argv:
        err = controle(base)
        print('\n'.join(err) or f'{len(base)} fiches conformes aux listes fermées')
        sys.exit(1 if err else 0)
    avant = {f['id']: (f.get('mode_sortie', ''), f.get('periode_sortie', '')) for f in base}
    for f in base:
        harmoniser(f)
    err = controle(base)
    if err:
        sys.exit('\n'.join(err))
    ecrire(base)
    from collections import Counter
    print('modes :', dict(Counter(f['mode_sortie'] for f in base).most_common()))
    print('périodes :', dict(Counter(f['periode_sortie'] for f in base).most_common()))
    print('périodes changées :', sum(avant[f['id']][1] != f['periode_sortie'] for f in base))
