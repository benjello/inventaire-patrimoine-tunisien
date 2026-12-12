"""Liste des termes à traduire ou à relire : une seule source, traduction/termes.json.
Usage : python3 -I scripts/termes.py
- vérifie le fichier (statuts, identifiants uniques) ;
- signale les traductions qui n'apparaissent plus dans les pages arabes (à corriger dans la liste) ;
- écrit docs/termes.json (lu par la page Participer) et régénère traduction/relecture_ar.md.
À relancer après chaque modification d'une page arabe ou après l'examen d'une proposition de traduction
(statut « relu » et numéro du ticket dans « ticket »). verifier_site.js contrôle que docs/termes.json est à jour."""
import json, os, glob, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STATUTS = ['à traduire', 'à relire', 'relu']
T = json.load(open('traduction/termes.json', encoding='utf-8'))
err = []
ids = [t['id'] for t in T]
if len(ids) != len(set(ids)): err.append('identifiants en double')
for t in T:
    if t.get('statut') not in STATUTS: err.append('%s : statut inconnu « %s »' % (t['id'], t.get('statut')))
    if t['statut'] != 'à traduire' and not t.get('ar'): err.append('%s : statut « %s » sans traduction' % (t['id'], t['statut']))
if err: sys.exit('ÉCHEC\n' + '\n'.join(err))
pages = ''.join(open(p, encoding='utf-8').read() for p in glob.glob('docs/ar/*.html'))
absents = [t['id'] for t in T if t.get('ar') and t['ar'] not in pages]
for i in absents: print('attention : la traduction de « %s » n\'apparaît plus dans les pages arabes' % i)
json.dump(T, open('docs/termes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open('docs/termes.json', 'a', encoding='utf-8').write('\n')
n = {s: sum(t['statut'] == s for t in T) for s in STATUTS}
lignes = ['| %s | %s | %s | %s |' % (t['fr'], t.get('ar') or '—', t['statut'] + (' (ticket %s)' % t['ticket'] if t.get('ticket') else ''), t.get('note', '')) for t in T]
open('traduction/relecture_ar.md', 'w', encoding='utf-8').write('''# Version arabe : termes à traduire ou à faire relire

Fichier généré par `scripts/termes.py` à partir de `traduction/termes.json`. Modifier le fichier JSON, pas celui-ci.

Les pages arabes (`docs/ar/`) ont été traduites depuis le français, avec l'aide d'un outil d'IA, et doivent être relues par un arabophone. État : %d à traduire, %d à relire, %d relus.

Les visiteurs proposent une traduction depuis la page Participer (section « Aider à traduire ») : la proposition arrive comme ticket GitHub avec l'étiquette « traduction ».

## Mettre à jour

1. Une proposition est acceptée : corriger le texte arabe dans sa source (`traduction/chaines/<page>.ar.json`, ou `data/histoires_ar.json` pour les récits), relancer `scripts/traduire.py` (ou `scripts/histoires.py`), puis passer le terme à « relu » dans `traduction/termes.json` avec le numéro du ticket.
2. Une page arabe change : relancer `python3 -I scripts/termes.py`, qui signale les traductions qui n'apparaissent plus.
3. Un nouveau terme : l'ajouter à `traduction/termes.json` (statut « à traduire » s'il n'a pas encore de traduction).

## Termes

| Français | Arabe | Statut | Remarque |
|---|---|---|---|
%s

Restent en français, volontairement : les sources citées, le contenu des fiches (titres, descriptions, historique), les titres et résumés des articles de presse, et les missions. Toutes les pages du site existent en arabe. Les résumés juridiques (page Le droit) sont une traduction non officielle : la relecture d'un juriste arabophone est prioritaire.
''' % (n['à traduire'], n['à relire'], n['relu'], '\n'.join(lignes)))
print('docs/termes.json et traduction/relecture_ar.md écrits : %d termes (%d à traduire, %d à relire, %d relus)' % (len(T), n['à traduire'], n['à relire'], n['relu']))
