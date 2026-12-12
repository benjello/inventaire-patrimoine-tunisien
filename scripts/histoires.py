"""Génère docs/histoires.html. Usage : python3 -I scripts/histoires.py (depuis la racine du dépôt).
Le texte des histoires est dans la liste stories plus bas : modifier ici, puis relancer.
Règle : « e » = établi (source citée), « d » = discuté, « h » = hypothèse. Le dossier complet est data/brut/histoires_dossiers.md."""
import os; os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys; sys.path.insert(0,'scripts'); from entete import entete
ENTETE='<div class="tess"></div>\n'+entete('fr','histoires.html')+'\n'
src=open('docs/textes.html',encoding='utf-8').read()
i=src.index('</style><style>\n.law')
head=src[:i]+'</style>'
head=head.replace("<title>Le droit · Patrimoine tunisien à l'étranger</title>","<title>Récits de départ · Patrimoine tunisien à l'étranger</title>")
css='''<style>
.stories{display:grid;gap:20px}
.story{background:var(--surface);border:1px solid var(--rule);border-left:4px solid var(--tyr);border-radius:6px;padding:18px;display:grid;gap:10px;min-width:0}
.story.has-img{grid-template-columns:200px minmax(0,1fr);column-gap:18px;align-items:start}
.story figure{margin:0;grid-row:1 / span 6}
.story figure img{width:200px;height:auto;max-height:260px;object-fit:contain;background:var(--bg);border-radius:4px;display:block}
.story figcaption{font-size:11px;color:var(--muted);margin-top:4px}
.story h3{font:700 20px/1.25 var(--display);margin:0}
.story .kicker{font:500 12px var(--mono);color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.story p{margin:0;max-width:68ch}
.story .src{font-size:13.5px;color:var(--muted)}
.story .counter{font-size:13.5px;border-top:1px solid var(--rule);padding-top:8px;color:var(--muted)}
.tag{display:inline-block;font:600 11px var(--mono);border-radius:99px;padding:2px 9px;background:var(--tyr-soft);color:var(--tyr)}
@media (max-width:620px){.story.has-img{grid-template-columns:1fr}.story figure img{width:100%;max-height:340px}.story figure{grid-row:auto}}
</style>'''
def img(url,cap,alt):
    return ('<figure><img src="%s" alt="%s" loading="lazy" referrerpolicy="no-referrer" '
            'onerror="var s=this.closest(\'.story\');this.closest(\'figure\').remove();if(s)s.classList.remove(\'has-img\')">'
            '<figcaption>%s</figcaption></figure>')%(url,alt,cap)
