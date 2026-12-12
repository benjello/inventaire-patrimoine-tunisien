# Méthode de collecte

État au 27 novembre 2026. Ce document décrit comment les fiches de l'inventaire ont été réunies, vérifiées et classées, et ce qui reste à faire. Il est mis à jour à chaque lot.

## 1. Principe

Chaque fiche décrit un objet sorti de Tunisie et conservé aujourd'hui hors du pays. Toute information de la fiche provient d'une source citée, en priorité la notice officielle de l'institution qui conserve l'objet. Rien n'est complété de mémoire : un champ que la source ne renseigne pas reste vide.

La collecte a été conduite avec l'aide d'un assistant d'intelligence artificielle (Claude, d'Anthropic), sous la direction du porteur du projet. L'assistant cherche les notices, les lit et en extrait les champs ; les classements de valeur patrimoniale sont des propositions à faire valider par des spécialistes.

## 2. Sources consultées

| Source | Usage | Accès |
| --- | --- | --- |
| Catalogue en ligne du musée du Louvre (collections.louvre.fr) | Notices détaillées : lieu de découverte, mode et date d'acquisition, détenteurs précédents, bibliographie, image | Lecture de chaque notice |
| H. Le Meaux (dir.), *Les stèles puniques de Carthage au musée du Louvre*, Louvre éditions, 2024 (édition en ligne) | Liste complète des 1 383 stèles : n° de catalogue, n° d'inventaire, n° du Corpus des inscriptions sémitiques (CIS), mission d'origine ; histoire de la collection | Table du catalogue en ligne |
| Catalogue en ligne du British Museum (britishmuseum.org/collection) | Notices : findspot, acquisition, fouilleur, bibliographie | 4 notices lues ; le site bloque ensuite les lectures automatisées |
| Presse tunisienne et internationale, rapports parlementaires, publications académiques | Contexte, restitutions récentes, acteurs, cadre juridique | Lecture des articles cités |

## 3. Étapes

