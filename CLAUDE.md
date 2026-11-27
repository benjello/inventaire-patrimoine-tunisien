# Inventaire du patrimoine tunisien conservé à l'étranger

Mémoire du projet pour Claude Code. À lire avant toute session de travail.

## But

Inventaire sourcé des biens culturels sortis de Tunisie et conservés hors du pays, publié sur GitHub Pages (`docs/`), pour appuyer des demandes de restitution. Les sources doivent être aussi inattaquables que possible, et toutes sont notées.

## Règles (non négociables)

- **Tout sourcer.** Chaque champ vient d'une source citée, de préférence la notice officielle du musée. Un champ sans source reste vide. Rien de mémoire.
- **Séparer** ce qui est établi, discuté (sources en désaccord, citées côte à côte) et hypothétique.
- **Accès aux sites :** respecter robots.txt, y compris les règles visant les agents d'IA ; ne jamais contourner une vérification anti-robot (Cloudflare, CAPTCHA, Anubis, 429). Le noter dans `JOURNAL.md` et passer aux sources secondaires.
- **Wayback Machine :** seulement si le robots.txt du site à la date de la capture l'autorisait ET si son robots.txt actuel ne refuse pas les agents d'IA. Exclus : Christie's, British Museum. Texte et métadonnées seulement. Citer l'URL d'origine et la capture datée.
- **Images :** jamais téléchargées depuis le Louvre (robots.txt). Le site les affiche depuis le musée, avec leur crédit.
- **Données personnelles :** aucune dans le dépôt public. Coordonnées nominatives, courriers signés et suivi des envois vont dans `prive/` (ignoré par git).
- **Droit tunisien :** à respecter en toutes circonstances (Code du patrimoine, loi 94-35).
- **Périmètre :** le patrimoine national (œuvres, objets archéologiques, manuscrits, objets de culte, y compris le patrimoine juif tunisien), pas les biens des particuliers.
- **Restitution :** seul l'État tunisien peut la demander ; le projet prépare les dossiers.

## Structure

- `data/fiches.json`, `data/fiches.csv`, `docs/fiches.json` : les fiches (identifiants `TN-xxxx`, jamais renumérotés).
- `data/brut/` : lots bruts avant fusion, dossiers de recherche (`histoires_dossiers.md`, `acteurs_biographies.md`, `spoliations_juifs_tunisie.md`).
- `docs/` : le site (`index.html`, `histoires.html`, `textes.html`, `methode.html`, `maquettes/`).
- `scripts/` : outils réutilisables (voir `scripts/README.md`).
- `.claude/agents/` : agents spécialisés (collecteur, archiviste, intégrateur sur Haiku ; vérificateur sur Sonnet).
- `BACKLOG.md` : ce qui reste à faire. `JOURNAL.md` : toutes les tentatives, réussies ou non. `METHODE.md` : méthode publiée.

## Économiser les tokens

- Le répétitif passe par les scripts et les agents légers : relevé de notices (`collecteur`), archivage (`archiviste`), fusion et contrôle (`integrateur`).
- Avant d'essayer un site, regarder `JOURNAL.md` : s'il y est marqué bloqué, ne pas réessayer.
- Après un lot : `python3 -I scripts/fusion.py <lot>.json`, puis `node scripts/verifier_site.js`.
- Le raisonnement coûteux est réservé à la vérification des faits (`verificateur`) et à la rédaction.

## Format d'un lot brut

Liste JSON d'objets avec : `url`, `titre`, `type`, `epoque`, `datation`, `description`, `site_origine`, `institution`, `ville_pays`, `num_inventaire`, `expose`, `date_sortie`, `mode_sortie`, `acteurs`, `url_image`, `licence_image`, `fiabilite` (A à D), `biblio`, `note` (type de source et réserves).

## Commits

Messages en français. Avant de pousser : `git pull --rebase origin main` (plusieurs sessions écrivent dans le dépôt).

## Qui fait quoi (éviter le travail en double)

- **Session en ligne** : pages du site (`docs/*.html`), fusion des lots (`scripts/fusion.py`, `data/fiches.*`), documents de démarches.
- **Session sur l'ordinateur du porteur du projet** : tout ce qui demande la machine (OCR du JORT, lecture intégrale des catalogues d'archive.org, archivage Wayback, scripts locaux). Elle écrit dans `data/brut/`, `scripts/` et `JOURNAL.md` seulement.
- Toujours `git pull --rebase origin main` avant de modifier un fichier.