L='https://collections.louvre.fr/media/cache/medium/0000000021/'
def A(u,t): return '<a href="%s" rel="noopener">%s</a>'%(u,t)
LM=A('https://livres.louvre.fr/steles-puniques-carthage/essai/2/','Le Meaux, <i>Les stèles puniques de Carthage</i>, Louvre éditions, 2024')
stories=[
dict(id='dougga',fiches=['TN-0191'],
 img="'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/Dougga_Libyan-Punic_inscription_in_Gesenius%27s_1837_Scripturae_Linguaeque_Phoeniciae_Monumenta.jpg/960px-Dougga_Libyan-Punic_inscription_in_Gesenius%27s_1837_Scripturae_Linguaeque_Phoeniciae_Monumenta.jpg'|Relevé de l'inscription encore en place, publié par W. Gesenius en 1837, cinq ans avant son enlèvement (domaine public, Wikimedia Commons)|Relevé de l'inscription bilingue de Dougga",tag='Monument détruit',k='Dougga, 1842 · British Museum, Londres',t="L'inscription arrachée au mausolée de Dougga",
 e=["Le mausolée libyco-punique de Dougga portait une inscription bilingue, en punique et en libyque, qui a servi au déchiffrement de l'écriture libyque.",
    "En 1842, le consul général britannique Thomas Reade fait enlever le bloc inscrit par son agent Honegger. Le bloc est scié en deux pour être transporté, puis rejoint la collection personnelle de Reade à La Marsa. Le monument est laissé en ruine ; Louis Poinssot le reconstruit en 1908-1910 avec les blocs restés sur place.",
    "Les deux morceaux sont au British Museum depuis 1852 (n° 1852,0305.1-2). La collection Reade a été vendue en 1852, après la mort du consul."],
 d=["Ampleur de la destruction : « almost completely destroyed » et « monceau de ruines » selon Casajus (2022) ; « seriously damaged » selon Wikipedia, plus prudent.",
    "Comment le British Museum a acquis l'inscription, auprès de qui et pour quel prix : non établi. La notice du musée n'a pas pu être lue."],
 h=["Aucune source ouverte ne mentionne une autorisation du bey pour la dépose."],
 s=A('https://www.hesperis-tamuda.com/Downloads/2022/fascicule-2/11.pdf','D. Casajus, <i>Hespéris-Tamuda</i> LVII-2, 2022')+' · '+A('https://www.hesperis-tamuda.com/Downloads/2022/fascicule-2/12.pdf','H. Drissi, <i>Hespéris-Tamuda</i> LVII-2, 2022')+' · '+A('https://en.wikipedia.org/wiki/Libyco-Punic_Mausoleum_of_Dougga','Mausolée de Dougga (Wikipedia)'),
 c="Argument possible : un fragment arraché à un monument qui existe encore, sur un site inscrit au patrimoine mondial. Le British Museum Act de 1963 interdit la cession : la voie est politique, ou passe par le Comité intergouvernemental de l'UNESCO."),
dict(id='magenta',fiches=['TN-0010','TN-0016','TN-0017','TN-0024','TN-0025','TN-0026','TN-0027','TN-0028','TN-0029','TN-0030','TN-0031'],tag='Naufrage',k='Carthage, 1874-1876 · Louvre, Paris',t="Le Magenta : des stèles et une impératrice au fond de la rade de Toulon",
 img="L+'0000250561/0000942722_OG.JPG'|Statue de Sabine, Louvre. © Musée du Louvre, Dist. GrandPalaisRmn|Statue de l'impératrice Sabine",
 e=["De 1874 à 1876, l'Académie des inscriptions confie l'exploration de la Tunisie à Évariste Pricot de Sainte-Marie. Sa consigne posait une condition : que « les lois de la Régence de Tunis ne s'opposent pas à la sortie des antiquités ». Il obtient l'autorisation d'envoyer toutes les stèles qu'il trouve, et met aussi au jour une statue de l'impératrice Sabine.",
    "Chargées sur le cuirassé Magenta, plus de deux mille stèles et la statue coulent avec le navire dans la nuit du 30 au 31 octobre 1875, après un incendie en rade de Toulon. Une partie est repêchée dans les mois suivants. L'épave est retrouvée en 1994 ; la tête de Sabine remonte en 1995, et la statue est exposée au Louvre depuis 1997.",
    "Les stèles conservées sont aujourd'hui au Louvre, qui en compte 1 383 de Carthage, toutes provenances confondues."],
 d=["Les chiffres varient selon les sources : 2 080 ou 2 088 stèles à bord, environ 1 400 ou 1 500 repêchées en 1875-1876, de 115 à 140 lors des fouilles de 1994-1998.",
    "Ni le texte de l'autorisation ni son signataire n'ont été retrouvés."],
 h=["L'autorisation pourrait être liée à la chute du monopole que Muhammad Khaznadar exerçait sur les antiquités en 1873. Hypothèse de travail."],
 s=LM+' · '+A('https://archeologie.culture.gouv.fr/archeo-sous-marine/en/magenta-1875-var','ministère de la Culture, DRASSM')+' · '+A('https://archive.archaeology.org/9907/newsbriefs/stelae.html','<i>Archaeology</i>, 1999')+' · fiche TN-0010',
 c="À trouver : le texte de l'autorisation beylicale, probablement aux Archives diplomatiques de Nantes. Ces sorties sont antérieures au protectorat."),
dict(id='davis',fiches=['TN-0001','TN-0002','TN-0012','TN-0013','TN-0194','TN-0195','TN-0202','TN-0212','TN-0203','TN-0204','TN-0209','TN-0210','TN-0214'],tag='Fouille officielle',k='Carthage et Utique, 1856-1859 · British Museum, Londres',t="Nathan Davis et les mosaïques de Carthage",
 e=["Le Foreign Office britannique finance les fouilles de Nathan Davis à Carthage, en partie par rivalité avec la France. Davis obtient l'autorisation du bey grâce à ses liens avec la cour. Il dépose une série de mosaïques et les envoie à Londres.",
    "La Royal Navy les transporte : en 1857, un officier écrit que Davis a extrait « eight tons of tessellated pavement », chargés à bord du Curacao. Les caisses arrivent au British Museum en 1857, 1858 et 1860. Davis n'a pas seulement fouillé : il a aussi acheté des objets sur place.",
    "Des sculptures suivent le même chemin. Le catalogue de sculpture du British Museum (A. H. Smith, 1904) attribue aux fouilles de Davis, en 1857 et 1859, une tête d'Apollon, une tête de jeune femme dite « Nubienne » et un fragment de sarcophage. La grande statue cuirassée d'empereur (1,95 m) avait été « découverte par Sir Thomas Reade », le consul qui fit enlever l'inscription de Dougga, puis « obtenue » par Davis en 1857. Une tête de Vespasien, trouvée dans les fouilles de Reade en 1835-1836, a été achetée par le musée en 1850."],
 d=["Sa réputation de pilleur est jugée « often deservedly » méritée par un compte rendu savant de 2012, qui présente pourtant le livre de J. Freed (2011) comme une réévaluation de son travail."],
 h=["La nature de l'autorisation du bey (écrite ou orale, avec ou sans droit d'exporter) et les pertes lors de la dépose des mosaïques ne sont pas documentées dans les sources lues."],
 s=A('https://bmcr.brynmawr.edu/?p=38529','compte rendu de Freed, <i>BMCR</i> 2012')+' · '+A('https://rmg.co.uk/collections/objects/rmgc-object-154626','lettre de Fanshawe, Royal Museums Greenwich')+' · '+A('https://beta.nationalarchives.gov.uk/catalogue/id/C3983637','The National Archives, FO 102/62')+' · '+A('https://archive.org/details/catalogueofsculp03brit','A. H. Smith, <i>Catalogue of Sculpture</i>, British Museum, vol. III, 1904, n° 1549, 1773, 1890, 2048, 2331'),
 c="Piste : les dépêches de Davis au Foreign Office (FO 102) sont aux National Archives britanniques et peuvent contenir le texte de l'autorisation."),
dict(id='utique',fiches=['TN-0018','TN-0022','TN-0019','TN-0020','TN-0040','TN-0003','TN-0021'],tag='Provenance inexacte',k='Utique, 1881 · Louvre, Paris',t="Les fouilles d'Utique et les stèles venues d'ailleurs",
 e=["En 1881, Maurice d'Hérisson mène à Utique une fouille financée par une société privée ; les trouvailles étaient destinées à la vente. Exposées au Louvre en octobre 1881, elles sont finalement données à l'État, sous la pression.",
    "Philippe Berger montre alors, grâce à des estampages plus anciens, que des stèles présentées comme venant d'Utique avaient déjà été vues en 1869 au palais de La Manouba, dans la collection Khaznadar. Il écrit qu'il est « loin d'accuser » d'Hérisson d'imposture : il impute l'erreur aux vendeurs locaux."],
 d=["Date du don : 1882, 1884 ou 1885 selon les sources et les fiches du Louvre.",
    "Une annulation de la mission par Jules Ferry en avril 1881 est rapportée par la presse ; le secrétaire de la mission parle au contraire d'une mission officielle. Point non tranché."],
 h=["Des pièces de la collection Khaznadar, mise sous séquestre en 1873-1874, seraient passées par le marché de Tunis avant d'être présentées comme des trouvailles d'Utique."],
 s=LM+' · '+A('https://tpsalomonreinach.mom.fr/files/original/996fd7bd481b4f8714d5ceeaafae797f614e2e26.pdf','A. Tardieu, <i>Voyage archéologique en Italie et en Tunisie</i>, 1885')+' · '+A('https://collections.louvre.fr/en/ark:/53355/cl010303056','notice du Louvre Ma 1716'),
 c="Argument possible : l'origine déclarée de ces objets est fausse, de l'aveu même des savants de l'époque."),
dict(id='khaznadar',fiches=['TN-0150','TN-0148','TN-0149'],tag='Don contesté',k='Exposition universelle de Vienne, 1873 · Kunsthistorisches Museum, Vienne',t="Les dons du Khaznadar à l'empereur",
 e=["Trois objets du Kunsthistorisches Museum portent la mention « Khaznadar von Tunis; 1874 Geschenk ». Le Dionysos-Bacchus a été montré à l'Exposition universelle de Vienne en 1873, puis offert à l'empereur François-Joseph.",
    "Muhammad Khaznadar (1840-1929), fils du Premier ministre Mustapha Khaznadar, avait réuni une collection d'antiquités à La Manouba. Mustapha est limogé en octobre 1873 et poursuivi ; la collection est mise sous séquestre. Des stèles envoyées à Vienne en 1873 ne sont jamais revenues."],
 d=["La fiche du musée ne dit pas quel Khaznadar a donné. Il ne faut pas le confondre avec Mohammed Khaznadar (1810-1889), ministre sans lien de parenté.",
    "Si le don date bien de 1874, la collection était alors sous séquestre en Tunisie : son auteur pouvait-il encore en disposer ? Point non tranché."],
 h=["Les stèles restées à Vienne seraient au Kunsthistorisches Museum ou dans un autre musée viennois. À rechercher."],
 s=A('https://www.khm.at/kunstwerke/dionysos-bacchus-50644','notice du KHM, Dionysos-Bacchus')+' · '+LM+' · '+A('https://hauspublikationen.mak.at/viewer/fulltext/AC07463151/98/','catalogue de la section tunisienne, 1873 (MAK)'),
 c="Argument possible : un don fait avec des biens sous séquestre de l'État tunisien. C'est à établir dans les archives beylicales."),
dict(id='amour-vendangeur',fiches=['TN-0005'],tag='Ensemble coupé',k='Carthage, 1907 · Louvre, Paris',t="Une mosaïque partagée entre Paris et le Bardo",
 img="L+'0000277144/0000700241_OG.JPG'|Amour vendangeur, Louvre. © 2015 Musée du Louvre, Dist. GrandPalaisRmn / Jean-Luc Maby|Mosaïque de l'Amour vendangeur",
 e=["Découvert à Carthage en 1907, ce fragment représente un Amour vendangeur. Il entre au Louvre en 1908. Le reste du pavement est au musée du Bardo, à Tunis.",
    "Le Louvre cite comme anciens propriétaires le Service des Antiquités de la Régence de Tunis, G. Lemonnier, puis la collection du marchand Jacob Hirsch."],
 d=["La fiche parle d'un don sans nommer le donateur."],
 h=["Comment le Service des Antiquités a cédé la pièce (partage de fouille, vente ou sortie irrégulière) n'est pas documenté."],
 s=A('https://collections.louvre.fr/ark:/53355/cl010277144','notice du Louvre')+' · fiche TN-0005',
 c="Argument possible : réunir une œuvre coupée en deux. C'est la demande que les musées acceptent le plus facilement, par exemple sous forme de dépôt de longue durée."),
dict(id='amours-pecheurs',fiches=['TN-0006'],tag='Pièce majeure',k='Hadrumète (Sousse), 1882 · Louvre, Paris',t="Les Amours pêcheurs d'Hadrumète",
 img="L+'0000275819/0000595291_OG.JPG'|Mosaïque des Amours pêcheurs, Louvre. © Musée du Louvre, Dist. GrandPalaisRmn|Mosaïque des Amours pêcheurs",
 e=["Ce grand pavement, découvert à Sousse en 1882, au lendemain du protectorat, entre au Louvre en 1884 par un don de François Ernest Malaper. Il a été exposé au Louvre Abu Dhabi."],
 d=[],
 h=["La fonction de Malaper à Sousse et la façon dont il a obtenu la mosaïque sont inconnues."],
 s=A('https://collections.louvre.fr/ark:/53355/cl010275819','notice du Louvre')+' · fiche TN-0006',
 c="À établir : comment le donateur a obtenu la mosaïque."),
dict(id='mosquee-sabres',fiches=['TN-0061', 'TN-0062'],tag='Sortie non documentée',k='Kairouan · Louvre, Paris',t="Les objets de la mosquée des Sabres",
 e=["Le Louvre conserve un râtelier et un pseudo-sabre forgés par Sidi Amor Abada, mort en 1855, provenant de sa zaouïa de Kairouan, dite mosquée des Sabres. La notice indique : « mode d'acquisition inconnu », sans date d'entrée.",
    "Les autres œuvres du forgeron, épées géantes, ancres et coffres, sont toujours dans la zaouïa, devenue musée en 1982."],
 d=[],
 h=["Une prise lors de l'entrée des troupes françaises à Kairouan en 1881 est avancée par un marchand pour un objet comparable. Rien ne l'établit pour les pièces du Louvre."],
 s=A('https://collections.louvre.fr/ark:/53355/cl010317256','notice du Louvre AFI 533 a')+' · '+A('https://collections.louvre.fr/ark:/53355/cl010317257','AFI 533 b')+' · '+A('https://patrimoinedetunisie.com.tn/en/museums/the-sidi-amor-abada-museum-kairouan','musée Sidi Amor Abada'),
 c="Argument possible : des objets d'un ensemble encore en place, entrés au musée sans aucune trace."),
dict(id='corans',fiches=['TN-0049','TN-0050','TN-0052','TN-0053','TN-0054','TN-0055','TN-0057','TN-0058','TN-0059','TN-0056','TN-0097','TN-0098'],tag='Manuscrits dispersés',k='Kairouan · musées du monde entier',t="Les Corans de la Grande Mosquée de Kairouan",
 e=["Un registre de 1294 décrit les manuscrits de la Grande Mosquée de Kairouan, dont le Coran bleu, en sept volumes. Ses feuillets sont aujourd'hui dispersés : 67 à Raqqada, d'autres à Tunis, Toronto, Doha, Londres, Boston, Harvard et New York.",
    "Les feuillets connus au début du XXe siècle viennent presque tous du premier volume, et certains ont été achetés à Constantinople."],
 d=["Selon J. Bloom, une reliure persane du XVIe siècle montre que le premier volume avait quitté Kairouan pour l'Empire ottoman bien avant la colonisation. Pour E. Neumeier, le pli des feuillets signale un retrait « surreptitious », sans date."],
 h=["Des feuillets du Coran de la nourrice (vers 1020) et d'autres manuscrits auraient quitté Kairouan au XXe siècle. Les fiches des musées ne disent pas comment."],
 s=A('https://ejournals.bc.edu/index.php/elements/article/download/8938/8058/15139','E. Neumeier, <i>Elements</i>, 2006')+' · '+A('https://mavcor.yale.edu/sites/default/files/article_pdf/brockopp_jonathan.pdf','J. Brockopp, <i>MAVCOR Journal</i>, 2022')+' · '+A('https://www.metmuseum.org/art/collection/search/456074','Met, 2007.191'),
 c="Prudence : la date de sortie du Coran bleu n'est pas établie, et pourrait être antérieure à la colonisation."),
dict(id='tresor-carthage',fiches=['TN-0192', 'TN-0193'],tag='Trésor dispersé',k='Carthage · British Museum et Louvre',t="Le Trésor de Carthage",
 e=["Argenterie de l'Antiquité tardive trouvée sur la colline Saint-Louis à Carthage. L'essentiel a été acheté par Augustus Wollaston Franks et légué au British Museum en 1897 ; une petite partie est au Louvre."],
 d=[],
 h=["Le découvreur, la date de la découverte, le vendeur et la date de l'achat ne sont pas établis. Le catalogue de Dalton (1901) devrait les donner."],
 s=A('https://en.wikipedia.org/wiki/Carthage_Treasure','Trésor de Carthage (Wikipedia)')+' · '+A('https://artsandculture.google.com/asset/bowl-from-the-carthage-treasure/-gH-TAKTefaXVw','bol AF.3276, Google Arts &amp; Culture'),
 c="À rechercher : les registres d'acquisition de Franks."),
dict(id='vichy',fiches=[],tag='Discrimination',k='Tunisie, 1940-1943 · Journal officiel tunisien',t="Les lois antijuives de Vichy, prises au nom du bey",
 e=["Entre 1940 et 1942, l'administration française du protectorat applique en Tunisie la législation antijuive de Vichy, par des décrets pris au nom du bey et publiés au Journal officiel tunisien. Le statut du 30 novembre 1940, remplacé en mars 1942, écarte les Juifs des fonctions publiques et impose des quotas aux médecins, aux avocats, puis aux assureurs. En mai 1942, leurs achats de biens immobiliers et de fonds de commerce sont soumis à autorisation.",
    "Sous le protectorat, tout décret est rédigé au nom du bey régnant et n'entre en vigueur qu'avec le visa du résident général : cet en-tête ne dit rien de la position du souverain. Ahmed Bey signe ces textes sous la pression de Vichy, « sans choix réel » selon l'historien Robert Satloff. Les premiers administrateurs provisoires de biens juifs sont nommés le 25 octobre 1942 par les autorités du protectorat.",
    "Après le débarquement allemand de novembre 1942, c'est l'occupant qui impose les amendes (20 millions de francs en décembre, 3 millions en février), les exigences d'or et le travail forcé."],
 d=["Le résident général, l'amiral Estéva, est décrit comme ayant retardé ces mesures (Yad Vashem, USHMM) ; Satloff y voit un souci de contrôle colonial plutôt que de la sympathie.",
    "La commission française d'indemnisation (CIVS) estime qu'il n'y a eu en Tunisie ni pillage organisé ni aryanisation d'entreprises.",
    "Moncef Bey, monté sur le trône en juin 1942, a freiné l'application de la législation antijuive dans les limites que le protectorat imposait à son pouvoir (USHMM). Il a décoré une vingtaine de notables juifs (Yad Vashem). L'historien H. Kazdaghli note que des mesures se sont poursuivies sous son règne, le pouvoir réel restant aux autorités de Vichy."],
 h=["Aucune source consultée ne documente de saisie ni de vente d'objets de culte par l'administration française. Yad Vashem mentionne des synagogues cambriolées sous l'occupation allemande, sans liste."],
 s=A('https://encyclopedia.ushmm.org/content/fr/article/anti-jewish-legislation-in-north-africa','USHMM, législation antijuive en Afrique du Nord')+' · '+A('https://yadvashem.org/articles/general/the-jews-of-algeria-morocco-and-tunisia','Yad Vashem')+' · '+A('https://www.ushmm.org/m/pdfs/20061207-satloff-english-chapter-5.pdf','R. Satloff, <i>Among the Righteous</i>, ch. 5')+' · relevé des numéros du Journal officiel tunisien de 1940 à 1943',
 c="Ce que les sources permettent de dire : la puissance protectrice a fait promulguer des lois de discrimination au nom du souverain tunisien. Elles ne permettent pas d'affirmer une spoliation d'objets du patrimoine par l'administration française."),
dict(id='moncef-bey',fiches=[],tag='Destitution',k='Tunis, mai 1943 · Laghouat, Pau',t="La destitution et l'exil de Moncef Bey",
 e=["Le 13 mai 1943, au lendemain de la libération de Tunis, le général Juin, résident général par intérim, demande à Moncef Bey d'abdiquer. Le bey refuse ; le général Giraud le destitue par décret le 14 mai. On l'accuse d'avoir collaboré avec l'Axe.",
    "Il est envoyé à Laghouat, dans le Sahara algérien, où il abdique formellement le 8 juillet 1943, puis à Ténès, et enfin à Pau à partir d'octobre 1945. Il meurt à Pau le 1er septembre 1948, et il est enterré à Tunis, au cimetière du Jellaz.",
    "Les historiens consultés ne retiennent pas l'accusation de collaboration. L. J. Nagy écrit que le véritable motif était sa défense des intérêts nationaux, et que Juin l'a fait démissionner sous la pression des Européens. R. Satloff écrit que les Français l'ont déposé « for allegedly collaborating ».",
    "Selon l'historien M. W. Willis (<i>The Journal of North African Studies</i>, 2012), la décision de le déposer a précédé la cérémonie, faite sous la pression d'Estéva et des Allemands, où il avait remis des décorations à des officiers allemands et italiens ; cette cérémonie a servi ensuite de justification. Juin lui-même écrit dans ses <i>Mémoires</i> (1959) que son enquête n'a trouvé aucune collaboration en dehors de cette cérémonie."],
 d=["Satloff décrit aussi un « double jeu » pendant l'occupation : refus de l'appel de Roosevelt, mais de nombreux gestes de protection envers les Juifs.",
    "Son rôle de figure du mouvement national : Perkins le décrit comme devenu le point de ralliement de la nation ; Nagy écrit qu'il sympathisait avec le Destour. Aucune source lue ne dit qu'il fut le seul bey nationaliste."],
 h=["Les dates d'abdication, de Ténès et de Pau reposent pour l'instant sur une encyclopédie en ligne ; elles sont à recouper dans Mestiri (1988) et Khlifi (2006)."],
 s=A('https://www.tandfonline.com/doi/abs/10.1080/13629387.2012.685249','M. W. Willis, « Undermining self-determination: Robert Murphy and the Atlantic Charter in Tunisia, 1943 », <i>JNAS</i> 17-4, 2012')+' · '+A('https://ojs.bibl.u-szeged.hu/index.php/acthist/article/download/10261/10153/10618','L. J. Nagy, « La Tunisie sous l\'occupation allemande (1942-1943) », <i>Acta Historica</i> (Szeged)')+' · '+A('https://www.ushmm.org/m/pdfs/20061207-satloff-english-chapter-5.pdf','R. Satloff, <i>Among the Righteous</i>, 2006, ch. 5')+' · '+A('https://en.wikipedia.org/wiki/Moncef_Bey','Moncef Bey (Wikipedia)'),
 c="Ce que les sources permettent de dire : un souverain tunisien destitué et exilé par la France pour une collaboration que l'officier chargé de l'enquête dit lui-même n'avoir pas trouvée."),
dict(id='djellouli',fiches=[],tag='Vente suspendue',k='Paris, juin 2020 · collection privée',t="La vente de la collection Djellouli",
 e=["En juin 2020, la maison Coutau-Bégarie met en vente à Paris 114 objets ayant appartenu à la famille Djellouli, dont un Coran attribué à Moncef Bey. L'Institut national du patrimoine affirme qu'ils ont quitté la Tunisie sans autorisation, et l'ambassade intervient. La vente est suspendue."],
 d=["La maison de ventes conteste la sortie illégale."],
 h=[],
 s=A('https://www.theartnewspaper.com/2020/06/05/historic-tunisian-items-withdrawn-from-paris-auction-after-heritage-body-claims-works-left-country-illegally','<i>The Art Newspaper</i>, 5 juin 2020')+' · '+A('https://apollo-magazine.com/?p=954697','<i>Apollo</i>, 17 novembre 2020'),
 c="Leçon : une veille des ventes, partagée avec l'INP, permet d'agir avant l'adjudication."),
]
css=css.replace('</style>','''.objl{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:8px;margin-top:6px}
.obj{display:flex;gap:10px;align-items:center;border:1px solid var(--rule);border-radius:8px;padding:6px;text-decoration:none;color:var(--ink);background:var(--bg)}
.obj:hover{border-color:var(--tyr)}
.obj img{width:48px;height:48px;object-fit:cover;border-radius:4px;flex:none}
.obj b{display:block;font:500 13.5px/1.3 var(--body)}.obj small{display:block;color:var(--muted);font-size:12px;line-height:1.35;margin-top:2px}
.pr{margin:6px 0 0;padding-left:18px;font-size:14px}.pr small{color:var(--muted)}
.story h4{font:600 13px var(--mono);text-transform:uppercase;letter-spacing:.05em;margin:6px 0 0;color:var(--muted)}
.story ul{margin:0;padding-left:20px;max-width:68ch}.story li{margin:2px 0}
.levels{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;color:var(--muted);margin-top:8px}
</style>''')
out=[head,css,'<link rel="stylesheet" href="site.css">\n</head>\n<body>\n'+ENTETE+'<main class="wrap">\n<header>\n<h1>Récits de départ</h1>\n<p class="lede">Onze objets ou ensembles et la manière dont ils ont quitté la Tunisie (un monument démoli, un naufrage, des provenances inexactes, des œuvres coupées en deux), et deux histoires de la période 1940-1943. Chaque récit sépare ce qui est établi de ce qui reste discuté, et renvoie à ses sources.</p>\n<p class="levels"><span><b>Établi</b> : attesté par une source citée</span><span><b>Discuté</b> : sources en désaccord</span><span><b>Hypothèse</b> : à vérifier</span></p>\n</header>\n<section class="stories">']
import json
PRESSE=json.load(open('data/presse.json',encoding='utf-8'))
WIKI=json.load(open('docs/wikipedia.json',encoding='utf-8'))
import re as _re
FICHES={f['id']:f for f in json.load(open('docs/fiches.json',encoding='utf-8'))}
import html as _h
def objet(fid):
    f=FICHES.get(fid)
    if not f: return '<a class="obj" href="inventaire.html#%s"><span class="oi">%s</span></a>'%(fid,fid)
    im=('<img src="%s" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">'%_h.escape(f['url_image'])) if f.get('url_image') else ''
    return '<a class="obj" href="inventaire.html#%s">%s<span><b>%s</b><small>%s · %s</small></span></a>'%(fid,im,_h.escape(f['titre']),fid,_h.escape(f.get('institution','')))
