// Sommaire latéral généré à partir des titres h2 (pages de texte, grand écran seulement).
(function(){
  const m=document.querySelector('main[data-sommaire]');if(!m)return;
  const hs=[...m.querySelectorAll('h2')];if(hs.length<3)return;
  const slug=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,50);
  hs.forEach((h,i)=>{if(!h.id)h.id=slug(h.textContent)||'s'+(i+1)});
  const L={fr:['Sommaire','Sur cette page'],ar:['الفهرس','في هذه الصفحة'],en:['Contents','On this page']}[document.documentElement.lang]||['Sommaire','Sur cette page'];
  const first=m.querySelector('h1');const debut=first?first.closest('header')||first:null;
  const box=document.createElement('div');box.className='avec-sommaire';
  const nav=document.createElement('nav');nav.className='sommaire';nav.setAttribute('aria-label',L[0]);
  nav.innerHTML='<b>'+L[1]+'</b><ol>'+hs.map(h=>`<li><a href="#${h.id}">${h.textContent.replace(/[<>&]/g,'')}</a></li>`).join('')+'</ol>';
  const col=document.createElement('div');col.style.minWidth='0';col.style.display='grid';col.style.gap='28px';
  const kids=[...m.children].filter(k=>k!==debut&&k.tagName!=='FOOTER'&&!(debut&&debut.contains(k)));
  const foot=m.querySelector(':scope>footer');
  kids.forEach(k=>col.appendChild(k));box.append(nav,col);
  foot?m.insertBefore(box,foot):m.appendChild(box);
})();