1. **Repérage.** Recherche web limitée au domaine de chaque musée, avec des noms de sites tunisiens (Carthage, Utique, Hadrumète/Sousse, Dougga, El Djem/Thysdrus, Bulla Regia, Kairouan, Tunis), de fouilleurs (Pricot de Sainte-Marie, Delattre, Hérisson, Davis, Reade, Daux, Marchant) et de types d'objets (stèle, mosaïque, statue, inscription).
2. **Lecture des notices.** Chaque notice repérée est ouverte et lue en entier. Les champs sont relevés tels que la notice les donne (citations courtes en langue originale pour la provenance).
3. **Tri.** Les objets dont l'origine tunisienne n'est pas indiquée par la notice sont écartés (lors du lot 3, 5 notices sur 19 concernaient l'Iran, la Turquie ou le Proche-Orient et ont été retirées). Une origine marquée « ? » par le musée est conservée avec le niveau de preuve B ou C.
4. **Normalisation.** Les champs sont reportés dans la grille commune (29 champs) : identification, origine, localisation actuelle, sortie de Tunisie, valeur, image, sources, suivi. Le mode et la période de sortie suivent deux listes fermées (ci-dessous).
5. **Classement.** Chaque fiche reçoit une valeur patrimoniale (majeure, importante, courante) et un niveau de preuve (A à D), définis ci-dessous.
6. **Archivage.** Chaque notice citée est enregistrée sur la Wayback Machine d'Internet Archive (web.archive.org), pour qu'elle reste consultable si le musée modifie ou retire sa page. Une copie locale des pages est conservée hors du dépôt public.
7. **Publication.** Les fiches sont fusionnées dans `data/fiches.csv` et `data/fiches.json`, qui alimentent le site.

### Mode et période de sortie

Le mode et la période de sortie prennent chacun une valeur d'une liste fermée, pour que les fiches se comparent et se filtrent. Le texte de la source est gardé à côté, en détail. Une valeur n'est donnée que si la source la justifie : une hypothèse (« probable », « peut-être », « à confirmer ») laisse le mode inconnu, et le détail la conserve. Quand la source décrit une chaîne (trouvé, puis vendu, puis légué), le mode retenu est le premier maillon documenté.

| Mode de sortie | Signification |
| --- | --- |
| Fouille ou découverte | Objet trouvé lors de fouilles ou d'une découverte, puis emporté par le fouilleur ou pour son institution |
| Partage de fouille | Part des trouvailles attribuée officiellement à l'institution étrangère |
| Enlèvement | Prélèvement sur un monument en place |
| Présent diplomatique | Don du souverain ou du gouvernement tunisien à un État ou à un souverain étranger |
| Acquisition en mission | Acquisition faite au cours d'une mission scientifique, sans autre précision (terme du Louvre) |
| Achat | Achat par le musée ou par un intermédiaire nommé |
| Don | Don au musée ou à un intermédiaire nommé |
| Legs | Legs au musée |
| Transfert | Déplacement vers une autre institution ou un autre territoire, sans vente ni don documentés |
| Ancien fonds | Présent dans les collections sans date ni mode d'entrée, ainsi qualifié par le musée |
| Inconnu | La source ne dit rien, ou seulement une hypothèse |

La période se lit sur la date de sortie quand la source la donne (fouille, partage, enlèvement, présent diplomatique, vente à Tunis). Le plus souvent, la source ne donne que la date d'entrée dans une collection hors de Tunisie : l'objet est alors sorti au plus tard à cette date. Une entrée en 1885 ne prouve donc pas une sortie sous le Protectorat : elle est classée « Avant 1956 (sans précision) », et le site précise « au plus tard ». Une entrée après 1956 ne situe pas la sortie : la période reste inconnue.

| Période de sortie | Signification |
| --- | --- |
| Antiquité | Sorti de Tunisie dans l'Antiquité |
| Avant 1881 | Sorti avant le traité du Bardo |
| Protectorat | Sorti entre 1881 et 1956 |
| Avant 1956 (sans précision) | Sorti au plus tard pendant le Protectorat, sans qu'on sache si c'est avant ou après 1881 |
| Après 1956 | Sorti après l'indépendance |
| Inconnue | Aucune date ne permet de situer la sortie |

## 4. Niveau de preuve

| Niveau | Signification |
| --- | --- |
| A | Origine tunisienne et mode de sortie attestés par la notice du musée ou une archive |
| B | Origine attestée ; mode de sortie déduit d'un ouvrage ou d'un rapport de fouille, ou lieu marqué « ? » par le musée |
| C | Origine probable, à confirmer |
| D | Signalement non vérifié (presse, forum) |

## 5. Valeur patrimoniale

Classement provisoire en trois niveaux, à partir des seuls éléments des notices :

- **Majeure** : pièce monumentale, rare ou de référence (statue en pied, grand pavement, sarcophage sculpté, inscription historique datée), ou fragment d'un ensemble coupé entre la Tunisie et l'étranger.
- **Importante** : pièce inscrite et publiée (CIL, CIS), exposée, ou prêtée à des expositions.
- **Courante** : objet de série (lampe, amphore, figurine fragmentaire), intéressant comme témoin d'un ensemble.

La valeur monétaire n'est indiquée que si une vente réelle ou une estimation publiée existe ; aucune n'a encore été relevée.

## 6. Images

Les images appartiennent aux musées et à leurs photographes (la plupart sous « droits réservés »). Le site les affiche directement depuis le site du musée, avec leur crédit, sans en conserver de copie publique. Le fichier robots.txt du Louvre interdit aux agents d'intelligence artificielle de télécharger ses images : l'assistant ne les télécharge donc pas.

## 7. Limites connues

- **Couverture partielle.** 48 fiches détaillées et 1 383 stèles listées, essentiellement au Louvre. Les autres musées français (base POP), européens et américains restent à dépouiller.
- **British Museum.** Après 4 notices, le site renvoie une vérification anti-robot. Elle n'a pas été contournée ; les notices restantes doivent être relevées manuellement.
- **Stèles de Carthage.** La liste des 1 383 stèles reprend la table du catalogue du Louvre ; les fiches détaillées n'existent que pour un échantillon.
- **Chiffres divergents.** Les sources ne s'accordent pas toujours (par exemple 1 383 stèles dans le catalogue de 2024, 1 420 dans un article du Louvre de 2023) ; la source retenue est indiquée.
- **Vocabulaire.** « Partage après fouilles », « don » ou « achat » décrivent la manière dont l'objet est entré au musée, pas sa légalité au regard du droit tunisien de l'époque. Cette question relève d'une analyse séparée.

## 8. Pour reproduire ou corriger

Chaque fiche contient l'URL de la notice source (`url_fiche`). Toute personne peut vérifier un champ en ouvrant cette notice, ou sa copie sur la Wayback Machine. Les corrections sont bienvenues : signaler l'identifiant de la fiche (TN-xxxx), le champ et la source.
