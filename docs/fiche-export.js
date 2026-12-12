// Dossiers de restitution : fiche imprimable (ou PDF) par objet et export CSV de la sélection.
// Fonctionne à côté du script de la page inventaire sans le modifier :
// - chaque fiche (élément d'id TN-xxxx : la carte .card, ou en vue liste un details qui contient la .card)
//   reçoit un bouton « Imprimer / PDF » ;
// - l'export prend window.inventaireSelection() si la page la fournit (toutes les fiches filtrées),
//   sinon les cartes affichées.
(function(){
  const liste=document.getElementById("list");if(!liste)return;
  // Boutons et messages dans la langue de la page (docs/ar/, docs/en/) ; la fiche imprimée reste en français, langue des notices.
  const L={fr:{grp:"Préparer un dossier",csv:"Exporter la sélection (CSV)",imp:"Imprimer les fiches affichées",vide:"Aucune fiche à exporter.",ok:n=>`${n} fiche${n>1?"s":""} exportée${n>1?"s":""}.`,err:"L'export a échoué. Rechargez la page.",pdf:"Imprimer / PDF",pdfl:id=>"Imprimer la fiche "+id+" ou l'enregistrer en PDF"},
    en:{grp:"Prepare a file",csv:"Export the selection (CSV)",imp:"Print the records shown",vide:"No records to export.",ok:n=>`${n} record${n>1?"s":""} exported.`,err:"The export failed. Please reload the page.",pdf:"Print / PDF",pdfl:id=>"Print record "+id+" or save it as a PDF"},
    ar:{grp:"إعداد ملفّ",csv:"تصدير الاختيار (CSV)",imp:"طباعة البطاقات المعروضة",vide:"لا توجد بطاقة للتصدير.",ok:n=>`صُدّرت ${n} بطاقة.`,err:"فشل التصدير. أعد تحميل الصفحة.",pdf:"طباعة / PDF",pdfl:id=>"طباعة البطاقة "+id+" أو حفظها بصيغة PDF"}}[document.documentElement.lang]||null;
  const T=L||{};const tr=(k,fr)=>T[k]||fr;
  // fiches.json est à la racine du site, à côté de ce script (les pages traduites sont dans ar/ et en/)
  const JSON_FICHES=new URL("fiches.json",document.currentScript?document.currentScript.src:location.href).href;
  let FICHES=null;
  const charger=()=>FICHES?Promise.resolve(FICHES):fetch(JSON_FICHES).then(r=>r.json()).then(d=>(FICHES=d));

  // Niveaux de preuve, repris de la page « Nos sources »
  const PREUVE={A:"origine tunisienne et mode de sortie attestés par la notice du musée ou une archive",
    B:"origine attestée ; mode de sortie déduit d'un ouvrage ou d'un rapport de fouille, ou lieu marqué « ? » par le musée",
    C:"origine probable, à confirmer",D:"signalement non vérifié (presse, forum)"};
  const VALEUR={3:"majeure",2:"importante",1:"courante"};
  const COLONNES=["id","titre","type","epoque","datation","description","site_origine","coord_origine","institution","ville_pays","coord_actuelle","num_inventaire","expose","periode_sortie","date_sortie","mode_sortie","acteurs","historique","valeur_patrimoniale","valeur_historique","statut","valeur_monetaire","type_valeur","url_image","licence_image","url_fiche","bibliographie","fiabilite","demande_restitution","note"];
  const pageFiche=id=>location.origin+location.pathname+"#"+id;
  const aujourdhui=()=>new Date().toLocaleDateString("fr-FR",{day:"numeric",month:"long",year:"numeric"});
  const el=(tag,cls,txt)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e};

  // ---- Barre d'outils au-dessus de la liste
  const barre=el("div","outils-dossier");barre.setAttribute("role","group");barre.setAttribute("aria-label",tr("grp","Préparer un dossier"));
  const bCsv=el("button","btn-dossier",tr("csv","Exporter la sélection (CSV)"));bCsv.type="button";
  const bImp=el("button","btn-dossier",tr("imp","Imprimer les fiches affichées"));bImp.type="button";
  const info=el("span","outils-info");info.setAttribute("aria-live","polite");
  barre.append(bCsv,bImp,info);liste.parentNode.insertBefore(barre,liste);

  const SEL='[id^="TN-"]';
  const carteDe=h=>h.matches(".card")?h:h.querySelector(".card")||h;
  function idsAffiches(){return [...liste.querySelectorAll(SEL)].map(c=>c.id)}
  function selection(){
    if(typeof window.inventaireSelection==="function"){try{const s=window.inventaireSelection();if(Array.isArray(s))return Promise.resolve(s)}catch(e){}}
    return charger().then(d=>{const m=new Map(d.map(r=>[r.id,r]));return idsAffiches().map(id=>m.get(id)).filter(Boolean)});
  }
  function cellule(v){
    if(v==null)v="";v=String(v);
    if(/^[=+@\t\r]/.test(v))v="'"+v; // empêche l'exécution de formules dans un tableur
    return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v;
  }
  function exporter(){
    bCsv.disabled=true;
    selection().then(rows=>{
      if(!rows.length){info.textContent=tr("vide","Aucune fiche à exporter.");return}
      const cols=COLONNES.concat(["page_fiche"]);
      const lignes=[cols.join(",")].concat(rows.map(r=>cols.map(c=>cellule(c==="page_fiche"?pageFiche(r.id):r[c])).join(",")));
      const blob=new Blob(["﻿"+lignes.join("\r\n")+"\r\n"],{type:"text/csv;charset=utf-8"});
      const a=el("a");a.href=URL.createObjectURL(blob);
      a.download=`patrimoine-tunisien_${new Date().toISOString().slice(0,10)}_${rows.length}-fiches.csv`;
      document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000);
      info.textContent=T.ok?T.ok(rows.length):`${rows.length} fiche${rows.length>1?"s":""} exportée${rows.length>1?"s":""}.`;
    }).catch(()=>{info.textContent=tr("err","L'export a échoué. Rechargez la page.")}).finally(()=>{bCsv.disabled=false});
  }
  bCsv.addEventListener("click",exporter);

  // ---- Impression
  const titreDoc=document.title;
  let fermes=[];
  function imprimer(h){
    document.querySelectorAll(".a-imprimer").forEach(c=>c.classList.remove("a-imprimer"));
    // en vue liste, les fiches sont repliées : on les ouvre le temps de l'impression
    fermes=[...liste.querySelectorAll("details"+SEL)].filter(d=>!d.open&&(!h||d===h));fermes.forEach(d=>d.open=true);
    if(h){document.body.classList.add("impr-une");h.classList.add("a-imprimer");
      const t=carteDe(h).querySelector("h3");document.title=h.id+" – "+(t?t.textContent:"fiche");}
    document.querySelectorAll(".impr-date").forEach(s=>s.textContent=aujourdhui());
    window.print();
  }
  addEventListener("afterprint",()=>{document.body.classList.remove("impr-une");document.querySelectorAll(".a-imprimer").forEach(c=>c.classList.remove("a-imprimer"));document.title=titreDoc;fermes.forEach(d=>d.open=false);fermes=[]});
  bImp.addEventListener("click",()=>imprimer(null));

  // ---- Enrichissement des cartes (visible seulement à l'impression, sauf le bouton)
  function enrichir(h){
    const carte=carteDe(h);
    if(carte.dataset.dossier)return;carte.dataset.dossier="1";
    const id=h.id;const r=FICHES&&FICHES.find(x=>x.id===id);
    const corps=carte.querySelector(".body")||carte;
    const tete=el("div","impr-entete");
    tete.append(el("span",null,"Patrimoine tunisien à l'étranger · inventaire sourcé"),el("span",null,"Fiche "+id+" · imprimée le "));
    tete.lastChild.appendChild(el("span","impr-date",aujourdhui()));
    carte.insertBefore(tete,carte.firstChild);
    if(r){
      const niv=String(r.fiabilite||"").toUpperCase();
      const p=el("p","impr-preuve");
      p.append(el("b",null,"Niveau de preuve "+(niv||"non attribué")),document.createTextNode(PREUVE[niv]?" : "+PREUVE[niv]+".":"."));
      if(VALEUR[r.valeur_patrimoniale])p.append(document.createTextNode(" Valeur patrimoniale "+VALEUR[r.valeur_patrimoniale]+"."));
      corps.insertBefore(p,corps.children[1]||null);
      const src=el("div","impr-sources");src.appendChild(el("b",null,"Sources"));
      const ul=el("ul");
      const ajout=(lib,val)=>{if(!val)return;const li=el("li");li.append(el("span",null,lib+" : "),document.createTextNode(val));ul.appendChild(li)};
      ajout("Notice du musée",r.url_fiche);
      if(r.url&&r.url!==r.url_fiche)ajout("Source du relevé",r.url);
      ajout("Ouvrages",r.bibliographie);
      ajout("Numéro d'inventaire",r.num_inventaire&&(r.institution+", "+r.num_inventaire));
      ajout("Image",r.url_image&&((r.licence_image||r.institution)+" — "+r.url_image));
      ajout("Fiche en ligne",pageFiche(id));
      src.appendChild(ul);corps.appendChild(src);
    }
    const liens=carte.querySelector(".links")||corps;
    const b=el("button","btn-impr",tr("pdf","Imprimer / PDF"));b.type="button";
    b.setAttribute("aria-label",T.pdfl?T.pdfl(id):"Imprimer la fiche "+id+" ou l'enregistrer en PDF");
    b.addEventListener("click",()=>imprimer(h));
    liens.appendChild(b);
  }
  const tout=()=>liste.querySelectorAll(SEL).forEach(enrichir);
  charger().then(tout).catch(tout);
  new MutationObserver(()=>{if(FICHES)tout()}).observe(liste,{childList:true,subtree:true});
})();
