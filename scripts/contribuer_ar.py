"""Génère docs/ar/contribuer.html (page Participer en arabe, de droite à gauche) à partir de docs/contribuer.html.
Les missions et les titres des fiches restent en français (chargés depuis les fichiers JSON publiés).
Traductions à faire relire par un arabophone. Usage : python3 -I scripts/contribuer_ar.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
t = open(R + 'docs/contribuer.html', encoding='utf-8').read()
T = [
 ('<html lang="fr">', '<html lang="ar" dir="rtl">'),
 ("Participer · Patrimoine tunisien à l'étranger", 'شارك · التراث التونسي في الخارج'),
 ('href="site.css"', 'href="../site.css"'),
 ('''<a class="nom" href="index.html">Patrimoine tunisien à l'étranger</a><nav aria-label="Rubriques"><a href="index.html">Accueil</a><a href="inventaire.html">Inventaire</a><a href="histoires.html">Récits de départ</a><a href="textes.html">Le droit</a><a href="presse.html">On en parle</a><a href="methode.html">Nos sources</a><a href="contribuer.html" aria-current="page">Participer</a></nav>''',
  '''<a class="nom" href="index.html">التراث التونسي في الخارج</a><nav aria-label="الأبواب"><a href="index.html">الرئيسية</a><a href="../inventaire.html" title="بالفرنسية">الجرد</a><a href="histoires.html">قصص الخروج</a><a href="../textes.html" title="بالفرنسية">القانون</a><a href="../presse.html" title="بالفرنسية">في الإعلام</a><a href="../methode.html" title="بالفرنسية">مصادرنا</a><a href="contribuer.html" aria-current="page">شارك</a></nav>'''),
 ('<div class="langs" aria-label="Langue"><a href="#" aria-current="true" lang="fr">FR</a><a href="ar/contribuer.html" lang="ar" hreflang="ar">عربي</a>',
  '<div class="langs" aria-label="اللغة"><a href="../contribuer.html" lang="fr" hreflang="fr">FR</a><a href="contribuer.html" aria-current="true" lang="ar">عربي</a>'),
 ("<h1>Participer à l'inventaire</h1>", '<h1>شارك في الجرد</h1>'),
 ("<p class=\"lede\">Il manque une photo à certaines fiches, et beaucoup ne disent pas encore comment l'objet a quitté la Tunisie. Si vous avez vu l'un de ces objets, si vous connaissez une archive, un article ou une ancienne photographie, votre aide compte. Chaque contribution est vérifiée avant d'entrer dans l'inventaire, et sa source est citée.</p>",
  '<p class="lede">بعض البطاقات تنقصها صورة، وكثير منها لا يذكر بعدُ كيف غادرت القطعة تونس. إن رأيت إحدى هذه القطع، أو كنت تعرف أرشيفًا أو مقالًا أو صورة قديمة، فمساعدتك مهمّة. كلّ مساهمة تُراجَع قبل دخولها الجرد، ويُذكر مصدرها.</p><p class="lede">يمكنك الكتابة بالعربية أو بالفرنسية. قائمة المهامّ وعناوين البطاقات بالفرنسية حاليًا.</p>'),
 ('<h2 id="t-form">Envoyer sans compte</h2>', '<h2 id="t-form">أرسل دون حساب</h2>'),
 ("<p class=\"sub\">Remplissez ce formulaire : votre envoi devient un ticket public sur le dépôt du projet, où chacun peut suivre ce qui en est fait. Aucune adresse électronique n'est demandée.</p>",
  '<p class="sub">املأ هذه الاستمارة: تصبح رسالتك تذكرة علنية في مستودع المشروع، يستطيع كلّ واحد أن يتابع ما يُفعل بها. لا نطلب أيّ عنوان بريد إلكتروني.</p>'),
 ('<p class="form-off" id="form-off">Ce formulaire sera ouvert très prochainement. En attendant, les boutons ci-dessous passent par GitHub (compte gratuit).</p>',
  '<p class="form-off" id="form-off">ستُفتح هذه الاستمارة قريبًا جدًّا. وفي الأثناء، تمرّ الأزرار أدناه عبر GitHub (حساب مجاني).</p>'),
 ('<legend>Vous envoyez</legend>', '<legend>ترسل</legend>'),
 ('checked> Un renseignement</label>', 'checked> معلومة</label>'),
 ('value="photo"> Une photo</label>', 'value="photo"> صورة</label>'),
 ('value="page"> Une page que le projet ne peut pas lire</label>', 'value="page"> صفحة لا يستطيع المشروع قراءتها</label>'),
 ('Fiche concernée <small>(facultatif, ex. TN-0010)</small>', 'البطاقة المعنيّة <small>(اختياري، مثلًا TN-0010)</small>'),
 ('Votre message<textarea', 'رسالتك<textarea'),
 ('''placeholder="Ce que vous savez, ce que vous avez vu, l'erreur à corriger…"''', 'placeholder="ما تعرفه، ما رأيته، الخطأ الذي يجب تصحيحه…"'),
 ('Source <small>(livre et page, article, archive, lien)</small><input name="source" placeholder="Auteur, titre, année, page, ou une adresse web">',
  'المصدر <small>(كتاب وصفحة، مقال، أرشيف، رابط)</small><input name="source" placeholder="المؤلّف، العنوان، السنة، الصفحة، أو عنوان موقع">'),
 ('Photo <small>(JPEG, PNG ou WebP, 6 Mo au plus ; ou un lien Wikimedia Commons dans « Source »)</small>',
  'الصورة <small>(JPEG أو PNG أو WebP، بحدّ أقصى 6 ميغابايت؛ أو رابط من ويكيميديا كومنز في خانة «المصدر»)</small>'),
 ('Licence<select name="licence"><option value="">Choisir</option>', 'الرخصة<select name="licence"><option value="">اختر</option>'),
 ('<option>CC0 (domaine public)</option><option>Photo ancienne du domaine public</option>',
  '<option value="CC0 (domaine public)">CC0 (ملك عامّ)</option><option value="Photo ancienne du domaine public">صورة قديمة في الملك العامّ</option>'),
 ('Crédit à afficher <small>(facultatif, public : un pseudonyme suffit)</small>', 'اسم صاحب الصورة <small>(اختياري وعلني: يكفي اسم مستعار)</small>'),
 ("J'ai compris que mon envoi sera public, et je n'y mets pas de données personnelles (les miennes ou celles d'autrui).",
  'فهمت أنّ رسالتي ستكون علنية، ولن أضع فيها معطيات شخصية (معطياتي أو معطيات غيري).'),
 ('<button class="btn" type="submit">Envoyer</button>', '<button class="btn" type="submit">أرسل</button>'),
 ('<h3>Un renseignement</h3>', '<h3>معلومة</h3>'),
 ("<p>Une date de sortie, le nom d'un fouilleur ou d'un donateur, une erreur dans une fiche, un objet absent de l'inventaire.</p>",
  '<p>تاريخ خروج، اسم منقّب أو واهب، خطأ في بطاقة، قطعة غائبة عن الجرد.</p>'),
 ('<ul><li>Indiquez toujours votre source : livre, article, archive, page web, avec la page ou le lien.</li>\n<li>Ce qui ne peut pas être sourcé est noté comme hypothèse, pas comme un fait.</li></ul>',
  '<ul><li>اذكر مصدرك دائمًا: كتاب، مقال، أرشيف، صفحة ويب، مع رقم الصفحة أو الرابط.</li>\n<li>ما لا يمكن توثيقه يُسجَّل فرضيةً لا حقيقةً.</li></ul>'),
 ('>Envoyer un renseignement</a>', '>أرسل معلومة</a>'),
 ('<h3>Une photo</h3>', '<h3>صورة</h3>'),
 ('<p>Une photo que vous avez prise vous-même dans un musée, ou une photographie ancienne libre de droits.</p>',
  '<p>صورة التقطتها بنفسك في متحف، أو صورة قديمة حرّة الحقوق.</p>'),
 ('<ul><li>Respectez le règlement de photographie du musée.</li>', '<ul><li>احترم قواعد التصوير في المتحف.</li>'),
 ('<li>Le plus simple : déposez-la sur <a href="https://commons.wikimedia.org/wiki/Special:UploadWizard" rel="noopener">Wikimedia Commons</a> sous licence libre (CC BY-SA 4.0 ou CC0), puis envoyez-nous le lien.</li>',
  '<li>الأبسط: ارفعها على <a href="https://commons.wikimedia.org/wiki/Special:UploadWizard" rel="noopener">ويكيميديا كومنز</a> برخصة حرّة (<bdi>CC BY-SA 4.0</bdi> أو <bdi>CC0</bdi>)، ثمّ أرسل إلينا الرابط.</li>'),
 ("<li>Pas d'image reprise des sites des musées ou des maisons de vente : elles sont sous droits.</li><li>Pas de photo de personnes reconnaissables.</li></ul>",
  '<li>لا صور مأخوذة من مواقع المتاحف أو دور المزادات: فهي محميّة بحقوق.</li><li>لا صور لأشخاص يمكن التعرّف عليهم.</li></ul>'),
 ('>Proposer une photo</a>', '>اقترح صورة</a>'),
 ('<h3>Une page que nous ne pouvons pas lire</h3>', '<h3>صفحة لا نستطيع قراءتها</h3>'),
 ("<p>Certains sites refusent la lecture automatique (British Museum, Drouot, Millon). Si vous consultez une de leurs notices ou un de leurs lots, enregistrez la page (Ctrl+S ou « Imprimer en PDF ») et joignez-la à un renseignement, avec son adresse.</p>",
  '<p>بعض المواقع ترفض القراءة الآلية (المتحف البريطاني، دروو، ميلون). إن اطّلعت على إحدى بطاقاتها أو قطعها المعروضة للبيع، احفظ الصفحة (<bdi>Ctrl+S</bdi> أو «طباعة بصيغة PDF») وأرفقها بمعلومة، مع عنوانها.</p>'),
 ('>Envoyer une page</a>', '>أرسل صفحة</a>'),
 ('<h3>Comment ça marche</h3>', '<h3>كيف يعمل ذلك</h3>'),
 ("<p>Chaque contribution devient un ticket public et horodaté du dépôt GitHub du projet : chacun peut voir ce qui a été proposé et ce qui en a été fait. Le plus simple est le formulaire, sans compte. Si vous avez un compte GitHub, vous pouvez aussi ouvrir un ticket directement.</p>",
  '<p>تصبح كلّ مساهمة تذكرة علنية مؤرّخة في مستودع المشروع على GitHub: يستطيع كلّ واحد أن يرى ما اقتُرح وما فُعل به. الأبسط هو الاستمارة، دون حساب. وإن كان لديك حساب على GitHub، يمكنك أيضًا فتح تذكرة مباشرة.</p>'),
 ("<p>N'y mettez pas de données personnelles, ni les vôtres ni celles de tiers (acheteurs, vendeurs particuliers) : le ticket est public. Un pseudonyme suffit pour le crédit d'une photo.</p>",
  '<p>لا تضع فيها معطيات شخصية، لا معطياتك ولا معطيات غيرك (مشترون، باعة خواصّ): التذكرة علنية. يكفي اسم مستعار لنسبة الصورة.</p>'),
 ('<h2>Missions</h2>', '<h2>مهامّ</h2>'),
 ('<p class="counts">Des tâches précises, à faire à la main, que nous ne pouvons pas faire nous-mêmes. Choisissez-en une, puis envoyez le résultat avec le bouton de la mission.</p>',
  '<p class="counts">مهامّ محدّدة تُنجز يدويًّا ولا نستطيع القيام بها بأنفسنا. اختر واحدة، ثمّ أرسل النتيجة بزرّ المهمّة. نصوص المهامّ بالفرنسية.</p>'),
 ('<div class="missions" id="missions">', '<div class="missions" id="missions" lang="fr" dir="ltr">'),
 ('<h2>Ce qui manque</h2>', '<h2>ما ينقص</h2>'),
 ('id="counts">Chargement des fiches…</p>', 'id="counts">جارٍ تحميل البطاقات…</p>'),
 ('aria-label="Type de manque"', 'aria-label="نوع النقص"'),
 ('aria-pressed="true">Sans image</button>', 'aria-pressed="true">دون صورة</button>'),
 ('aria-pressed="false">Sortie non documentée</button>', 'aria-pressed="false">خروج غير موثّق</button>'),
 ('aria-pressed="false">Sans acteur connu</button>', 'aria-pressed="false">دون فاعل معروف</button>'),
 ("<p class=\"counts\">Liste calculée à chaque ouverture de la page à partir de l'inventaire publié : elle est toujours à jour. Les fiches de valeur majeure sont en tête.</p>",
  '<p class="counts">قائمة تُحسب عند كلّ فتح للصفحة انطلاقًا من الجرد المنشور، فهي محيَّنة دائمًا. البطاقات ذات القيمة الكبرى في المقدّمة.</p>'),
 ("<footer><p>Les images des musées leur appartiennent ; l'inventaire n'affiche que des liens vers leurs pages ou des fichiers sous licence libre.</p></footer>",
  '<footer><p>صور المتاحف ملك لها؛ ولا يعرض الجرد إلّا روابط إلى صفحاتها أو ملفّات برخصة حرّة.</p></footer>'),
 ('<script src="config.js">', '<script src="../config.js">'),
 ('language:"fr"', 'language:"ar"'),
 ('msg.textContent="Envoi en cours…"', 'msg.textContent="جارٍ الإرسال…"'),
 ('`Merci ! Votre envoi est en ligne : <a href="${j.url}" rel="noopener">ticket n° ${j.numero}</a>.`:"Merci !"',
  '`شكرًا! رسالتك منشورة: <a href="${j.url}" rel="noopener">التذكرة رقم ${j.numero}</a>.`:"شكرًا!"'),
 ('msg.textContent="Envoi refusé : "+(j.erreur||"erreur inconnue")+"."', 'msg.textContent="رُفض الإرسال: "+(j.erreur||"خطأ غير معروف")+"."'),
 ('msg.textContent="L\'envoi n\'a pas abouti. Réessayez dans un moment."', 'msg.textContent="لم يتمّ الإرسال. أعد المحاولة بعد قليل."'),
 ('<span class="t">${esc(r.titre)}</span>', '<span class="t" lang="fr">${esc(r.titre)}</span>'),
 ('${cur==="img"?"Proposer une photo":"Envoyer un renseignement"}</a> <a href="${esc(r.url_fiche)}" rel="noopener">Notice</a>',
  '${cur==="img"?"اقترح صورة":"أرسل معلومة"}</a> <a href="${esc(r.url_fiche)}" rel="noopener">بطاقة المتحف</a>'),
 ('"<li>Rien ne manque dans cette catégorie.</li>"', '"<li>لا ينقص شيء في هذه الفئة.</li>"'),
 ('`${d.length} fiches : ${n("img")} sans image, ${n("sortie")} sans date ni mode de sortie, ${n("acteurs")} sans acteur connu.`',
  '`${d.length} بطاقة: ${n("img")} دون صورة، ${n("sortie")} دون تاريخ أو طريقة خروج، ${n("acteurs")} دون فاعل معروف.`'),
 ('textContent="Impossible de charger les fiches."', 'textContent="تعذّر تحميل البطاقات."'),
 ('fetch("fiches.json"', 'fetch("../fiches.json"'),
 ('fetch("missions.json"', 'fetch("../missions.json"'),
 ('value="traduction"> Une traduction</label>', 'value="traduction"> ترجمة</label>'),
 ("Terme ou passage à traduire <small>(en français, tel qu'il apparaît sur le site)</small>", 'المصطلح أو المقطع المراد ترجمته <small>(بالفرنسية، كما يظهر في الموقع)</small>'),
 ('Langue<select name="langue"><option value="arabe">Arabe</option><option value="anglais">Anglais</option></select>', 'اللغة<select name="langue"><option value="arabe">العربية</option><option value="anglais">الإنجليزية</option></select>'),
 ('<h2>Aider à traduire</h2>', '<h2>ساعد في الترجمة</h2>'),
 ("<p class=\"counts\">Le site existe aussi en arabe, et une version anglaise est en préparation. La traduction arabe n'a pas encore été relue : si un terme sonne faux, ou si vous connaissez l'usage tunisien, proposez mieux. Vous pouvez aussi proposer la traduction d'un terme ou d'un passage qui n'est pas dans la liste.</p>",
  '<p class="counts">للموقع نسخة عربية، ونسخة إنجليزية قيد الإعداد. لم تُراجَع الترجمة العربية بعدُ: إن بدا لك مصطلح غير موفّق، أو كنت تعرف الاستعمال التونسي، فاقترح أفضل منه. يمكنك أيضًا اقتراح ترجمة مصطلح أو مقطع غير موجود في القائمة.</p>'),
 ('data-tpl="traduction">Proposer une traduction</a>', 'data-tpl="traduction">اقترح ترجمة</a>'),
 ('id="t-counts">Chargement des termes…</p>', 'id="t-counts">جارٍ تحميل المصطلحات…</p>'),
 ('const ST={"à traduire":"à traduire","à relire":"à relire","relu":"relu"};', 'const ST={"à traduire":"للترجمة","à relire":"للمراجعة","relu":"رُوجع"};'),
 ('`${T.length} termes de la version arabe : ${n("à traduire")} à traduire, ${n("à relire")} à relire, ${n("relu")} relus. Liste mise à jour à chaque changement du site.`',
  '`${T.length} مصطلحًا في النسخة العربية: ${n("à traduire")} للترجمة، ${n("à relire")} للمراجعة، ${n("relu")} رُوجع. تُحيَّن القائمة مع كلّ تغيير في الموقع.`'),
 ('<span class="t">${esc(t.fr)}</span>', '<span class="t" lang="fr" dir="ltr">${esc(t.fr)}</span>'),
 ('<span class="m">${esc(t.note||"")}</span><a href="${esc(link("traduction",null,{terme:t.fr}))}" rel="noopener">Proposer</a>', '<span class="m" lang="fr" dir="ltr">${esc(t.note||"")}</span><a href="${esc(link("traduction",null,{terme:t.fr}))}" rel="noopener">اقترح</a>'),
 ('textContent="Impossible de charger les termes."', 'textContent="تعذّر تحميل المصطلحات."'),
 ('fetch("termes.json"', 'fetch("../termes.json"'),
 ('s.innerHTML=`ou, avec un compte GitHub, <a href="${esc(gh(a.dataset.tpl))}" rel="noopener">ouvrir un ticket</a>`', 's.innerHTML=`أو، إن كان لديك حساب على GitHub، <a href="${esc(gh(a.dataset.tpl))}" rel="noopener">افتح تذكرة</a>`'),
 ('`<small class="gh">ou, avec un compte GitHub, <a href="${esc(gh("renseignement",null,{mission:m.titre}))}" rel="noopener">ouvrir un ticket</a></small>`', '`<small class="gh" lang="ar" dir="rtl">أو، إن كان لديك حساب على GitHub، <a href="${esc(gh("renseignement",null,{mission:m.titre}))}" rel="noopener">افتح تذكرة</a></small>`'),
 ('>Envoyer le résultat</a>', '>أرسل النتيجة</a>'),
]
for a, b in T:
    if a not in t: raise SystemExit('Introuvable dans contribuer.html : ' + a[:90])
    t = t.replace(a, b)
rtl = '''<style>
/* Arabe, de droite à gauche */
body,h1,h2,h3,.site .nom,.btn,#form,.tabs button{font-family:"Noto Naskh Arabic","IBM Plex Sans",serif}
h1{line-height:1.35}
.way ul{padding-left:0;padding-right:18px}
.hp{left:auto;right:-9999px}
[lang="fr"]{font-family:var(--body)}
.mission ol,.mission ul{padding-left:20px;padding-right:0}
@media (max-width:760px){.langs{right:auto;left:16px}.site .nom{padding-right:0;padding-left:150px}}
</style>
</head>'''
t = t.replace('</head>', rtl, 1)
os.makedirs(R + 'docs/ar', exist_ok=True)
open(R + 'docs/ar/contribuer.html', 'w', encoding='utf-8').write(t)
print('docs/ar/contribuer.html écrit')

# Tient à jour la liste des termes à traduire (docs/termes.json)
import subprocess as _sp, sys as _sys, os as _os
_sp.run([_sys.executable, "-I", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "termes.py")], check=True)
# En-têtes communs (partage, icône, polices) et sitemap
_sp.run([_sys.executable, "-I", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "entetes.py")], check=True)
