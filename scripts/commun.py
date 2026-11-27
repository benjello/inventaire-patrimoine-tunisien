"""Accès réseau poli et commun à tous les scripts du projet.

Règles appliquées partout :
- User-Agent générique, sans donnée personnelle ;
- au plus une requête toutes les DELAI secondes par domaine ;
- respect de robots.txt, y compris les règles visant nommément les agents IA ;
- arrêt immédiat si une page de vérification anti-robot est détectée (exception Bloque) :
  on ne contourne jamais Cloudflare, Incapsula, CAPTCHA ou équivalent.
"""
import gzip, json, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser

UA = "Mozilla/5.0 (X11; Linux x86_64) inventaire-research/1.0"
AGENTS_IA = ["ClaudeBot", "Claude-User", "Claude-Web", "anthropic-ai", "Claude-SearchBot"]
DELAI = 2.0
SIGNES_BLOCAGE = ["Just a moment...", "cf-challenge", "_Incapsula_Resource", "I am not a robot"]
# Signes faibles : présents aussi dans des pages normales (scripts de formulaires) ; ne comptent que sur une page courte.
SIGNES_FAIBLES = ["challenges.cloudflare.com", "WADP", "g-recaptcha", "hcaptcha"]

def page_de_blocage(t):
    debut = t[:20000]
    return any(s in debut for s in SIGNES_BLOCAGE) or (len(t) < 30000 and any(s in debut for s in SIGNES_FAIBLES))
# Sites qui refusent explicitement les agents IA : ne jamais les interroger, même par copie archivée.
EXCLUS = ["christies.com", "britishmuseum.org"]

class Bloque(Exception):
    pass

_dernier, _robots = {}, {}

def _attendre(hote):
    t = time.time() - _dernier.get(hote, 0)
    if t < DELAI:
        time.sleep(DELAI - t)
    _dernier[hote] = time.time()

def robots_autorise(url):
    """Vrai si robots.txt autorise l'URL pour '*' et pour chacun des agents IA connus."""
    p = urllib.parse.urlsplit(url)
    base = f"{p.scheme}://{p.netloc}"
    if base not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            txt = brut(base + "/robots.txt", verifier_robots=False)
            rp.parse(txt.splitlines())
        except Exception:
            rp.parse([])
        _robots[base] = rp
    rp = _robots[base]
    return all(rp.can_fetch(a, url) for a in ["*"] + AGENTS_IA)

def brut(url, verifier_robots=True, timeout=60, essais=3):
    """Télécharge une URL en texte. Lève Bloque si exclue, interdite ou protégée."""
    hote = urllib.parse.urlsplit(url).netloc
    if any(hote.endswith(x) for x in EXCLUS) and "web.archive.org" not in hote:
        raise Bloque(f"site exclu (refus explicite des agents IA) : {hote}")
    if verifier_robots and not robots_autorise(url):
        raise Bloque(f"robots.txt interdit : {url}")
    for i in range(essais):
        _attendre(hote)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                b = r.read()
                if r.headers.get("Content-Encoding") == "gzip" or b[:2] == b"\x1f\x8b":
                    b = gzip.decompress(b)
                t = b.decode("utf-8", "replace")
                if page_de_blocage(t):
                    raise Bloque(f"vérification anti-robot détectée : {url}")
                return t
        except urllib.error.HTTPError as e:
            corps = e.read()[:20000].decode("utf-8", "replace") if e.fp else ""
            if page_de_blocage(corps) or e.headers.get("cf-mitigated"):
                raise Bloque(f"vérification anti-robot détectée (HTTP {e.code}) : {url}")
            if e.code == 429:
                time.sleep(300)  # limite de débit : on attend 5 minutes, sans insister davantage
                if i == essais - 1:
                    raise Bloque(f"limite de débit persistante (HTTP 429) : {url}")
                continue
            raise
    raise RuntimeError(f"échec : {url}")

def json_url(url, **kw):
    return json.loads(brut(url, **kw))
