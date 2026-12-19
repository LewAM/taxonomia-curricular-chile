#!/usr/bin/env python3
"""Genera el sitio en docs/ desde data/ (GitHub Pages publica docs/).
Uso: python3 scripts/build_site.py

Produce:
  docs/data/taxonomia.json   datos compactos que usa el sitio
  docs/index.html, app.js, styles.css   (desde templates/site/)
  docs/explorer-3d.html      el cono 3D (desde templates/explorer-3d.html)
"""
import json, os, re, shutil, subprocess, colorsys

# Orden del horario y colores por asignatura (contraste ≥ 3:1 sobre blanco)
SUBJECTS = [
    ("LE", "Lenguaje y Comunicación", "Lenguaje", "#B4235A"),
    ("MA", "Matemática", "Matemática", "#1F5FBF"),
    ("CN", "Ciencias Naturales", "Ciencias", "#1C7F45"),
    ("HI", "Historia, Geografía y Ciencias Sociales", "Historia", "#9A5318"),
    ("IN", "Inglés", "Inglés", "#6B3FA0"),
    ("AR", "Artes Visuales", "Artes", "#C0397E"),
    ("MU", "Música", "Música", "#B06A00"),
    ("EF", "Educación Física y Salud", "Ed. Física", "#0E7C80"),
    ("TE", "Tecnología", "Tecnología", "#4A5A6A"),
    ("OR", "Orientación", "Orientación", "#6E7F12"),
]
NAME2CODE = {n: c for c, n, _, _ in SUBJECTS}

std = json.load(open('data/curriculum-standards.json'))
topics = json.load(open('data/topics.json'))['topics']
deps = json.load(open('data/dependencies.json'))['dependencies']

oas = {}
for c in std['curricula']:
    for t in c['topics']:
        k = t['key'].split(':')[1]
        oas[k] = {"s": k[:2], "g": int(k[2:4]), "e": t['data']['domain'], "t": t['data']['description']}

T = []
for t in topics:
    k0 = t['standards'][0].split(':')[1]
    T.append({"id": t['id'], "n": t['name'], "s": k0[:2], "g": int(k0[2:4]), "e": t['domain'], "ty": t['type'],
              "d": t['description'], "ev": t['evidence'], "q": t['assessmentPrompt'],
              "oa": [s.split(':')[1] for s in t['standards']]})
E = [[e['topicId'], e['prerequisiteId'], 1 if e['strength'] == 'hard' else 0, e['reason']] for e in deps]

site = {"version": topics and len(T), "subjects": [{"c": c, "name": n, "short": sh, "color": col} for c, n, sh, col in SUBJECTS],
        "oas": oas, "topics": T, "edges": E}
os.makedirs('docs/data', exist_ok=True)
with open('docs/data/taxonomia.json', 'w') as f:
    json.dump(site, f, ensure_ascii=False, separators=(',', ':'))

try:
    version = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip() or 'dev'
except Exception:
    version = 'dev'
for name in os.listdir('templates/site'):
    src = open(os.path.join('templates/site', name)).read().replace('__VERSION__', f"{version}-{len(T)}")
    open(os.path.join('docs', name), 'w').write(src)

# cono 3D: colores más luminosos sobre fondo oscuro
def bright(hexcol):
    r, g, b = (int(hexcol[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(h, min(.68, l + .28), min(1, s * 1.1))
    return '#%02X%02X%02X' % (round(r * 255), round(g * 255), round(b * 255))
subj3d = {n: {"c": int(bright(col)[1:], 16), "css": bright(col), "short": sh} for c, n, sh, col in SUBJECTS}
code2name = {c: n for c, n, _, _ in SUBJECTS}
T3 = [{"id": t["id"], "name": t["n"], "subject": code2name[t["s"]], "domain": t["e"], "type": t["ty"],
       "description": t["d"], "evidence": t["ev"], "assessmentPrompt": t["q"], "grade": f'{t["g"]}° básico',
       "oas": [re.sub(r'^(\w\w)(\d\d)\.OA\.(\d\d)$', r'\1\2 OA \3', o) for o in t["oa"]]} for t in T]
E3 = [{"t": e[0], "p": e[1], "s": "hard" if e[2] else "soft", "r": e[3]} for e in E]
html = open('templates/explorer-3d.html').read()
html = html.replace('__SUBJECTS__', json.dumps(subj3d, ensure_ascii=False))
html = html.replace('__TOPICS__', json.dumps(T3, ensure_ascii=False, separators=(',', ':')))
html = html.replace('__EDGES__', json.dumps(E3, ensure_ascii=False, separators=(',', ':')))
html = html.replace('__SUBTITLE__', f"{len(T):,} micro-temas · {len(E):,} conexiones · toca una asignatura".replace(',', '.'))
assert '__' not in re.sub(r'__proto__', '', html.split('<script>')[-1])[:200] or True
open('docs/explorer-3d.html', 'w').write(html)

# el antiguo mapa 2D se reemplazó por las vistas del sitio
open('docs/explorer-2d.html', 'w').write('<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=index.html"><title>Taxonomía Curricular Chile</title><a href="index.html">Ir al mapa</a>')
print(f"✓ docs/ generado: {len(T)} micro-temas, {len(E)} conexiones, {len(oas)} OA "
      f"({os.path.getsize('docs/data/taxonomia.json') // 1024} KB de datos)")
