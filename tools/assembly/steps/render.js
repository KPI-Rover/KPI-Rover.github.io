// Рендерить ілюстрації кроків збірки (PNG) у headless Chromium.
//
// Запуск (з www/):
//   node tools/assembly/steps/render.js tools/assembly/steps/steps_rpi.json <parts_rpi.json> static/img/assembly/rpi
// parts_*.json робить extract_parts.py. Потрібен пакет playwright (npm i -g playwright або локально).
// Потім зменшити PNG до 16 відтінків сірого (у ~3 рази менші):
//   python3 -c "from PIL import Image;import glob;[Image.open(f).convert('L').quantize(16).save(f,optimize=True) for f in glob.glob('static/img/assembly/rpi/*.png')]"
const fs = require('fs');
const path = require('path');
const {chromium} = require('playwright');

(async () => {
  const [specPath, partsPath, outDir, only] = process.argv.slice(2);
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  const parts = JSON.parse(fs.readFileSync(partsPath, 'utf8'));
  const here = __dirname;
  const three = path.join(here, '..', '..', '..', 'node_modules', 'three');
  fs.mkdirSync(outDir, {recursive: true});

  const browser = await chromium.launch({
    args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'],
  });
  const page = await browser.newPage();
  page.on('console', (m) => { if (m.type() === 'error') console.error('page:', m.text()); });
  page.on('pageerror', (e) => console.error('page error:', e.message));
  await page.route('http://steps.local/**', (route) => {
    const p = new URL(route.request().url()).pathname;
    const file = p.startsWith('/three/') ? path.join(three, p.slice(7)) : path.join(here, p);
    const type = file.endsWith('.js') ? 'text/javascript' : 'text/html';
    route.fulfill({body: fs.readFileSync(file), contentType: type});
  });
  await page.goto('http://steps.local/render.html');
  await page.waitForFunction(() => window.ready === true);
  for (const step of spec.steps) {
    if (only && step.id !== only) continue;
    const t = Date.now();
    const url = await page.evaluate(([p, s, st]) => window.renderStep(p, s, st), [parts, spec, step]);
    const file = path.join(outDir, `${step.id}.png`);
    fs.writeFileSync(file, Buffer.from(url.split(',')[1], 'base64'));
    console.log(file, `${((Date.now() - t) / 1000).toFixed(1)} s`);
  }
  await browser.close();
})();
