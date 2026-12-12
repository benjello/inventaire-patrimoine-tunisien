# Inventaire des biens culturels tunisiens dispersés à l'étranger

Recensement, objet par objet, des biens culturels et archéologiques sortis de Tunisie (avant 1881, sous le Protectorat, pendant l'occupation de 1942-1943 et après l'indépendance), avec leur localisation actuelle, la date et le mode de sortie, les acteurs, la valeur patrimoniale et toutes les sources.

Site : publié depuis le dossier `docs/` (GitHub Pages).

## Contenu

| Chemin | Contenu |
| --- | --- |
| `data/fiches.csv`, `data/fiches.json` | Fiches détaillées, une par objet (grille de 29 champs) |
| `data/louvre_steles_carthage.csv` | Les 1 383 stèles puniques de Carthage du Louvre : n° du catalogue Le Meaux 2024, n° CIS, n° d'inventaire, mission d'origine |
| `data/modele_fiches.csv`, `data/modele_sources.csv` | Modèles vides de la grille et de la feuille des sources |
| `data/brut/` | Relevés bruts par lot, avant fusion |
| `docs/` | Site public (catalogue filtrable, classé par valeur patrimoniale) |

## Méthode

- **Une fiche par objet**, chaque information rattachée à sa source (notice du musée, ouvrage, archive).
- **Niveau de preuve** : A (origine et sortie attestées par la notice du musée ou une archive), B (origine attestée, sortie déduite), C (origine probable), D (signalement non vérifié).
- **Valeur patrimoniale** : majeure, importante, courante. Évaluation provisoire (rareté, monumentalité, inscriptions, publications, expositions, ensemble dispersé), à revoir avec des spécialistes.
- **Vocabulaire neutre** : la fiche décrit le mode de sortie (fouille, partage de fouille, achat, don…) ; la qualification de « spoliation » est une analyse séparée et argumentée.

## Sources principales

- Catalogue en ligne du musée du Louvre : https://collections.louvre.fr
- H. Le Meaux (dir.), *Les stèles puniques de Carthage au musée du Louvre*, Louvre éditions, 2024 : https://livres.louvre.fr/steles-puniques-carthage/
- Catalogue en ligne du British Museum : https://www.britishmuseum.org/collection

## Images et droits

Les images restent la propriété des musées et de leurs photographes ; le dépôt n'en contient pas de copie publique. Les copies d'archivage sont conservées hors du dépôt public, et les notices sont archivées sur la Wayback Machine (web.archive.org).

## Licence

- Données et textes : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr), voir `LICENCE-DONNEES.md` (les images des musées et les extraits cités n'en font pas partie).
- Code : licence MIT, voir `LICENSE`.
- Polices du site : SIL Open Font License 1.1, voir `docs/polices/OFL.txt`.
