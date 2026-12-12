# Journal des tentatives de collecte

Une ligne par tentative : ce qui a été essayé, le résultat et la décision. Les scripts de `scripts/` ajoutent leurs propres lignes à la fin (`verifier_acces.py`). Aucune donnée personnelle.

## 27 novembre 2026

| Date | Cible | Méthode | Résultat | Décision |
|---|---|---|---|---|
| 2026-11-27 | collections.louvre.fr (notices) | Téléchargement des pages HTML des 44 notices, 1 requête / 2 s | Accessible ; 44 pages enregistrées en local (non publiées) | Fait |
| 2026-11-27 | collections.louvre.fr (images) | Lecture de robots.txt | robots.txt interdit les images (.jpg, .png…) à ClaudeBot, anthropic-ai, GPTBot, ChatGPT-User | Images non téléchargées ; le site les affiche depuis le Louvre |
| 2026-11-27 | collections.louvre.fr/recherche | Recherche « Kairouan » | HTTP 429, puis vérification anti-robot (« WADP - I am not a robot ») | Abandonné, non contourné |
| 2026-11-27 | collections.louvre.fr (*.json) | Lecture de notices par ark (`scripts/louvre_notice.py`) | Accessible (TN-0044, TN-0045 : images trouvées, droits réservés) | Utilisable pour des arks connus |
| 2026-11-27 | web.archive.org/save | Archivage des 44 notices du Louvre (1 demande / 10 s) | 44 captures réussies | Fait (`data/archives.csv`) |
| 2026-11-27 | britishmuseum.org | Notices BM | HTTP 403, Cloudflare (« Just a moment… ») | Arrêté, non contourné |
| 2026-11-27 | britishmuseum.org via Wayback | Captures anciennes (CDX), contrôle du robots.txt d'époque | Captures 2021-2026 pour 8 notices sur 15 ; robots.txt de novembre 2026 interdit ClaudeBot, anthropic-ai, Claude-Web | Abandonné ; rien versé au dépôt |
| 2026-11-27 | christies.com | Recherche web limitée au domaine | Domaine refusé aux agents d'Anthropic | Exclu, y compris par copies archivées |
| 2026-11-27 | gazette-drouot.com, drouot.com | Accueil et robots.txt | Cloudflare | Arrêté |
| 2026-11-27 | millon.com | Accueil | Vérification anti-robot ; recherche interdite par robots.txt | Arrêté |
| 2026-11-27 | liveauctioneers.com | robots.txt | Protection Incapsula | Arrêté |
| 2026-11-27 | invaluable.com, pba-auctions.com | robots.txt | Pages de recherche interdites | Lots trouvés par moteur de recherche, pages de lots lues |
| 2026-11-27 | sothebys.com, bonhams.com, coutaubegarie.com | Pages de lots trouvées par moteur de recherche | Accessibles ; résultats Sotheby's réservés aux comptes | 13 lignes dans `data/marche_art.csv`, 12 captures Wayback |
| 2026-11-27 | artcurial.com | Recherche web | Pas d'antique tunisien trouvé | — |
| 2026-11-27 | commons.wikimedia.org | API (recherche, imageinfo) | Accessible ; planches Davis 1863 (domaine public) ; 1 limite de débit (429) | TN-0012, TN-0013 illustrées |
| 2026-11-27 | archive.org | Métadonnées, OCR de Davis 1863 et du CIS I | Accessible | 251 stèles du Louvre reliées à une planche (probable) |
| 2026-11-27 | gallica.bnf.fr | API SRU (recherche CIS) | HTTP 403 | Arrêté |
| 2026-11-27 | query.wikidata.org | SPARQL (numéros BM) | Accessible ; 1 seul objet trouvé | Peu utile |
| 2026-11-27 | artsandculture.google.com | Page d'un objet BM (TN-0002) | Accessible ; photo © Trustees of the British Museum | Lien seulement |
| 2026-11-27 | web.archive.org/save | Pages Commons des planches Davis | HTTP 520 | À relancer |
| 2026-11-27 | web.archive.org/save | Pages archive.org | HTTP 523 (pages d'Internet Archive non archivables) | Normal, abandonné |
| 2026-11-27 | JORT local (PDFs-legislation-tunisie) | Recherche des textes patrimoniaux et des ratifications | Textes trouvés (loi 94-35, décret-loi 2011-43, ratifications) ; adhésion à UNIDROIT 1995 non trouvée | Page « Textes juridiques » |
| 2026-11-27 | JORT 1940-1943 (édition arabe) | OCR tesseract ara+fra des sommaires (`scripts/ocr_jort.sh`) | En cours ; premiers textes visant les Juifs repérés | Suite dans `data/brut/jort_1940_1943_juifs.csv` |
| 2026-11-27 | gh repo create | Création du dépôt public | Refusée deux fois par les permissions, puis créée sur demande explicite | Fait |

### Tentatives depuis l'environnement en ligne (lecture de pages par agent, recherche web)

| Date | Cible | Méthode | Résultat | Décision |
|---|---|---|---|---|
| 2026-11-27 | collections.louvre.fr (recherche) | Recherche par mots-clés | HTTP 429 puis vérification anti-robot | Arrêté, non contourné ; notices lues une à une |
| 2026-11-27 | britishmuseum.org (notices, page Gouvernance) | Lecture de page | Erreur client (Cloudflare) ; 4 notices lues au début, puis blocage | Arrêté ; demande FOI préparée |
| 2026-11-27 | web.archive.org (robots.txt du BM, 2025) | Lecture de la capture | « SITE_BLOCKED » | Arrêté |
| 2026-11-27 | gallica.bnf.fr | Lecture de page | HTTP 403 | Arrêté |
| 2026-11-27 | rmo.nl (Leyde) | Lecture des notices | Erreurs | Sources secondaires (Europeana, publications) |
| 2026-11-27 | catalogo.beniculturali.it, catalogue du Vatican | Lecture des notices | Erreurs | Sources secondaires |
| 2026-11-27 | KHM objektdb, Smithsonian (recherche), MFA Boston (recherche) | robots.txt | Chemins interdits | Notices individuelles seulement, quand autorisées (khm.at/kunstwerke) |
| 2026-11-27 | Persée, HAL, OpenEdition, Heidelberg | Lecture d'articles | Anti-robot (Anubis) ou robots.txt | Non lus ; listés comme pistes dans `data/brut/histoires_dossiers.md` |
| 2026-11-27 | Gazette Drouot, Millon, LiveAuctioneers | Lecture de page | Anti-robot | Arrêté |
| 2026-11-27 | christies.com | Lecture de page | Refus des agents d'IA | Exclu, y compris les copies archivées |
| 2026-11-27 | Moumni (*Muqarnas* 2020-2021) | Texte intégral | Payant | Résumés seulement |
| 2026-11-27 | Le Meaux 2024 (PDF intégral) | Téléchargement | Erreur | Édition en ligne chapitre par chapitre, accessible |
| 2026-11-27 | ico.org.uk, legislation.gov.uk, service-public.gouv.fr, culture.gouv.fr, louvre.fr (contacts, archives) | Lecture de page | Accessibles | Procédures FOI et CRPA documentées ; adresses relevées |
| 2026-11-27 | Hespéris-Tamuda, BMCR, RMG, National Archives (catalogue), KHM (notices), MAK, Met, Getty, IFAO, MAVCOR | Lecture de page | Accessibles | Sources des histoires (`docs/histoires.html`) |
| 2026-11-27 | Lot `secondaires_lot1` (Arachne via Europeana, Google Arts & Culture, POP/Joconde, khm.at, Fitzwilliam, Wikipedia, DEAPS) | Sources secondaires pour les musées bloquants, sans Wayback | 39 fiches relevées, 38 fusionnées (TN-0187 à TN-0224), 1 URL déjà présente | Fait. Google Arts & Culture gardé : données publiées par le British Museum sur un site tiers qui l'autorise, pas une copie de britishmuseum.org |
| 2026-11-27 | archive.org (Dalton 1901, Poulsen 1951, Walters 1921) | Lecture du texte OCR | Outil limité à environ 85 000 caractères : notices sur Carthage non atteintes | À relire par script sur une machine locale |
| 2026-11-27 | archive.org catalogueofearly00brit (Dalton 1901) | Texte OCR, `scripts/archive_texte.py` | Accessible ; Trésor de Carthage n° 242-248 et 356-375 ; 46 lampes et 5 épitaphes « From Carthage » | Lot `catalogues_anciens_lot1.json`, compléments TN-0192/0193 |
| 2026-11-27 | archive.org catalogueofsilve00brit (Walters 1921) | Texte OCR | Accessible ; Carthage seulement en introduction | Rien à ajouter |
| 2026-11-27 | archive.org GlyptothequeNyCarlsberg5 (Poulsen 1951) | Texte OCR | Accessible ; Br. 17 (I.N. 2796) acheté en 1930 à un capitaine de navire, à Carthage ; autres mentions = comparaisons | Complément TN-0161 |
| 2026-11-27 | Lot `catalogues_anciens_lot1` (Dalton 1901) | Fusion | 6 fiches (TN-0225 à TN-0230) ; `fusion.py` dédoublonne désormais sur URL et titre, car une page de catalogue décrit plusieurs objets | Fait ; OCR à vérifier sur les scans |
| 2026-11-27 | JORT 1940-1943, édition arabe (base locale) | OCR des sommaires (470 numéros), puis OCR complet de 22 numéros | 16 textes relevés (statuts de 1940 et 1942, quotas médecins et avocats, propriété, fonds de commerce, assurances, créances) ; OCR bruité | `data/brut/jort_1940_1943_juifs.csv`, à vérifier sur les scans |
| 2026-11-27 | collections.louvre.fr (*.json, 9 arks trouvés par recherche web) | `scripts/louvre_notice.py` (provenance ajoutée au script) | Aucune statue de Dougga ni du temple de Caelestis parmi ces notices ; 3 objets de provenance Dougga : AFI 1685 a et b (éléments de coupole), AO 4611 (moulage d'inscription bilingue) ; MNC 2148 = stèle d'Aïn Amara à iconographie de Caelestis | Lot `dougga_louvre_lot1.json` ; recherche des statues à poursuivre par publication |
| 2026-11-27 | Recherche web + collections.louvre.fr (*.json) | Statues du temple de Caelestis (Dougga) | Les statues de culte du temple étaient en argent (inscription de fondation) ; aucune source ne signale de statue du temple au Louvre ; notice MND 1590 / Ma 3697 (dédicace de Thugga à Hadrien) ajoutée au lot | Publication de référence à lire : Topographie religieuse de Thugga (Ausonius, OpenEdition) |
| 2026-11-27 | fr.wikipedia.org, en.wikipedia.org | Vérification des 39 titres candidats (`scripts/wikipedia_verifier.py`), lecture des pages /wiki/ (l'API /w/ et /api/ est interdite aux robots par robots.txt) | 38 liens retenus (6 en anglais faute de page française ou pour lever une homonymie), 1 écarté (Maurice d'Hérisson : aucune page) | `data/brut/wikipedia_verifie.json` |
| 2026-11-27 | query.wikidata.org | Rectification : une requête SPARQL faite plus tôt dans la journée (numéros BM) passait par /sparql, interdit par robots.txt | Non réutilisée | `scripts/commun.py` vérifie désormais robots.txt pour tous les scripts |
| 2026-11-27 | commons.wikimedia.org | Images libres des objets de grande valeur : catégories et pages de fichiers (`scripts/commons_pages.py`) | 11 images retenues (5 stèles de Leyde, Maximien et Tibère d'Utique, coupe du Trésor de Carthage, tarifs de Marseille et de Carthage, tête de Vespasien) ; limite de débit (429) sur les vignettes en fin de contrôle | `data/brut/images_valeur_lot1.json` |
| 2026-11-27 | commons.wikimedia.org/w/api.php | Rectification : l'API de Commons a été utilisée plus tôt dans la journée (planches Davis) alors que robots.txt l'interdit aux robots | Résultats conservés (fichiers du domaine public, vérifiables), méthode abandonnée | `scripts/commons.py` désactivé, remplacé par `commons_pages.py` |
| 2026-11-27 | commons.wikimedia.org (recherche par moteur) | Lot 2 d'images, valeur 2 : Turin (stèles puniques), Avignon, Nationalmuseet (mosaïque Falbe), Lille (miroir du Kef), Offices (reliefs), portrait de Muhammad al-Sadiq Bey | Aucune image identifiant ces objets sans ambiguïté (une stèle de Turin MAntTorino 5055 ne correspond pas à TN-0223, n° 50782 ; le portrait de 1862 par Höckert n'est pas celui du Département d'État) | Rien versé ; passer par les musées (relevé manuel, demandes) |
| 2026-11-27 | artsandculture.google.com (pages d'objets du British Museum) | Lecture de l'image d'aperçu (og:image) de 5 pages déjà citées dans les fiches | Images trouvées pour TN-0192 à TN-0196, crédit « Photo: © Trustees of the British Museum » | `data/brut/images_gac.json` |
| 2026-11-27 | media.britishmuseum.org | Adresse d'image relevée à la main par le porteur du projet (TN-0001) | Enregistrée sans téléchargement | `data/brut/images_bm_manuel.json` |
| 2026-11-27 | archive.org catalogueofsculp03brit (Smith 1904, vol. III) | Texte OCR, `scripts/archive_texte.py` | Provenance et mode d'entrée de 12 sculptures de Carthage (Reade 1835-36, Davis 1857-59) ; 39 mentions de Carthage | `data/brut/complements_smith_1904.md` |
| 2026-11-27 | archive.org catalogueofsculp03brit (Smith 1904, vol. III) | Relevé des autres sculptures « Carthage » | 27 objets non encore recensés (sculptures, reliefs, éléments d'architecture), surtout des fouilles Davis 1857-1859 | Lot `data/brut/smith_carthage_lot1.json` |
| 2026-11-27 | bonhams.com, sothebys.com (lots trouvés par moteur de recherche) | Élargissement du marché de l'art | 3 lots : boîte en or du bey Muhammad III as-Sadiq (Bonhams 2019), panneau de carreaux de Tunis (Sotheby's 2017), épi de faîtage fatimide « North Africa » (Sotheby's 2024) ; Gorny & Mosch, Lempertz, Hermann Historica : rien de tunisien trouvé | `data/brut/marche_art_lot2.csv` |
| 2026-11-28 | Formulaire sans compte (Cloudflare Worker) | Configuration par le porteur du projet ; tests OPTIONS et POST sans jeton depuis cette machine, puis envoi réel depuis le site | Relais actif (origine reconnue, anti-robot appliqué) ; première issue créée (#1, étiquette via-formulaire) | Formulaire en service |

## 12 décembre 2026 (carte des objets)

| Date | Cible | Méthode | Résultat | Décision |
|---|---|---|---|---|
| 2026-12-12 | www.wikidata.org, fr.wikipedia.org, download.geonames.org | Coordonnées des lieux (session en ligne) | Hôtes refusés par le réseau de la session (403 du proxy), pas par les sites | Non réessayé ; sources de repli ci-dessous |
| 2026-12-12 | Pleiades (dépôt GitHub isawnyu/pleiades.datasets, data/gis/places.csv) | Lecture du jeu de données publié (CC BY 3.0) | Coordonnées de 11 lieux antiques de Tunisie ; Kairouan et Sabra al-Mansuriya absentes | `scripts/lieux.py` |
| 2026-12-12 | Natural Earth (dépôt GitHub nvkelso/natural-earth-vector, geojson/) | Populated places 1:10m, terres 1:110m, pays 1:50m (domaine public) | 29 villes de musées sur 35 ; Leyde, Massa Lombarda, Cambridge (MA), Chantilly, Princeton, Laon absentes | Villes absentes laissées sans coordonnées (BACKLOG) |
