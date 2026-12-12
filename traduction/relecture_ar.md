# Version arabe : termes à traduire ou à faire relire

Fichier généré par `scripts/termes.py` à partir de `traduction/termes.json`. Modifier le fichier JSON, pas celui-ci.

Les pages arabes (`docs/ar/`) ont été traduites depuis le français, avec l'aide d'un outil d'IA, et doivent être relues par un arabophone. État : 1 à traduire, 28 à relire, 0 relus.

Les visiteurs proposent une traduction depuis la page Participer (section « Aider à traduire ») : la proposition arrive comme ticket GitHub avec l'étiquette « traduction ».

## Mettre à jour

1. Une proposition est acceptée : corriger le texte arabe dans sa source (`scripts/accueil_ar.py`, `data/histoires_ar.json` ou `scripts/contribuer_ar.py`), relancer le script de la page, puis passer le terme à « relu » dans `traduction/termes.json` avec le numéro du ticket.
2. Une page arabe change : relancer `python3 -I scripts/termes.py`, qui signale les traductions qui n'apparaissent plus.
3. Un nouveau terme : l'ajouter à `traduction/termes.json` (statut « à traduire » s'il n'a pas encore de traduction).

## Termes

| Français | Arabe | Statut | Remarque |
|---|---|---|---|
| Patrimoine tunisien à l'étranger | التراث التونسي في الخارج | à relire | ou « الموروث » |
| Inventaire | الجرد | à relire | ou « القائمة الجردية » |
| Fiche | بطاقة | à relire | usage courant en Tunisie ? |
| Notice (du musée) | بطاقة المتحف | à relire | ou « الوصف الرسمي » |
| Récits de départ | قصص الخروج | à relire | ou « حكايات الرحيل » |
| Le droit | القانون | à relire |  |
| On en parle | في الإعلام | à relire |  |
| Nos sources | مصادرنا | à relire |  |
| Participer | شارك | à relire |  |
| Restitution | — | à traduire | terme juridique tunisien usuel : استرجاع ou إرجاع ? |
| Établi | ثابت | à relire |  |
| Discuté | محلّ نقاش | à relire |  |
| Hypothèse | فرضية | à relire |  |
| Mode de sortie | طريقة خروج | à relire |  |
| Acteur (fouilleur, donateur, marchand) | فاعل | à relire | peu naturel ; « متدخّل » ? |
| Ticket (GitHub) | تذكرة | à relire |  |
| Données personnelles | معطيات شخصية | à relire | usage tunisien ; « بيانات » au Machrek |
| Hadrumète | حضرموت | à relire | nom antique de Sousse |
| Utique | أوتيك | à relire |  |
| Le Magenta (navire) | «ماجنتا» | à relire |  |
| Louis Poinssot | لويس بوانسو | à relire |  |
| Metropolitan Museum | متحف المتروبوليتان | à relire |  |
| L'Amour vendangeur (mosaïque) | إيروس قاطف العنب | à relire | titre arabe en usage au Bardo ? |
| Les Amours pêcheurs (mosaïque) | إيروسات الصيّادين | à relire | titre arabe en usage au Bardo ? |
| Monument détruit | معلم مدمَّر | à relire | étiquette de récit |
| Provenance inexacte | مصدر غير صحيح | à relire | étiquette de récit ; « منشأ » ? |
| Don contesté | هبة مطعون فيها | à relire | étiquette de récit |
| Carte des objets | خريطة القطع | à relire | lien de l'accueil ; la page Carte est en français |
| Sortie non documentée | إخراج غير موثّق | à relire | étiquette de récit |

Restent en français, volontairement : les sources citées, les titres des fiches et des articles, les missions, et les pages Inventaire, Le droit, On en parle, Nos sources.
