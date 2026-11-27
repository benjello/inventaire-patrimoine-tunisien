# Textes du JORT de 1940 à 1943 visant les Juifs de Tunisie : comment lire le relevé

Fichier : `data/brut/jort_1940_1943_juifs.csv`. Relevé du 27 novembre 2026.

## Méthode
- Source : fascicules de l'édition arabe du Journal officiel tunisien, juin 1940 - mai 1943 (470 numéros, base locale `PDFs-legislation-tunisie`). L'édition française de ces années n'est pas dans la base.
- OCR tesseract (arabe et français) des deux premières pages (sommaire) de chaque numéro, puis recherche des mots يهود, اليهود, إسرائيلي, juif, israélite (`scripts/ocr_jort.sh`, `scripts/jort_cherche.py`), puis OCR complet des 22 numéros concernés.
- Les intitulés et résumés sont des traductions de l'OCR arabe, très bruité. Les dates des textes sont souvent illisibles : la date de parution du numéro est certaine, la date de signature est à vérifier.

## Confiance
- « moyenne » : objet du texte lisible, date de signature à confirmer.
- « faible » : objet seulement deviné à partir de quelques mots.
- Tout est à vérifier sur le scan (colonne `fichier_source`, page indiquée) ou dans l'édition française.

## Limites connues
- Un texte dont le sommaire n'emploie pas ces mots, ou dont l'OCR les a mal lus, n'est pas relevé. Exemple : le décret du 26 juin 1941 modifiant le statut est cité par d'autres textes, mais sa propre parution n'a pas été trouvée. De même pour le décret d'août 1941 sur le recensement des Juifs et pour la nomination des administrateurs provisoires (octobre 1942).
- Aucun texte de l'occupation allemande (novembre 1942 - mai 1943) n'apparaît : les amendes et réquisitions allemandes n'ont pas été publiées au JORT.
- Dates de référence pour recouper : H. Kazdaghli (voir `spoliations_juifs_tunisie.md`).
