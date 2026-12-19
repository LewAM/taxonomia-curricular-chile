#!/usr/bin/env python3
"""Valida la taxonomía: referencias, cobertura, duplicados y aciclicidad.
Uso: python3 scripts/validate.py
Sale con código 1 si algo falla (útil para CI)."""
import json, sys
from collections import defaultdict

topics = json.load(open('data/topics.json'))
deps = json.load(open('data/dependencies.json'))
stds = json.load(open('data/curriculum-standards.json'))

topic_ids = {t['id'] for t in topics['topics']}
std_keys = {t['key'] for c in stds['curricula'] for t in c['topics']}
errors = []

# 1. IDs de dependencias resuelven
for e in deps['dependencies']:
    if e['topicId'] not in topic_ids: errors.append(f"topicId no existe: {e['topicId']}")
    if e['prerequisiteId'] not in topic_ids: errors.append(f"prerequisiteId no existe: {e['prerequisiteId']}")

# 2. Referencias a estándares resuelven
for t in topics['topics']:
    for s in t['standards']:
        if s not in std_keys: errors.append(f"{t['id']} referencia OA inexistente: {s}")

# 3. Cobertura de OA (con --strict, todo OA debe tener al menos un micro-tema)
covered = {s for t in topics['topics'] for s in t['standards']}
missing = sorted(std_keys - covered)
if '--strict' in sys.argv:
    for k in missing: errors.append(f"OA sin micro-tema: {k}")

# 3b. IDs de micro-tema únicos y con el prefijo de su asignatura y grado
from collections import Counter
for i, n in Counter(t['id'] for t in topics['topics']).items():
    if n > 1: errors.append(f"id duplicado: {i}")
for t in topics['topics']:
    code = t['standards'][0].split(':')[1][:4].lower()   # p. ej. ma02
    want = code[:2] + str(int(code[2:])) + '_'
    if not t['id'].startswith(want): errors.append(f"{t['id']} debería empezar con {want}")

# 3c. Un prerrequisito nunca es de un curso posterior al del tema
grade_of = lambda i: int(i.split('_')[0][2:])
for e in deps['dependencies']:
    if grade_of(e['prerequisiteId']) > grade_of(e['topicId']):
        errors.append(f"prerrequisito de un curso posterior: {e['topicId']} ← {e['prerequisiteId']}")

# 4. Sin aristas duplicadas
seen = set()
for e in deps['dependencies']:
    k = (e['topicId'], e['prerequisiteId'])
    if k in seen: errors.append(f"arista duplicada: {k}")
    seen.add(k)

# 5. Grafo acíclico (DAG)
graph = defaultdict(list)
for e in deps['dependencies']: graph[e['prerequisiteId']].append(e['topicId'])
state = {}
def cycle(n):
    state[n] = 1
    for m in graph[n]:
        if state.get(m) == 1: return True
        if state.get(m) != 2 and cycle(m): return True
    state[n] = 2
    return False
if any(cycle(n) for n in list(topic_ids) if state.get(n) is None):
    errors.append("CICLO en el grafo de prerrequisitos")

# 6. Conteos coherentes
if topics.get('topicCount') != len(topics['topics']): errors.append("topicCount incorrecto")
if deps.get('edgeCount') != len(deps['dependencies']): errors.append("edgeCount incorrecto")

if errors:
    print("✗ VALIDACIÓN FALLÓ:")
    for e in errors: print("  -", e)
    sys.exit(1)

# Resumen
pre = lambda i: i.split('_')[0]               # p. ej. ma2
cross_g = sum(1 for e in deps['dependencies'] if pre(e['topicId'])[2:] != pre(e['prerequisiteId'])[2:])
cross_s = sum(1 for e in deps['dependencies'] if pre(e['topicId'])[:2] != pre(e['prerequisiteId'])[:2])
print(f"✓ Válido: {len(topic_ids)} micro-temas, {len(deps['dependencies'])} aristas "
      f"({cross_g} entre grados, {cross_s} entre asignaturas), "
      f"OAs cubiertos {len(std_keys) - len(missing)}/{len(std_keys)}")
