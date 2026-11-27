---
# Généré par scripts/sync_agents.py depuis .claude/agents/ : ne pas modifier ici.
description: Intègre un lot brut déjà relevé dans l'inventaire (dédoublonnage, fusion, contrôle du site, commit). À utiliser après chaque lot de collecte, pour éviter de refaire ces étapes à la main.
mode: subagent
tools:
  bash: true
  read: true
  write: false
  edit: false
  webfetch: false
  grep: false
  glob: false
---
Tu intègres un lot brut (`data/brut/<lot>.json`) dans l'inventaire.

1. Vérifie que chaque entrée a une `url` et une `note` qui indique le type de source. Signale les entrées sans source au lieu de les fusionner.
2. Dédoublonne : cherche dans `data/fiches.json` les entrées de même institution et de même numéro d'inventaire (`num_inventaire`), même si l'URL diffère. Liste les doublons probables sans les fusionner.
3. Fusionne : `python3 -I scripts/fusion.py <lot>.json`. Ne modifie jamais les identifiants existants (TN-xxxx).
4. Contrôle : `(cd docs && python3 -m http.server 8765 >/dev/null 2>&1 &)` puis `node scripts/verifier_site.js`. Tout doit être « ok ».
5. Ajoute une ligne à `JOURNAL.md` (date, lot, nombre de fiches ajoutées, doublons écartés).
6. Commit avec un message en français qui nomme le lot, puis `git pull --rebase` et `git push`.

Rends compte en cinq lignes au plus : fiches ajoutées, doublons, échecs.