for s in stories:
    s['presse']=[a for a in PRESSE if s['id'] in a['histoires']]
_T={L:{x['id']:x['t'] for x in json.load(open('data/histoires_%s.json'%L,encoding='utf-8'))} for L in ('ar','en')}
json.dump([{'id':s['id'],'titre':s['t'],'titre_ar':_T['ar'].get(s['id'],''),'titre_en':_T['en'].get(s['id'],''),'fiches':s['fiches']} for s in stories],open('docs/histoires.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
out[-1]=out[-1].replace('<section class="stories">','<div class="avec-sommaire"><nav class="sommaire" aria-label="Sommaire"><b>Les histoires</b><ol>'+''.join('<li><a href="#%s">%s</a></li>'%(s['id'],s['t']) for s in stories)+'</ol></nav><section class="stories">')
for s in stories:
    im=''
    if 'img' in s:
        u,cap,alt=s['img'].split('|'); im=img(eval(u),cap,alt)
    out.append('<article class="story%s" id="%s">%s'%(' has-img' if im else '', s['id'], im))
    out.append('<div class="kicker"><span class="tag">%s</span> %s</div><h3>%s</h3>'%(s['tag'],s['k'],s['t']))
    out.append('<div><h4>Établi</h4>'+''.join('<p>%s</p>'%p for p in s['e'])+'</div>')
    if s['d']: out.append('<div><h4>Discuté</h4><ul>'+''.join('<li>%s</li>'%x for x in s['d'])+'</ul></div>')
    if s['h']: out.append('<div><h4>Hypothèse</h4><ul>'+''.join('<li>%s</li>'%x for x in s['h'])+'</ul></div>')
    links=''
    if s['fiches']: links+='<div class="objs"><h4>Dans l\'inventaire</h4><div class="objl">'+''.join(objet(f) for f in s['fiches'])+'</div></div>'
    if s['presse']: links+='<div class="objs"><h4>On en parle</h4><ul class="pr">'+''.join('<li><a href="presse.html#%s">%s</a> <small>%s, %s</small></li>'%(a['id'],_h.escape(a['titre']),_h.escape(a['media']),a['date'][:4]) for a in s['presse'])+'</ul></div>'
    texte=' '.join([s['k'],s['t']]+s['e']+s['d']+s['h'])
    w=[x for x in WIKI if _re.search(x['motif'],texte,_re.I)][:8]
    if w: links+='<p class="src">Pour aller plus loin, sur Wikipédia : '+' · '.join('<a href="%s" target="_blank" rel="noopener">%s</a>%s'%(x['url'],_h.escape(x['terme']),' <small>(en)</small>' if x['langue']!='fr' else '') for x in w)+'</p>'
    out.append('<p class="src">Sources : %s</p>%s<p class="counter">%s</p></article>'%(s['s'],links,s['c']))
out.append('</section></div>\n<footer><p>Les images appartiennent aux musées et sont affichées depuis leur site, avec leur crédit. Les récits résument les sources citées. Pour signaler une erreur, <a href="contribuer.html">écrivez-nous</a> en indiquant l\'histoire et la source.</p></footer>\n</main></body></html>\n')
open('docs/histoires.html','w',encoding='utf-8').write('\n'.join(out))

# ---- Versions arabe et anglaise : docs/ar/histoires.html et docs/en/histoires.html
# Texte dans data/histoires_ar.json et data/histoires_en.json ; les sources, légendes d'images, titres d'objets et d'articles restent en français.
LIB={
 'ar':dict(titre='قصص الخروج · التراث التونسي في الخارج',h1='قصص الخروج',
  lede='إحدى عشرة قطعة أو مجموعة والطريقة التي غادرت بها تونس (معلم هُدم، سفينة غرقت، مصادر منشأ غير دقيقة، أعمال قُسمت إلى نصفين)، وقصّتان من فترة 1940-1943. كلّ قصة تفصل بين الثابت وما لا يزال محلّ نقاش، وتحيل إلى مصادرها.',
  levels='<span><b>ثابت</b>: يشهد عليه مصدر مذكور</span><span><b>محلّ نقاش</b>: مصادر متعارضة</span><span><b>فرضية</b>: تحتاج إلى تحقّق</span>',
  note='المصادر وعناوين القطع وأسماء المقالات بالفرنسية، كما وردت في أصلها.',
  sommaire='الفهرس',liste='القصص',e='ثابت',d='محلّ نقاش',h='فرضية',inv='في الجرد',presse='في الإعلام',wiki='للتعمّق، على ويكيبيديا: ',src='المصادر: ',
  pied='الصور ملك للمتاحف وتُعرض من مواقعها مع ذكر مصدرها. تلخّص القصص المصادر المذكورة. للإبلاغ عن خطأ، <a href="contribuer.html">راسلونا</a> مع ذكر القصة والمصدر.'),
 'en':dict(titre="How they left · Tunisian heritage abroad",h1='How they left',
  lede='Eleven objects or groups of objects and the way they left Tunisia (a demolished monument, a shipwreck, inaccurate provenances, works cut in two), and two stories from the 1940-1943 period. Each story separates what is established from what is still disputed, and links to its sources.',
  levels='<span><b>Established</b>: attested by a cited source</span><span><b>Disputed</b>: sources disagree</span><span><b>Hypothesis</b>: to be checked</span>',
  note='Sources, object titles and article titles are in French, as in the original.',
  sommaire='Contents',liste='The stories',e='Established',d='Disputed',h='Hypothesis',inv='In the inventory',presse='In the press',wiki='Further reading on Wikipedia: ',src='Sources: ',
  pied='Images belong to the museums and are displayed from their websites, with their credit. The stories summarise the cited sources. To report an error, <a href="contribuer.html">write to us</a>, naming the story and the source.'),
}
RTL="""<style>
body,h1,h2,h3,h4,.site .nom,.story .kicker,.tag,.sommaire b{font-family:"Noto Naskh Arabic","IBM Plex Sans",serif}
h1{line-height:1.35}main .story h4,main .story .kicker{text-transform:none;letter-spacing:0;font-size:14px;font-family:"Noto Naskh Arabic","IBM Plex Sans",serif}
.story ul,.pr{padding-left:0;padding-right:20px}
.sommaire{border-left:0;border-right:2px solid var(--rule);padding-left:0;padding-right:14px}
[lang="fr"]{font-family:var(--body)}
@media (max-width:760px){.langs{right:auto;left:16px}.site .nom{padding-right:0;padding-left:150px}}
</style>"""
def fr(x,tag='span'): return '<%s lang="fr" dir="ltr">%s</%s>'%(tag,x,tag)
def objet_tr(fid):
    return objet(fid).replace('<span><b>','<span lang="fr" dir="ltr"><b>',1)
for LG,lb in LIB.items():
    TR={x['id']:x for x in json.load(open('data/histoires_%s.json'%LG,encoding='utf-8'))}
    manque=[s['id'] for s in stories if s['id'] not in TR]
    if manque: raise SystemExit('Traduction (%s) manquante : %s'%(LG,', '.join(manque)))
    hd=head.replace('<html lang="fr">','<html lang="%s"%s>'%(LG,' dir="rtl"' if LG=='ar' else ''))
    hd=hd.replace("<title>Récits de départ · Patrimoine tunisien à l'étranger</title>",'<title>%s</title>'%lb['titre'])
    assert lb['titre'] in hd
    c=css.replace('border-left:4px solid var(--tyr)','border-right:4px solid var(--tyr)') if LG=='ar' else css
    o=[hd,c,'<link rel="stylesheet" href="../site.css">\n'+(RTL+'\n' if LG=='ar' else '')+'</head>\n<body>\n<div class="tess"></div>\n'+entete(LG,'histoires.html')+'\n<main class="wrap">\n<header>\n<h1>%s</h1>\n<p class="lede">%s</p>\n<p class="levels">%s</p>\n<p class="levels">%s</p>\n</header>\n'%(lb['h1'],lb['lede'],lb['levels'],lb['note'])
     +'<div class="avec-sommaire"><nav class="sommaire" aria-label="%s"><b>%s</b><ol>'%(lb['sommaire'],lb['liste'])+''.join('<li><a href="#%s">%s</a></li>'%(s['id'],TR[s['id']]['t']) for s in stories)+'</ol></nav><section class="stories">']
    for s in stories:
        a=TR[s['id']]; im=''
        if 'img' in s:
            u,cap,alt=s['img'].split('|'); im=img(eval(u),fr(cap),alt).replace('<figure>','<figure lang="fr">',1)
        o.append('<article class="story%s" id="%s">%s'%(' has-img' if im else '',s['id'],im))
        o.append('<div class="kicker"><span class="tag">%s</span> %s</div><h3>%s</h3>'%(a['tag'],a['k'],a['t']))
        o.append('<div><h4>%s</h4>'%lb['e']+''.join('<p>%s</p>'%p for p in a['e'])+'</div>')
        if a['d']: o.append('<div><h4>%s</h4><ul>'%lb['d']+''.join('<li>%s</li>'%x for x in a['d'])+'</ul></div>')
        if a['h']: o.append('<div><h4>%s</h4><ul>'%lb['h']+''.join('<li>%s</li>'%x for x in a['h'])+'</ul></div>')
        links=''
        if s['fiches']: links+='<div class="objs"><h4>%s</h4><div class="objl">'%lb['inv']+''.join(objet_tr(f) for f in s['fiches'])+'</div></div>'
        if s['presse']: links+='<div class="objs"><h4>%s</h4><ul class="pr">'%lb['presse']+''.join('<li lang="fr" dir="ltr"><a href="presse.html#%s">%s</a> <small>%s, %s</small></li>'%(p['id'],_h.escape(p['titre']),_h.escape(p['media']),p['date'][:4]) for p in s['presse'])+'</ul></div>'
        texte=' '.join([s['k'],s['t']]+s['e']+s['d']+s['h'])
        w=[x for x in WIKI if _re.search(x['motif'],texte,_re.I)][:8]
        if w: links+='<p class="src">%s'%lb['wiki']+' · '.join('<a href="%s" target="_blank" rel="noopener" lang="%s">%s</a>'%(x['url'],x['langue'],_h.escape(x['terme'])) for x in w)+'</p>'
        o.append('<p class="src">%s%s</p>%s<p class="counter">%s</p></article>'%(lb['src'],fr(s['s']),links,a['c']))
    o.append('</section></div>\n<footer><p>%s</p></footer>\n</main></body></html>\n'%lb['pied'])
    os.makedirs('docs/'+LG,exist_ok=True)
    open('docs/%s/histoires.html'%LG,'w',encoding='utf-8').write('\n'.join(o))

# Tient à jour la liste des termes à traduire (docs/termes.json)
import subprocess as _sp, sys as _sys, os as _os
_sp.run([_sys.executable, "-I", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "termes.py")], check=True)
# En-têtes communs (partage, icône, polices, versions linguistiques) et sitemap
_sp.run([_sys.executable, "-I", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "entetes.py")], check=True)
