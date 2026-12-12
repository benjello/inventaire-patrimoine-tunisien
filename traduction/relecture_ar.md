# Version arabe : termes à traduire ou à faire relire

Fichier généré par `scripts/termes.py` à partir de `traduction/termes.json`. Modifier le fichier JSON, pas celui-ci.

Les pages arabes (`docs/ar/`) ont été traduites depuis le français, avec l'aide d'un outil d'IA, et doivent être relues par un arabophone. État : 0 à traduire, 40 à relire, 0 relus.

Les visiteurs proposent une traduction depuis la page Participer (section « Aider à traduire ») : la proposition arrive comme ticket GitHub avec l'étiquette « traduction ».

## Mettre à jour

1. Une proposition est acceptée : corriger le texte arabe dans sa source (`traduction/chaines/<page>.ar.json`, ou `data/histoires_ar.json` pour les récits), relancer `scripts/traduire.py` (ou `scripts/histoires.py`), puis passer le terme à « relu » dans `traduction/termes.json` avec le numéro du ticket.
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
| Restitution | استرجاع | à relire | proposé : « استرجاع » dans le texte courant, « ردّ » dans les résumés juridiques (conventions, loi française) ; « إرجاع » ? |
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
| Carte (des objets) | الخريطة | à relire | menu ; « خريطة القطع » sur l'accueil |
| Sortie non documentée | إخراج غير موثّق | à relire | étiquette de récit |
| Code du patrimoine (loi 94-35) | مجلة حماية التراث الأثري والتاريخي والفنون التقليدية | à relire | intitulé officiel arabe à vérifier au JORT 1994 n° 17 |
| Journal officiel (JORT) | الرائد الرسمي | à relire | « الرائد الرسمي للجمهورية التونسية » |
| Décret-loi | المرسوم | à relire | numérotation proposée : « المرسوم عدد 43 لسنة 2011 » |
| Décrets beylicaux | الأوامر العليّة | à relire | usage des historiens tunisiens ? |
| Agence de mise en valeur du patrimoine | وكالة إحياء التراث | à relire | nom officiel complet à vérifier (loi 88-11) |
| Domaine public de l'État | الملك العمومي للدولة | à relire |  |
| Partage de fouilles | قسمة الحفريات | à relire | terme de la loi française de 2026 |
| Niveau de preuve | مستوى الإثبات | à relire |  |
| Valeur patrimoniale (majeure, importante, courante) | قيمة كبرى | à relire | « مهمّة », « عادية » |
| Noms des mois | جانفي | à relire | usage tunisien (جانفي، فيفري، أفريل، ماي، جوان، جويلية، أوت) plutôt que les noms du Machrek |
| DRASSM (archéologie sous-marine) | إدارة الأبحاث الأثرية تحت الماء | à relire | traduction descriptive |

Restent en français, volontairement : les sources citées, le contenu des fiches (titres, descriptions, historique), les titres et résumés des articles de presse, et les missions. Toutes les pages du site existent en arabe. Les résumés juridiques (page Le droit) sont une traduction non officielle : la relecture d'un juriste arabophone est prioritaire.
