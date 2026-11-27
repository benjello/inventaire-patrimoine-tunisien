# Scripts de collecte

Tous les scripts passent par `commun.py` : User-Agent générique, une requête toutes les 2 s par domaine, respect de robots.txt (y compris les règles visant les agents IA), arrêt sur toute vérification anti-robot. Sites exclus : Christie's et British Museum (refus explicite des agents IA).

| Script | Rôle |
|---|---|
| `verifier_acces.py URL...` | Teste l'accès à des sites et ajoute le résultat à `JOURNAL.md` |
| `louvre_notice.py ark...` | Lit des notices du Louvre par identifiant ark, sortie au format des fiches |
| `commons.py "requête"` | Cherche sur Wikimedia Commons, avec licence et auteur |
| `wayback.py urls.txt sortie.tsv` | Demande l'archivage sur la Wayback Machine (une demande / 10 s) |
| `ocr_jort.sh liste.txt sortie/` | OCR des fascicules anciens du JORT (arabe), avec cache |
| `jort_cherche.py dossier "motif"` | Cherche des mots-clés dans l'OCR du JORT |
| `cis_planches.py tome volume.txt` | Relie les numéros du CIS I à leur planche à partir de l'OCR |

Lancer Python avec `-I` quand le script lit des fichiers téléchargés.
