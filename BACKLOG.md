# Backlog

État au 27 novembre 2026. Aucune donnée personnelle ici : les coordonnées nominatives et le suivi des envois sont dans `prive/` (non publié).

## Démarches auprès des institutions

Les lettres complètes et les procédures (délais, recours) sont dans `prive/courriers.md` (non publié).

- [ ] **British Museum, demande FOI** (Freedom of Information Act 2000). Liste des objets de provenance tunisienne, dossiers d'acquisition de l'inscription de Dougga (1852,0305.1-2), du Trésor de Carthage (legs Franks 1897) et du matériel Davis (1857-1860), correspondance sur les restitutions depuis 2000.
  - Envoi : formulaire https://www.britishmuseum.org/contact, objet « Freedom of Information request » (vérifier si https://www.britishmuseum.org/governance donne une adresse FOI dédiée), ou courrier à Great Russell Street, London WC1B 3DG. Option publique : WhatDoTheyKnow.
  - Délai : 20 jours ouvrés. Puis réexamen interne, puis plainte à l'ICO dans les 6 semaines.
- [ ] **Louvre, demande de documents administratifs** (CRPA, art. L.311-1 et s.). Registres d'inventaire, dossiers d'œuvre, procès-verbaux d'acquisition, correspondance avec le Service des antiquités de Tunisie, documents sur les stèles Pricot de Sainte-Marie et le Magenta, demandes de restitution depuis 2000.
  - Envoi : recommandé avec AR au Président-directeur, Musée du Louvre, 75058 Paris Cedex 01 ; copies à la Délégation aux archives du Louvre et à prada@culture.gouv.fr (transmission obligatoire, art. L.114-2).
  - Délai : 1 mois (silence = refus). Puis CADA dans les 2 mois (https://www.cada.fr/formulaire-de-saisine, cada@cada.fr), puis tribunal administratif.
- [ ] **Demandes de recherche aux services de documentation du Louvre** : DAGER-Documentation@louvre.fr (antiquités grecques, étrusques, romaines), DocumentationDAO@louvre.fr (antiquités orientales), DAI-Documentation@louvre.fr (arts de l'Islam).
- [ ] **British Museum, départements Middle East et Greece and Rome** : demande de recherche par le formulaire de contact.
- [ ] **Ministère de la Culture, mission provenance** : provenance@culture.gouv.fr, procédure de la loi de 2026 et pièces attendues.
- [ ] **Institut national du patrimoine, Tunis** : courrier postal (04 place du Château, 1008 Tunis), version arabe à préparer. Seul l'État tunisien peut demander une restitution.
- [ ] Pistes suivantes : BnF (stèles Pricot de Sainte-Marie), Archives diplomatiques de Nantes (fonds de la Résidence générale de Tunis), autres musées britanniques soumis au FOIA.
- [ ] Reporter chaque réponse reçue comme source dans les fiches concernées.

## Collecte

- [x] Sources secondaires pour les musées bloquants : 38 fiches fusionnées (TN-0187 à TN-0224), dont l'inscription de Dougga, le Trésor de Carthage et le Tarif de Marseille.
- [ ] Ajouter la stèle RMO CAa 6 (CIS I 440), relevée mais omise du lot.
- [ ] Compléter les fiches existantes : Trajan du RMO (H II BB 1, Arachne 1070089), Tibère du RMO (H II BB 6/7, H. 204 cm, Arachne 1070088), Sabine (fragments Ma 1756 bis, Arachne 1172063).
- [ ] Lire par script, sur une machine locale, les catalogues d'archive.org : Dalton 1901 n° 356-375 (Trésor de Carthage), Poulsen 1951 (Glyptothèque), Walters 1921.
- [ ] Retrouver les 4 autres statues d'Utique à Leyde.
- [x] Relevé Wayback du British Museum : abandonné. Le robots.txt actuel du British Museum interdit nommément les agents d'Anthropic (ClaudeBot, anthropic-ai, Claude-Web : `Disallow: /`, capture du 15 novembre 2026). Rien d'extrait n'est versé au dépôt.
- [ ] British Museum : passer par le relevé manuel (pages enregistrées par le porteur du projet) et par la demande FOI.
- [ ] Règles Wayback : copie utilisée seulement si le robots.txt archivé à la même date l'autorisait ; texte et métadonnées seulement, aucune image ; jamais le site actuel qui bloque ; Christie's et British Museum exclus (leur robots.txt actuel refuse explicitement les agents IA) ; vérifier le robots.txt actuel de tout autre site avant usage ; double référence (URL d'origine et capture datée).
- [ ] Relevé manuel : pages des sites bloquants (British Museum, Drouot, Millon) enregistrées à la main par le porteur du projet, puis dépouillées.
- [x] Dédoublonnage (`scripts/doublons.py`, 27/11/2026) : aucun doublon entre les 224 fiches ; les paires proches sont des stèles distinctes (numéros CIS différents).
- [ ] Séparer les fiches de lot (lot Venturini, reliefs de Florence) en fiches par objet.
- [ ] OCR du JORT 1940-1943 (textes visant les Juifs de Tunisie) : en cours. Édition arabe seulement (OCR tesseract `ara`), sommaires d'abord puis numéros concernés ; premiers résultats : statut des Juifs (JORT 1940, n° 145), mesures de 1941. Sortie : `data/brut/jort_1940_1943_juifs.csv`, chaque ligne à vérifier sur le scan.
- [ ] Louvre, Arts de l'Islam : la page de recherche de collections.louvre.fr affiche une vérification anti-robot (non contournée). Relevé possible seulement à partir de numéros d'ark connus.
- [ ] Wayback : relancer l'archivage des deux pages Commons des planches Davis (échec HTTP 520). Les pages archive.org ne s'archivent pas (HTTP 523), c'est normal.
- [ ] Marché de l'art : élargir l'échantillon (13 lots) ; sites bloqués non contournés : Gazette Drouot, drouot.com, Millon (Cloudflare), LiveAuctioneers (Incapsula) ; Christie's exclu ; recherche interdite par robots.txt chez Invaluable et Pierre Bergé.
- [ ] CIS I : retrouver en ligne le fascicule 1 des planches du tome II (Tab. I à XVIII) pour relier les 251 stèles du Louvre à l'image de leur planche ; Gallica refuse les requêtes automatiques.

- [x] Dougga, temple de Caelestis : une guide affirmait que les statues du temple sont au Louvre. Explication retenue avec le porteur du projet : l'inscription de fondation mentionne deux statues de culte en argent (Junon et Caelestis), très probablement fondues dès l'Antiquité ; aucune notice du Louvre lue ne cite le temple. Reste ouvert : présence éventuelle au Louvre d'autres sculptures de Dougga (question posée dans le courrier A au DAGER).

## Histoires

- [ ] Réécrire `docs/histoires.html` à partir de `data/brut/histoires_dossiers.md` en séparant faits établis, points discutés et hypothèses.
- [x] Corriger `data/brut/acteurs_sorties.md` (fait) : le fouilleur des années 1860 est Muhammad Khaznadar (1840-1929), fils de Mustapha, et non Mohammed Khaznadar (1810-1889).
- [ ] Ajouter éventuellement l'histoire de Nathan Davis (1856-1859).
- [ ] Sources non lues (blocages non contournés) : HAL, OpenEdition (dont M. Bacha), Heidelberg, Persée (Berger, Lancel), Moumni en texte intégral.

## Site

- [x] Activer le formulaire de contribution sans compte (porteur du projet) : clé GitHub restreinte, compte Cloudflare, Worker et Turnstile, puis `docs/config.js`. Procédure : `outils/formulaire/LISEZMOI.md`. Activé le 28 novembre 2026 (relais formulaire-inventaire.inventaire-patrimoine.workers.dev). Le jeton GitHub expire vers fin novembre 2027 : en recréer un et remplacer le secret GITHUB_TOKEN du Worker.

- [ ] Appliquer le design choisi (proposé : accueil A, carte B en dessous, style C pour les fiches et la frise).
- [x] Carte des objets (`docs/carte.html`, maquette B) : lieux d'origine en Tunisie et villes des musées. Coordonnées dans `data/lieux.json`, produites par `scripts/lieux.py` (Pleiades, Natural Earth).
- [ ] Carte : sourcer les coordonnées de Leyde, Massa Lombarda, Cambridge (Massachusetts), Chantilly, Princeton et Laon (absentes de Natural Earth 1:10m ; Wikidata et Wikipédia inaccessibles depuis la session en ligne), et de Sabra al-Mansuriya (absente de Pleiades). Ajouter la source dans `scripts/lieux.py`, pas de coordonnée de mémoire.
- [ ] Carte : ajouter « Carte » au menu de toutes les pages (penser aux remplacements de `scripts/accueil_ar.py`, `scripts/contribuer_ar.py` et `scripts/histoires.py`) et une version arabe.
- [ ] Champ « qui a fait sortir l'objet, à quel titre ».
- [ ] Export Wikidata.
- [x] Licence : CC BY 4.0 pour les données et les textes (`LICENCE-DONNEES.md`), MIT pour le code (`LICENSE`). Reste à la mentionner dans le pied de page du site.

- [x] Relevé du JORT 1940-1943 (édition arabe) : 16 textes visant les Juifs dans `data/brut/jort_1940_1943_juifs.csv` (note : `jort_1940_1943_juifs_LISEZMOI.md`).
- [ ] ~~Vérification et compléments du relevé JORT~~ : hors périmètre. Le projet porte sur le patrimoine national, pas sur les biens des particuliers (décision du 27/11/2026). Le relevé reste en contexte.
- [ ] Patrimoine juif tunisien : recenser les objets d'art et de culte (synagogues de Tunis, Djerba, Sousse ; manuscrits, textiles, orfèvrerie) conservés à l'étranger que la Tunisie pourrait revendiquer, avec leur mode de sortie. Dépouiller musée d'Israël, mahJ, Jewish Museum (New York et Londres), Yad Ben-Zvi.
- [x] Histoire « Vichy en Tunisie » publiée (dossier vérifié : `data/brut/histoire_vichy_tunisie.md`) ; reste à relire le visa d'Estéva sur les scans.
- [ ] ~~Histoire « Vichy en Tunisie »~~ : les lois antijuives prises par décrets beylicaux sous l'administration française (1940-1942), rôle de la Résidence générale, attitude de Moncef Bey (établi ou légende), pertes d'objets du patrimoine juif. Dossier en cours : `data/brut/histoire_vichy_tunisie.md`. Distinguer les mesures françaises des amendes et de l'or imposés par l'occupant allemand (1942-1943).
