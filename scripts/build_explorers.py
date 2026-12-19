#!/usr/bin/env python3
"""Genera los exploradores 2D y 3D y la portada (index.html) en docs/ desde los datos actuales.
Uso: python3 scripts/build_explorers.py"""
import json

topics = json.load(open('data/topics.json'))['topics']
deps = json.load(open('data/dependencies.json'))['dependencies']

T = [{"id": t["id"], "name": t["name"], "domain": t["domain"], "type": t["type"],
      "description": t["description"], "evidence": t["evidence"],
      "assessmentPrompt": t["assessmentPrompt"],
      "grade": "2° básico" if t["ageRangeStart"] >= 7 else "1° básico",
      "oas": [s.split('.')[-1].lstrip('0') for s in t["standards"]]} for t in topics]
E = [{"t": e["topicId"], "p": e["prerequisiteId"], "s": e["strength"], "r": e["reason"]}
     for e in deps]

# etapas = profundidad máxima del grafo + 1
preds = {t['id']: [] for t in topics}
for e in deps: preds[e['topicId']].append(e['prerequisiteId'])
depth = {}
def d(i):
    if i in depth: return depth[i]
    depth[i] = max((d(p) for p in preds[i]), default=-1) + 1
    return depth[i]
for t in topics: d(t['id'])
n_stages = max(depth.values()) + 1

subtitle = f"{len(T)} micro-temas · {len(E)} conexiones · {n_stages} etapas · Bases Curriculares (Chile)"

for src, out in [("templates/explorer-2d.html", "docs/explorer-2d.html"),
                 ("templates/explorer-3d.html", "docs/explorer-3d.html")]:
    html = open(src).read()
    html = html.replace('__TOPICS__', json.dumps(T, ensure_ascii=False))
    html = html.replace('__EDGES__', json.dumps(E, ensure_ascii=False))
    html = html.replace('__SUBTITLE__', subtitle)
    assert '__TOPICS__' not in html and '__EDGES__' not in html and '__SUBTITLE__' not in html
    open(out, 'w').write(html)
    print(f"✓ {out} ({len(html)} bytes)")

# portada: cifras actuales
grade_of = {t["id"]: t["grade"] for t in T}
n_cross = sum(1 for e in E if grade_of[e["t"]] != grade_of[e["p"]])
n_oas = len({s for t in topics for s in t["standards"]})
html = open("templates/index.html").read()
for k, v in {"__N_TOPICS__": len(T), "__N_EDGES__": len(E),
             "__N_CROSS__": n_cross, "__N_OAS__": n_oas}.items():
    html = html.replace(k, str(v))
assert "__N_" not in html
open("docs/index.html", "w").write(html)
print(f"✓ docs/index.html ({len(html)} bytes)")

print(f"  {len(T)} temas, {len(E)} aristas, {n_stages} etapas")
