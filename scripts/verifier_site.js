// Vérifie les pages du site : erreurs JavaScript, nombre d'éléments, débordement horizontal à 390 px.
// Usage : (cd docs && python3 -m http.server 8765 &) ; node scripts/verifier_site.js
const {chromium} = require('playwright');
const pages = [
  ['index.html', '.card, article'], ['histoires.html', '.story'], ['textes.html', 'h2'],
  ['methode.html', 'h2'], ['maquettes/a-editorial.html', 'body'], ['maquettes/b-carte.html', 'svg'],
  ['maquettes/c-registre.html', 'body'],
];
(async () => {
  const b = await chromium.launch(); let ok = true;
  for (const [u, sel] of pages) {
    for (const w of [390, 1280]) {
      const p = await b.newPage({viewport: {width: w, height: 900}}); const errs = [];
      p.on('pageerror', e => errs.push(e.message));
      await p.goto('http://localhost:8765/' + u, {waitUntil: 'networkidle'}).catch(e => errs.push(String(e)));
      const n = await p.$$eval(sel, x => x.length).catch(() => 0);
      const sw = await p.evaluate(() => document.documentElement.scrollWidth);
      const bad = errs.length || !n || sw > w;
      if (bad) ok = false;
      console.log(`${bad ? 'ÉCHEC' : 'ok   '} ${u} @${w}px : ${n} × ${sel}, largeur ${sw}${errs.length ? ', erreurs : ' + errs.join(' | ') : ''}`);
      await p.close();
    }
  }
  await b.close(); process.exit(ok ? 0 : 1);
})();
