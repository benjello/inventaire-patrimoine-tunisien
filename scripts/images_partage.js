// Produit les images de partage et les icônes du site à partir de docs/favicon.svg et des polices du site.
// Usage : (cd docs && python3 -m http.server 8765 &) ; node scripts/images_partage.js
// Écrit docs/apercu.png et docs/apercu-ar.png (1200 × 630, aperçu sur les réseaux), docs/favicon-32.png, docs/apple-touch-icon.png.
const {chromium} = require('playwright');
const path = require('path'), D = path.join(__dirname, '..', 'docs');
const H = 'http://localhost:8765/';
const carte = (ar) => `<!doctype html><html lang="${ar ? 'ar' : 'fr'}" dir="${ar ? 'rtl' : 'ltr'}"><head><meta charset="utf-8">
<link rel="stylesheet" href="${H}polices/polices.css"><link rel="stylesheet" href="${H}polices/polices-ar.css"><style>
body{margin:0;width:1200px;height:630px;background:#faf7f2;color:#1f1a17;font-family:${ar ? '"Noto Naskh Arabic",' : ''}"IBM Plex Sans",sans-serif;display:grid;grid-template-rows:16px 1fr;overflow:hidden}
.tess{background:repeating-linear-gradient(90deg,#6b1f4f 0 20px,transparent 20px 24px,#c9a46a 24px 44px,transparent 44px 48px)}
.in{padding:70px 90px;display:grid;align-content:space-between}
h1{font:700 ${ar ? '78px/1.4 "Noto Naskh Arabic"' : '84px/1.05 Spectral'},serif;margin:0;color:#6b1f4f;max-width:${ar ? '1000px' : '900px'}}
p{font-size:${ar ? '34px' : '32px'};line-height:1.45;margin:22px 0 0;color:#6d645c;max-width:960px}
.pied{display:flex;align-items:center;gap:20px;font-size:26px;color:#6d645c}.pied img{width:64px;height:64px}
</style></head><body><div class="tess"></div><div class="in"><div>
<h1>${ar ? 'التراث التونسي في الخارج' : 'Patrimoine tunisien à l’étranger'}</h1>
<p>${ar ? 'جرد موثّق بالمصادر للممتلكات الثقافية التي خرجت من تونس وتحتفظ بها متاحف أجنبية.' : 'Inventaire sourcé des biens culturels sortis de Tunisie et conservés dans les musées étrangers.'}</p></div>
<div class="pied"><img src="${H}favicon.svg" alt=""><span>${ar ? 'كلّ بطاقة تحيل إلى مصدرها' : 'Chaque fiche renvoie à sa source'}</span></div></div></body></html>`;
(async () => {
  const b = await chromium.launch();
  for (const ar of [false, true]) {
    const p = await b.newPage({viewport: {width: 1200, height: 630}});
    await p.route(H + 'carte.html', r => r.fulfill({contentType: 'text/html; charset=utf-8', body: carte(ar)}));
    await p.goto(H + 'carte.html', {waitUntil: 'networkidle'}); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path: path.join(D, ar ? 'apercu-ar.png' : 'apercu.png')}); await p.close();
  }
  for (const [n, f] of [[32, 'favicon-32.png'], [180, 'apple-touch-icon.png']]) {
    const p = await b.newPage({viewport: {width: n, height: n}});
    await p.setContent(`<style>body{margin:0}img{width:${n}px;height:${n}px;display:block}</style><img src="${H}favicon.svg">`, {waitUntil: 'networkidle'});
    await p.screenshot({path: path.join(D, f), omitBackground: true}); await p.close();
  }
  await b.close(); console.log('images écrites');
})();
