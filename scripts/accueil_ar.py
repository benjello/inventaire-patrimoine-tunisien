"""Génère docs/ar/index.html (accueil en arabe, de droite à gauche) à partir de docs/index.html.
Les traductions sont ci-dessous ; elles doivent être relues par un arabophone. Usage : python3 -I scripts/accueil_ar.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
t = open(R + 'docs/index.html', encoding='utf-8').read()
T = [
 ('<html lang="fr">', '<html lang="ar" dir="rtl">'),
 ("<title>Patrimoine tunisien à l'étranger</title>", "<title>التراث التونسي في الخارج</title>"),
 ('content="Inventaire sourcé des biens culturels sortis de Tunisie et conservés dans les musées étrangers."', 'content="جرد موثّق بالمصادر للممتلكات الثقافية التي خرجت من تونس وتحتفظ بها متاحف أجنبية."'),
 ('href="site.css"', 'href="../site.css"'),
 ('''<a class="nom" href="index.html">Patrimoine tunisien à l'étranger</a><nav aria-label="Rubriques"><a href="index.html" aria-current="page">Accueil</a><a href="inventaire.html">Inventaire</a><a href="histoires.html">Récits de départ</a><a href="textes.html">Le droit</a><a href="presse.html">On en parle</a><a href="methode.html">Nos sources</a><a href="contribuer.html">Participer</a></nav>''',
  '''<a class="nom" href="index.html">التراث التونسي في الخارج</a><nav aria-label="الأبواب"><a href="index.html" aria-current="page">الرئيسية</a><a href="../inventaire.html" lang="fr" title="بالفرنسية">الجرد</a><a href="histoires.html">قصص الخروج</a><a href="../textes.html" title="بالفرنسية">القانون</a><a href="../presse.html" title="بالفرنسية">في الإعلام</a><a href="../methode.html" title="بالفرنسية">مصادرنا</a><a href="contribuer.html">شارك</a></nav>'''),
 ('<div class="langs" aria-label="Langue"><a href="#" aria-current="true" lang="fr">FR</a><a href="ar/index.html" lang="ar" hreflang="ar">عربي</a>',
  '<div class="langs" aria-label="اللغة"><a href="../index.html" lang="fr">FR</a><a href="index.html" aria-current="true" lang="ar">عربي</a>'),
 ("<h1>Des chefs-d'œuvre de Tunisie sont au <em>Louvre</em>, au <em>British Museum</em>, au <em>Met</em>.</h1>",
  "<h1>روائع من تونس في <em>اللوفر</em> و<em>المتحف البريطاني</em> و<em>متحف المتروبوليتان</em>.</h1>"),
 ("<p>Une impératrice de Carthage, les feuillets du Coran bleu de Kairouan, les mosaïques d'Hadrumète : un inventaire sourcé des biens culturels sortis de Tunisie, et de la manière dont ils sont partis.</p>",
  "<p>إمبراطورة من قرطاج، وأوراق المصحف الأزرق من القيروان، وفسيفساء حضرموت (سوسة): جرد موثّق بالمصادر للممتلكات الثقافية التي خرجت من تونس، وللطريقة التي خرجت بها.</p><p class=\"fr-note\">البطاقات والقصص المفصّلة متاحة بالفرنسية حاليًا.</p>"),
 ('<a class="btn" href="inventaire.html">Voir les objets</a><a class="btn alt" href="histoires.html">Lire les récits</a>',
  '<a class="btn" href="../inventaire.html">شاهد القطع</a><a class="btn alt" href="histoires.html">اقرأ القصص</a>'),
 ("<h2 id=\"t-chefs\">Chefs-d'œuvre</h2><p class=\"sub\">Quelques-unes des pièces majeures de l'inventaire, et le musée qui les conserve aujourd'hui.</p>",
  '<h2 id="t-chefs">روائع</h2><p class="sub">بعض أهمّ قطع الجرد، والمتحف الذي يحتفظ بها اليوم.</p>'),
 ('aria-label="Objets précédents">←</button><button type="button" id="next" aria-label="Objets suivants">→</button>',
  'aria-label="القطع السابقة">→</button><button type="button" id="next" aria-label="القطع التالية">←</button>'),
 ('''aria-label="Chefs-d'œuvre, défilement horizontal"''', 'aria-label="روائع، تمرير أفقي"'),
 ('''<h2 id="t-chrono">Comment ils sont partis</h2><p class="sub">De la Régence au protectorat, puis au marché de l'art : les grandes étapes, chacune racontée et sourcée dans les <a href="histoires.html">récits de départ</a>.</p>''',
  '<h2 id="t-chrono">كيف خرجت</h2><p class="sub">من عهد الإيالة إلى الحماية، ثمّ إلى سوق الفنّ: المراحل الكبرى، وكلّ منها مرويّة وموثّقة في <a href="histoires.html">قصص الخروج</a>.</p>'),
 ('<b><a href="histoires.html#dougga">Dougga</a></b><p>Le consul britannique fait arracher l\'inscription du mausolée libyco-punique. Elle est au British Museum.</p>',
  '<b><a href="histoires.html#dougga">دقّة</a></b><p>القنصل البريطاني يأمر بانتزاع نقش الضريح الليبي البوني، وهو اليوم في المتحف البريطاني.</p>'),
 ('<b><a href="histoires.html#davis">Carthage, Royal Navy</a></b><p>Les mosaïques fouillées par Nathan Davis embarquent pour Londres.</p>',
  '<b><a href="histoires.html#davis">قرطاج، البحرية الملكية</a></b><p>الفسيفساء التي نقّب عنها ناثان ديفيس تُشحن إلى لندن.</p>'),
 ("<b><a href=\"histoires.html#khaznadar\">Vienne</a></b><p>Antiquités de la collection Khaznadar exposées à l'Exposition universelle, puis offertes à l'empereur.</p>",
  '<b><a href="histoires.html#khaznadar">فيينا</a></b><p>آثار من مجموعة الخزندار تُعرض في المعرض العالمي، ثمّ تُهدى إلى الإمبراطور.</p>'),
 ('<b><a href="histoires.html#magenta">Le Magenta</a></b><p>Plus de deux mille stèles et la statue de Sabine coulent en rade de Toulon.</p>',
  '<b><a href="histoires.html#magenta">السفينة «ماجنتا»</a></b><p>أكثر من ألفي نصب وتمثال سابينا تغرق في ميناء طولون.</p>'),
 ("<b><a href=\"histoires.html#utique\">Protectorat</a></b><p>Fouilles d'Utique : des stèles venues d'ailleurs sont présentées au Louvre comme des trouvailles.</p>",
  '<b><a href="histoires.html#utique">الحماية</a></b><p>حفريات أوتيك: أنصاب جُلبت من أماكن أخرى تُقدَّم في اللوفر على أنّها لُقى من الموقع.</p>'),
 ("<b><a href=\"histoires.html#amour-vendangeur\">Une mosaïque coupée</a></b><p>L'Amour vendangeur entre au Louvre ; le reste du pavement est au Bardo.</p>",
  '<b><a href="histoires.html#amour-vendangeur">فسيفساء مقسومة</a></b><p>لوحة «إيروس قاطف العنب» تدخل اللوفر، وبقيّة الأرضية في متحف باردو.</p>'),
 ('<b><a href="textes.html">Indépendance</a></b><p>La Tunisie se dote ensuite de ses propres lois de protection du patrimoine.</p>',
  '<b><a href="../textes.html">الاستقلال</a></b><p>تسنّ تونس لاحقًا قوانينها الخاصة لحماية التراث.</p>'),
 ("<b><a href=\"histoires.html#djellouli\">Paris, enchères</a></b><p>La vente de la collection Djellouli est suspendue après l'intervention de l'Institut national du patrimoine.</p>",
  '<b><a href="histoires.html#djellouli">باريس، مزاد علني</a></b><p>تعليق بيع مجموعة الجلولي بعد تدخّل المعهد الوطني للتراث.</p>'),
 ('''<h2 id="t-chiffres">En chiffres</h2>''', '<h2 id="t-chiffres">بالأرقام</h2>'),
 ("<a href=\"inventaire.html\">Parcourir l'inventaire complet →</a>", '<a href="../inventaire.html">تصفّح الجرد كاملًا ←</a>'),
 ('<a href="carte.html">Voir la carte des objets →</a>', '<a href="../carte.html" title="بالفرنسية">خريطة القطع ←</a>'),
 ("<footer><p>Inventaire sourcé : chaque fiche renvoie à la notice officielle du musée qui conserve l'objet. Les images appartiennent aux musées et sont affichées depuis leur site, avec leur crédit. <a href=\"methode.html\">Nos sources</a> · <a href=\"contribuer.html\">Participer</a>.</p></footer>",
  '<footer><p>جرد موثّق: كلّ بطاقة تحيل إلى البطاقة الرسمية للمتحف الذي يحتفظ بالقطعة. الصور ملك للمتاحف وتُعرض من مواقعها مع ذكر مصدرها. <a href="../methode.html">مصادرنا</a> · <a href="contribuer.html">شارك</a>.</p></footer>'),
 # script
 ('if(/^#TN-/.test(location.hash))location.replace("inventaire.html"+location.hash);', ''),
 ('[/Louvre/,"Louvre","Paris"],[/British Museum/,"British Museum","Londres"],[/Metropolitan/,"Metropolitan Museum","New York"],[/Getty/,"Getty","Los Angeles"],[/Kunsthistorisches/,"Kunsthistorisches Museum","Vienne"],[/Rijksmuseum van Oudheden/,"Rijksmuseum van Oudheden","Leyde"],[/Victoria and Albert/,"Victoria and Albert","Londres"],[/Islamic Art \\(Qatar/,"Musée d\'Art islamique","Doha"],[/Penn Museum/,"Penn Museum","Philadelphie"],[/Uffizi/,"Offices","Florence"]',
  '[/Louvre/,"اللوفر","باريس"],[/British Museum/,"المتحف البريطاني","لندن"],[/Metropolitan/,"متحف المتروبوليتان","نيويورك"],[/Getty/,"متحف غيتي","لوس أنجلس"],[/Kunsthistorisches/,"متحف تاريخ الفن","فيينا"],[/Rijksmuseum van Oudheden/,"المتحف الوطني للآثار","لايدن"],[/Victoria and Albert/,"متحف فيكتوريا وألبرت","لندن"],[/Islamic Art \\(Qatar/,"متحف الفن الإسلامي","الدوحة"],[/Penn Museum/,"متحف بن","فيلادلفيا"],[/Uffizi/,"معرض أوفيزي","فلورنسا"]'),
 ("textContent:'Image du musée'", "textContent:'صورة المتحف'"), ("'<div class=\"ph\">Image du musée</div>'", "'<div class=\"ph\">صورة المتحف</div>'"),
 ("'<span class=\"lab\">Où ils sont aujourd\\'hui</span>'", "'<span class=\"lab\">أين هي اليوم</span>'"),
 ('href="inventaire.html#TN-0010"', 'href="../inventaire.html#TN-0010"'),
 ("<figcaption>Statue de l'impératrice Sabine, Carthage, IIe siècle. ${esc(sab.institution)}.", "<figcaption>تمثال الإمبراطورة سابينا، قرطاج، القرن الثاني. ${esc(sab.institution)}."),
 ('class="pc" href="inventaire.html#', 'class="pc" href="../inventaire.html#'),
 ('$("prev").onclick=()=>tr.scrollBy({left:-pas(),behavior:"smooth"});', '$("prev").onclick=()=>tr.scrollBy({left:pas(),behavior:"smooth"});'),
 ('$("next").onclick=()=>tr.scrollBy({left:pas(),behavior:"smooth"});', '$("next").onclick=()=>tr.scrollBy({left:-pas(),behavior:"smooth"});'),
 ('fetch("fiches.json"', 'fetch("../fiches.json"'),
 ('`<a href="inventaire.html?musee=', '`<a href="../inventaire.html?musee='),
 ('<span>objets décrits</span>', '<span>قطعة موصوفة</span>'), ('<span>institutions</span>', '<span>مؤسسة</span>'), ('<span>pays</span>', '<span>بلدًا</span>'),
 ('<span>pièces de valeur majeure</span>', '<span>قطعة ذات قيمة كبرى</span>'), ('<span>pièces de valeur importante</span>', '<span>قطعة ذات قيمة مهمّة</span>'),
]
for a, b in T:
    if a not in t: raise SystemExit('Introuvable dans index.html : ' + a[:80])
    t = t.replace(a, b)
rtl = '''<style>
/* Arabe, de droite à gauche */
body,h1,h2,h3,.site .nom,.chrono b,.chrono .y,.musees span,.pc .where{font-family:"Noto Naskh Arabic","IBM Plex Sans",serif}
h1{line-height:1.35}.hero h1 em{font-style:normal}
.chrono li{padding:16px 0 0 22px}.chrono li::before{left:auto;right:0}
.btn{margin:0 0 10px 10px}
.musees small{margin-left:0;margin-right:6px}
.fr-note{font-size:14px!important;margin:-14px 0 22px!important}
@media (max-width:560px){.chrono{border-left:0;border-right:2px solid var(--sand-l);padding-left:0;padding-right:18px;margin-left:0;margin-right:6px}.chrono li{padding:0 0 22px}.chrono li::before{left:auto;right:-25px}}
@media (max-width:760px){.langs{right:auto;left:16px}.site .nom{padding-right:0;padding-left:150px}}
</style>
</head>'''
t = t.replace('</head>', rtl, 1)
os.makedirs(R + 'docs/ar', exist_ok=True)
open(R + 'docs/ar/index.html', 'w', encoding='utf-8').write(t)
print('docs/ar/index.html écrit')

# Tient à jour la liste des termes à traduire (docs/termes.json)
import subprocess as _sp, sys as _sys, os as _os
_sp.run([_sys.executable, "-I", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "termes.py")], check=True)
# En-têtes communs (partage, icône, polices) et sitemap
_sp.run([_sys.executable, "-I", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "entetes.py")], check=True)
