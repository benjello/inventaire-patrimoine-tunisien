# Scripts de collecte

Tous les scripts passent par `commun.py` : User-Agent générique, une requête toutes les 2 s par domaine, respect de robots.txt (y compris les règles visant les agents IA), arrêt sur toute vérification anti-robot. Sites exclus : Christie's et British Museum (refus explicite des agents IA).

| Script | Rôle |
|---|---|
| `verifier_acces.py URL...` | Teste l'accès à des sites et ajoute le résultat à `JOURNAL.md` |
| `louvre_notice.py ark...` | Lit des notices du Louvre par identifiant ark, sortie au format des fiches |
| `commons_pages.py fichier/categorie …` | Lit les pages de fichiers et de catégories de Wikimedia Commons (licence, auteur, vignette) ; remplace `commons.py` (API interdite par robots.txt) |
| `wayback.py urls.txt sortie.tsv` | Demande l'archivage sur la Wayback Machine (une demande / 10 s) |
| `ocr_jort.sh liste.txt sortie/` | OCR des fascicules anciens du JORT (arabe), avec cache |
| `jort_cherche.py dossier "motif"` | Cherche des mots-clés dans l'OCR du JORT |
| `cis_planches.py tome volume.txt` | Relie les numéros du CIS I à leur planche à partir de l'OCR |
| `archive_texte.py ID "motif"` | Cherche des mots-clés dans le texte OCR d'un livre d'archive.org (avec cache) |
| `verifier_liens.py` | Contrôle les liens croisés presse ↔ fiches ↔ histoires (identifiants existants, copie publiée à jour) |

Lancer Python avec `-I` quand le script lit des fichiers téléchargés.

## Production du site

| Script | Rôle |
|---|---|
| `fusion.py <lot>.json...` | Fusionne des lots bruts de `data/brut/` dans `data/fiches.json`, `docs/fiches.json`, `data/fiches.csv` et `docs/data/fiches.csv`, sans renuméroter ; calcule la valeur patrimoniale et harmonise la sortie avec `harmoniser.py` |
| `harmoniser.py [--controle]` | Ramène `mode_sortie` et `periode_sortie` à des listes fermées (texte d'origine dans `mode_sortie_detail`, base de la période dans `periode_sortie_base`). Les cas particuliers sont listés dans le script avec leur raison. `--controle` vérifie sans écrire |
| `histoires.py` | Régénère `docs/histoires.html`, `docs/ar/histoires.html` et `docs/en/histoires.html` ; le texte français des histoires (établi, discuté, hypothèse) est dans le script, les traductions dans `data/histoires_ar.json` et `data/histoires_en.json` |
| `entetes.py` | Écrit l'en-tête commun de chaque page (description, aperçu de partage, adresse canonique, icône, polices du site), le lien « Aller au contenu » et `docs/sitemap.xml`. Relancé par `histoires.py`, `accueil_ar.py` et `contribuer_ar.py` ; à lancer après toute nouvelle page (l'ajouter à sa liste `PAGES`) |
| `polices.py` | Télécharge une fois les polices (Google Fonts, licence OFL) dans `docs/polices/` pour les servir depuis le site |
| `images_partage.js` | Produit l'image d'aperçu de partage (FR et AR) et les icônes PNG à partir de `docs/favicon.svg`. Même serveur local que `verifier_site.js` |
| `doublons.py` | Liste les doublons probables (même numéro d'inventaire, titres très proches), sans rien modifier |
| `lieux.py` | Coordonnées sourcées de la carte : contrôle que chaque fiche trouve son lieu et recopie `data/lieux.json` dans `docs/lieux.json` ; avec `--pleiades places.csv --ne dossier`, reconstruit aussi les coordonnées et le fond de carte (`docs/fond_carte.json`) |
| `verifier_site.js` | Contrôle toutes les pages à 390 et 1280 px : erreurs JavaScript, contenu présent, pas de débordement horizontal. Lancer d'abord `(cd docs && python3 -m http.server 8765 &)` |

- `sync_agents.py` : recopie les agents de `.claude/agents/` vers `.opencode/agent/` et met à jour la liste des agents dans `AGENTS.md`. À relancer après toute modification d'un agent.
- `images_fusion.py` : ajoute aux fiches les images d'un lot `[{id, url_image, licence_image, url_source}]`, sans jamais remplacer une image existante.
- `traduire.py [page.html …] [--souple]` : génère `docs/ar/` et `docs/en/` à partir des pages françaises et des chaînes de `traduction/chaines/*.json` (en-tête commun : `entete.py` et `traduction/interface.json`). S'arrête en listant les passages introuvables si une page française a changé. À relancer après toute modification d'une page française.
- `image_manuelle.py` : affecte à une fiche une image copiée à la main depuis la notice d'un musée.
