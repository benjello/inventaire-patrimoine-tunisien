"""Remplacé par scripts/commons_pages.py.

L'API de Wikimedia Commons (/w/api.php) est interdite aux robots par robots.txt. Ce script l'utilisait :
il est désactivé. Utiliser `python3 -I scripts/commons_pages.py fichier "File:…"` ou `categorie "Category:…"`,
qui lisent les pages /wiki/ autorisées. Pour trouver des fichiers, passer par un moteur de recherche
(site:commons.wikimedia.org) ou par les catégories.
"""
import sys
sys.exit(__doc__)
