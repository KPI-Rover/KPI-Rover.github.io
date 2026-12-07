#!/usr/bin/env python3
"""Рендерить ілюстрації кроків (PNG) через headless Chrome без Playwright — запасний варіант до render.js.

Збирає в тимчасовій теці render.html + three + дані кроків, відкриває сторінку в Chrome з
--dump-dom і забирає PNG (data URL), які сторінка виводить у <pre id="OUT">.

Запуск (з www/):
  CHROME=/шлях/до/chrome python3 tools/assembly/steps/render_chrome.py \\
      tools/assembly/steps/steps_battery.json parts_battery.json static/img/assembly/battery [stepId]
CHROME — Chrome/Chromium (у WSL можна chrome.exe з Windows; тоді TMP має бути на диску Windows,
наприклад TMP=/mnt/c/Users/<user>/AppData/Local/Temp). Потрібні numpy і Pillow (для зменшення PNG).
"""
import base64
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
THREE = os.path.join(HERE, '..', '..', '..', 'node_modules', 'three', 'build')

RUNNER = '''<script src="data.js"></script>
<script type="module">
await new Promise((r) => { const f = () => (window.ready ? r() : setTimeout(f, 20)); f(); });
const out = {};
for (const st of SPEC.steps) {
  if (ONLY && st.id !== ONLY) continue;
  out[st.id] = await window.renderStep(PARTS, SPEC, st);
}
const pre = document.createElement('pre'); pre.id = 'OUT'; pre.textContent = JSON.stringify(out);
document.body.appendChild(pre);
</script>
'''


def win_path(p):
    m = re.match(r'^/mnt/([a-z])/(.*)$', p)
    return f'{m.group(1).upper()}:/{m.group(2)}' if m else p


def main():
    spec_path, parts_path, out_dir = sys.argv[1:4]
    only = sys.argv[4] if len(sys.argv) > 4 else ''
    chrome = os.environ.get('CHROME', 'chromium')
    tmp = tempfile.mkdtemp(prefix='kpi-steps-')
    try:
        os.makedirs(os.path.join(tmp, 'three', 'build'))
        shutil.copy(os.path.join(THREE, 'three.module.js'), os.path.join(tmp, 'three', 'build'))
        page = open(os.path.join(HERE, 'render.html'), encoding='utf-8').read()
        page = page.replace('</body>', RUNNER + '</body>')
        open(os.path.join(tmp, 'run.html'), 'w', encoding='utf-8').write(page)
        with open(os.path.join(tmp, 'data.js'), 'w') as f:
            f.write('window.PARTS=' + open(parts_path).read() + ';\n')
            f.write('window.SPEC=' + open(spec_path).read() + ';\n')
            f.write('window.ONLY=' + json.dumps(only) + ';\n')
        url = 'file:///' + win_path(os.path.join(tmp, 'run.html')).lstrip('/')
        dom = subprocess.run([chrome, '--headless=new', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                              '--allow-file-access-from-files', '--virtual-time-budget=600000',
                              '--dump-dom', url], capture_output=True, text=True, timeout=900).stdout
        m = re.search(r'<pre id="OUT">(.*?)</pre>', dom, re.S)
        if not m:
            sys.exit('no output from the page')
        os.makedirs(out_dir, exist_ok=True)
        from PIL import Image
        for sid, data in json.loads(html.unescape(m.group(1))).items():
            p = os.path.join(out_dir, f'{sid}.png')
            open(p, 'wb').write(base64.b64decode(data.split(',')[1]))
            Image.open(p).convert('L').quantize(16).save(p, optimize=True)
            print('written', p)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
