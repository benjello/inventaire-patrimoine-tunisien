# Inventaire du patrimoine tunisien conservé à l'étranger

Mémoire du projet, commune à tous les assistants (Claude Code, opencode, Codex, pi, etc.). À lire avant toute session de travail. `CLAUDE.md` ne fait qu'importer ce fichier : c'est ici qu'on le modifie.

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
- **Site public propre :** aucun chemin de fichier du dépôt (`data/brut/…`, `scripts/…`, `.md`), aucun jargon de travail (lot, tableur du projet, agents) dans les pages de `docs/`. On cite la source réelle, ou on renvoie à la page Contribuer. `node scripts/verifier_site.js` le contrôle. Les maquettes sont dans `maquettes/`, hors du site.
- **Restitution :** seul l'État tunisien peut la demander ; le projet prépare les dossiers.

## Structure

- `data/fiches.json`, `data/fiches.csv`, `docs/fiches.json` : les fiches (identifiants `TN-xxxx`, jamais renumérotés).
- `data/brut/` : lots bruts avant fusion, dossiers de recherche (`histoires_dossiers.md`, `acteurs_biographies.md`, `spoliations_juifs_tunisie.md`).
- `docs/` : le site (`index.html` accueil, `inventaire.html`, `histoires.html` généré par `scripts/histoires.py`, `presse.html`, `textes.html`, `methode.html`, `contribuer.html`, charte commune `site.css`).
- `docs/carte.html` : carte des lieux d'origine et des villes des musées. Coordonnées sourcées dans `data/lieux.json` (Pleiades, Natural Earth), produites par `python3 -I scripts/lieux.py`, à relancer quand une fiche a un nouveau lieu d'origine ou une nouvelle ville.
- `docs/ar/` et `docs/en/` : versions arabe (de droite à gauche) et anglaise de toutes les pages. Générées, ne pas les modifier à la main : `python3 -I scripts/traduire.py` à partir des chaînes de `traduction/chaines/<page>.<ar|en>.json` (paires « passage français exact → traduction ») et de `traduction/interface.json` (nom du site, menu, sélecteur de langue, commun aux trois langues via `scripts/entete.py`). Les récits : `scripts/histoires.py`, texte dans `data/histoires_ar.json` et `data/histoires_en.json`. **Après toute modification d'une page française, relancer `scripts/traduire.py`** : s'il signale un passage introuvable, mettre à jour la paire correspondante (traduire le nouveau texte) ; `--souple` publie quand même avec ce passage resté en français. Termes arabes à relire : source unique `traduction/termes.json`, publiée par `python3 -I scripts/termes.py` (écrit `docs/termes.json`, lu par la page Participer, et `traduction/relecture_ar.md`) ; lancé automatiquement par `traduire.py`.
- En-tête des pages (`<head>` : description, aperçu de partage, icône, polices) : écrit par `python3 -I scripts/entetes.py`, lancé par `traduire.py` et `histoires.py`, à relancer après toute nouvelle page ; ne pas modifier à la main le bloc `<!-- entete -->`. Polices servies depuis `docs/polices/`, pas depuis Google.
- Licences : données et textes sous CC BY 4.0 (`LICENCE-DONNEES.md`), code sous MIT (`LICENSE`).
- `maquettes/` : maquettes de travail, non publiées.
- `outils/formulaire/` : relais du formulaire de contribution sans compte (Cloudflare Worker).
- `scripts/` : outils réutilisables (voir `scripts/README.md`).
- `.claude/agents/` : agents spécialisés, source unique. `.opencode/agent/` en est une copie générée par `python3 -I scripts/sync_agents.py` (à relancer après toute modification d'un agent).
- `BACKLOG.md` : ce qui reste à faire. `JOURNAL.md` : toutes les tentatives, réussies ou non. `METHODE.md` : méthode publiée.

## Économiser les tokens

- Le répétitif passe par les scripts et les agents légers : relevé de notices (`collecteur`), archivage (`archiviste`), fusion et contrôle (`integrateur`).
- Avant d'essayer un site, regarder `JOURNAL.md` : s'il y est marqué bloqué, ne pas réessayer.
- Après un lot : `python3 -I scripts/fusion.py <lot>.json`, puis `node scripts/verifier_site.js`.
- Mode et période de sortie : listes fermées définies dans `scripts/harmoniser.py` et décrites dans `METHODE.md`. Dans un lot brut, `mode_sortie` reste le texte de la source ; la fusion le classe et le garde en `mode_sortie_detail`. Après une correction à la main : `python3 -I scripts/harmoniser.py`.
- Le raisonnement coûteux est réservé à la vérification des faits (`verificateur`) et à la rédaction.

## Format d'un lot brut

Liste JSON d'objets avec : `url`, `titre`, `type`, `epoque`, `datation`, `description`, `site_origine`, `institution`, `ville_pays`, `num_inventaire`, `expose`, `date_sortie`, `mode_sortie`, `acteurs`, `url_image`, `licence_image`, `fiabilite` (A à D), `biblio`, `note` (type de source et réserves).

## Commits

Messages en français. Avant de pousser : `git pull --rebase origin main` (plusieurs sessions écrivent dans le dépôt).

## Qui fait quoi (éviter le travail en double)

- **Session en ligne** : pages du site (`docs/*.html`), fusion des lots (`scripts/fusion.py`, `data/fiches.*`), documents de démarches.
- **Session sur l'ordinateur du porteur du projet** : tout ce qui demande la machine (OCR du JORT, lecture intégrale des catalogues d'archive.org, archivage Wayback, scripts locaux). Elle écrit dans `data/brut/`, `scripts/` et `JOURNAL.md` seulement.
- Toujours `git pull --rebase origin main` avant de modifier un fichier.

## Agents

Un outil qui a des sous-agents (Claude Code, opencode) les appelle par leur nom. Un outil qui n'en a pas (pi, Codex) lit la procédure du fichier indiqué et l'applique lui-même, de préférence avec un modèle léger pour la collecte et l'intégration.

<!-- agents:debut -->
- **archiviste** (haiku sous Claude Code) : Archive des URL sur la Wayback Machine et met à jour les colonnes d'archive des fichiers de données. À utiliser pour toute demande d'archivage en lot. Procédure : `.claude/agents/archiviste.md`.
- **collecteur** (haiku sous Claude Code) : Relève des notices de musées ou des fichiers libres (Louvre par ark, Wikimedia Commons) au format des fiches de l'inventaire, avec les scripts du projet. À utiliser pour la collecte répétitive. Procédure : `.claude/agents/collecteur.md`.
- **integrateur** (haiku sous Claude Code) : Intègre un lot brut déjà relevé dans l'inventaire (dédoublonnage, fusion, contrôle du site, commit). À utiliser après chaque lot de collecte, pour éviter de refaire ces étapes à la main. Procédure : `.claude/agents/integrateur.md`.
- **verificateur** (sonnet sous Claude Code) : Vérifie une affirmation historique ou juridique de l'inventaire contre des sources, et classe le résultat en établi, discuté ou non établi. À utiliser avant de publier une histoire ou un résumé juridique. Procédure : `.claude/agents/verificateur.md`.
<!-- agents:fin -->
