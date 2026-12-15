#!/usr/bin/env python3
import base64, io, json, os
from PIL import Image
S = os.path.dirname(os.path.abspath(__file__)) + '/'
F = os.path.expanduser('~/Desktop/Eduki/1. Marke/schriften/')
ZIEL = os.path.join(S, '..', 'index.html')
b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()

bilder = {}
for n in ['start', 'geradeaus', 'links', 'rechts', 'polizei', 'ziel']:
    im = Image.open(S + f'karten/k_{n}.png').convert('RGB').resize((180, 180), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=88)
    bilder[n] = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

def schnecke(schale, kern):
    # Draufsicht, Kopf zeigt nach oben, nach dem Vorbild der Qobo-Schnecke
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true">'
            f'<ellipse cx="50" cy="55" rx="22" ry="40" fill="#fbfbfb" stroke="#c9d0d4" stroke-width="2"/>'
            f'<path d="M40 22 L33 6 M60 22 L67 6" stroke="#e9ecee" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="33" cy="6" r="7" fill="#fff" stroke="#9aa5ab" stroke-width="1.5"/><circle cx="34" cy="5" r="3.4" fill="#1e2a30"/>'
            f'<circle cx="67" cy="6" r="7" fill="#fff" stroke="#9aa5ab" stroke-width="1.5"/><circle cx="66" cy="5" r="3.4" fill="#1e2a30"/>'
            f'<path d="M43 26 Q50 31 57 26" stroke="#9aa5ab" stroke-width="2" fill="none" stroke-linecap="round"/>'
            f'<circle cx="50" cy="62" r="30" fill="{schale}"/>'
            f'<circle cx="50" cy="62" r="21" fill="#ffffff"/>'
            f'<circle cx="52" cy="64" r="14" fill="{kern}"/>'
            f'<circle class="blaulicht" cx="50" cy="40" r="8" fill="#2f6fe0" stroke="#fff" stroke-width="2"/>'
            f'</svg>')

t = open(S + 'vorlage.html').read()
t = (t.replace('{{SNIGLET}}', b(F + 'Sniglet-Regular.woff2'))
      .replace('{{GS}}', b(F + 'Grundschrift-Regular.woff2'))
      .replace('{{GSB}}', b(F + 'Grundschrift-Bold.woff2'))
      .replace('{{BILDER}}', json.dumps(bilder))
      .replace('{{SNAIL_A}}', schnecke('#f08a24', '#f4a04a'))
      .replace('{{SNAIL_B}}', schnecke('#e2569b', '#ee86b8')))
open(ZIEL, 'w').write(t)
print(ZIEL, len(t) // 1024, 'KB')
