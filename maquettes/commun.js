// Données communes aux maquettes : chargées depuis ../docs/fiches.json
async function charger(){const r=await fetch('../docs/fiches.json');return r.json();}
function stats(d){
  const villes=new Set(d.map(f=>f.ville_pays)), inst=new Set(d.map(f=>f.institution));
  const pays=new Set(d.map(f=>(f.ville_pays||'').split(',').pop().trim()));
  return {n:d.length, inst:inst.size, pays:pays.size, villes:villes.size};
}
function phares(d,k=6){return d.filter(f=>String(f.valeur_patrimoniale)==='3'&&f.url_image).slice(0,k);}
function img(f,cls=''){return `<img class="${cls}" src="${f.url_image}" alt="${(f.titre||'').replace(/"/g,'&quot;')}" loading="lazy" referrerpolicy="no-referrer" onerror="this.replaceWith(Object.assign(document.createElement('div'),{className:'ph ${cls}',textContent:'Image du musée'}))">`;}
