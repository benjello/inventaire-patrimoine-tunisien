# Inventaire du patrimoine tunisien conservé à l'étranger

Inventaire public et sourcé des biens culturels tunisiens dispersés (musées étrangers, marché de l'art), publié sur https://benjello.github.io/inventaire-patrimoine-tunisien/ (dossier `docs/`).

## Où est la mémoire du travail
- `BACKLOG.md` : ce qui reste à faire, avec l'état de chaque chantier.
- `JOURNAL.md` : chaque tentative de collecte (site, méthode, résultat, décision). Le lire avant de retenter un site.
- `METHODE.md` et `docs/methode.html` : méthode publiée.
- `data/` : données. `data/fiches.json` (fiches), `data/brut/` (lots non fusionnés, notes de recherche), `data/archives.csv` (captures Wayback), `data/marche_art.csv`, `data/images_complementaires.csv`.
- `scripts/` : scripts de collecte réutilisables (voir `scripts/README.md`).
- `.claude/agents/` : agents `archiviste`, `collecteur` (Haiku) et `verificateur` (Sonnet).
- `prive/` (ignoré par git) : courriers nominatifs et suivi des envois. `pages/`, `images/` : copies locales non publiées.

## Règles de collecte
- User-Agent générique, une requête toutes les 2 s par site, respect de robots.txt y compris les règles visant les agents IA.
- Ne jamais contourner une vérification anti-robot, un CAPTCHA ou un refus explicite des agents IA. Sites exclus : christies.com, britishmuseum.org (y compris par copies archivées).
- Images sous droits : garder l'URL, ne pas télécharger. Seules les images libres ou du domaine public vont dans `images/`.
- Marché de l'art : aucun nom d'acheteur ni de vendeur particulier vivant.
- Droit tunisien : à respecter sans exception.

## Règles de rédaction
- Toute affirmation publiée a une source. Séparer établi, discuté et non établi (agent `verificateur`).
- Aucune donnée personnelle dans les fichiers publiés.
- Pas de mention de Claude dans les commits.
