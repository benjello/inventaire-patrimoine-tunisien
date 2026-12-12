"""Télécharge les polices du site (Google Fonts, licence SIL OFL 1.1) dans docs/polices/ pour les servir depuis le site,
sans appel à un serveur tiers. Usage : python3 -I scripts/polices.py (à relancer seulement pour changer de police ou de graisse).
Écrit docs/polices/polices.css (Spectral, IBM Plex Sans, IBM Plex Mono : latin et latin étendu)
et docs/polices/polices-ar.css (Noto Naskh Arabic : alphabet arabe)."""
import hashlib, os, re, urllib.request
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
D = R + 'docs/polices/'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
JEUX = {
    'polices.css': ('family=Spectral:ital,wght@0,500;0,700;1,500&family=IBM+Plex+Sans:wght@400;500;600'
                    '&family=IBM+Plex+Mono:wght@400;500', {'latin', 'latin-ext'}),
    'polices-ar.css': ('family=Noto+Naskh+Arabic:wght@400;600;700', {'arabic'}),
}

def lire(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60).read()

os.makedirs(D, exist_ok=True)
for sortie, (familles, sous_ensembles) in JEUX.items():
    css = lire('https://fonts.googleapis.com/css2?' + familles + '&display=swap').decode()
    blocs = re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', css, re.S)
    out = ['/* Polices servies par le site. Licence SIL Open Font License 1.1 (voir OFL.txt). Généré par le script polices.py. */']
    for sous, bloc in blocs:
        if sous not in sous_ensembles: continue
        fam = re.search(r"font-family: '([^']+)'", bloc).group(1)
        url = re.search(r'url\((https://[^)]+\.woff2)\)', bloc).group(1)
        nom = re.sub(r'[^a-z0-9]+', '-', fam.lower()) + '-' + sous + '-' + hashlib.sha1(url.encode()).hexdigest()[:8] + '.woff2'
        if not os.path.exists(D + nom):
            open(D + nom, 'wb').write(lire(url))
        out.append('/* ' + sous + ' */\n' + bloc.replace(url, nom))
    open(D + sortie, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(sortie, len(out) - 1, 'déclarations')
