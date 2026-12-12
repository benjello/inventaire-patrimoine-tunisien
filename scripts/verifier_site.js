// Vérifie les pages du site (français, arabe, anglais) : erreurs JavaScript, nombre d'éléments, débordement horizontal à 390 px.
// Usage : (cd docs && python3 -m http.server 8765 &) ; node scripts/verifier_site.js
const {chromium} = require('playwright');
const base = [
  ['index.html', '.pc, .chrono li'], ['inventaire.html', '.card'], ['carte.html', '.objets li, #monde .pt'], ['histoires.html', '.story'], ['textes.html', 'h2'],
  ['methode.html', 'h2'], ['contribuer.html', '.todo li, .mission, .termes li'], ['presse.html', '.art'],
];
// Chaque page existe aussi en arabe (docs/ar/) et en anglais (docs/en/), générées par scripts/traduire.py et scripts/histoires.py.
const pages = [...base, ...['ar', 'en'].flatMap(l => base.map(([u, sel]) => [l + '/' + u, sel]))];
// Texte visible interdit sur le site public : chemins internes du dépôt et jargon de travail.
const INTERDIT = /\b(data\/brut|scripts\/|prive\/|AGENTS\.md|CLAUDE\.md|JOURNAL\.md|BACKLOG\.md|\.py\b|tableur du projet|lot de recherche)/;
(async () => {
  const fs = require('fs'), path = require('path'), R = path.join(__dirname, '..');
  let ok = true;
  // Les pages lisent docs/fiches.json : il doit être identique à data/fiches.json (sinon lancer scripts/fusion.py).
  const a = fs.readFileSync(path.join(R, 'data/fiches.json')), d = fs.readFileSync(path.join(R, 'docs/fiches.json'));
  if (!a.equals(d)) { ok = false; console.log('ÉCHEC docs/fiches.json diffère de data/fiches.json'); } else console.log('ok    docs/fiches.json à jour');
  const ta = JSON.parse(fs.readFileSync(path.join(R, 'traduction/termes.json'))), td = JSON.parse(fs.readFileSync(path.join(R, 'docs/termes.json')));
  if (JSON.stringify(ta) !== JSON.stringify(td)) { ok = false; console.log('ÉCHEC docs/termes.json diffère de traduction/termes.json (lancer scripts/termes.py)'); } else console.log('ok    docs/termes.json à jour');
  const la = fs.readFileSync(path.join(R, 'data/lieux.json')), ld = fs.readFileSync(path.join(R, 'docs/lieux.json'));
  if (!la.equals(ld)) { ok = false; console.log('ÉCHEC docs/lieux.json diffère de data/lieux.json (lancer scripts/lieux.py)'); } else console.log('ok    docs/lieux.json à jour');
  const b = await chromium.launch();
  for (const [u, sel] of pages) {
    for (const w of [390, 1280]) {
      const p = await b.newPage({viewport: {width: w, height: 900}}); const errs = [];
      p.on('pageerror', e => errs.push(e.message));
      await p.goto('http://localhost:8765/' + u, {waitUntil: 'networkidle'}).catch(e => errs.push(String(e)));
      const n = await p.$$eval(sel, x => x.length).catch(() => 0);
      const sw = await p.evaluate(() => document.documentElement.scrollWidth);
      const txt = await p.evaluate(() => document.body.innerText); const m = txt.match(INTERDIT); if (m) errs.push('mention interne : « ' + m[0] + ' »');
      // En-tête commun (scripts/entetes.py) : aperçu de partage, icône, polices servies par le site, lien d'évitement
      const ent = await p.evaluate(() => [!!document.querySelector('meta[property="og:image"]') || 'og:image', !!document.querySelector('meta[name="description"]') || 'description',
        !!document.querySelector('link[rel="icon"]') || 'icône', !document.querySelector('link[href*="fonts.googleapis"]') || 'polices Google',
        !!document.querySelector('a.aller[href="#contenu"]') && !!document.getElementById('contenu') || 'lien d\'évitement',
        document.fonts.check('16px "IBM Plex Sans"') || 'police IBM Plex Sans non chargée'].filter(x => x !== true));
      if (ent.length) errs.push('en-tête : ' + ent.join(', '));
      const bad = errs.length || !n || sw > w;
      if (bad) ok = false;
      console.log(`${bad ? 'ÉCHEC' : 'ok   '} ${u} @${w}px : ${n} × ${sel}, largeur ${sw}${errs.length ? ', erreurs : ' + errs.join(' | ') : ''}`);
      await p.close();
    }
  }
  await b.close(); process.exit(ok ? 0 : 1);
})();
