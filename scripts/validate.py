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

# 3. Todos los OA cubiertos
covered = {s for t in topics['topics'] for s in t['standards']}
for k in std_keys - covered: errors.append(f"OA sin micro-tema: {k}")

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
from collections import Counter
grades = Counter()
for c in stds['curricula']:
    for t in c['topics']: grades[t['data']['grade']] += 1
cross = sum(1 for e in deps['dependencies']
            if e['prerequisiteId'].split('_')[1] != e['topicId'].split('_')[1])
print(f"✓ Válido: {len(topic_ids)} micro-temas, {len(deps['dependencies'])} aristas "
      f"({cross} entre grados), {len(std_keys)} OAs {dict(grades)}")
