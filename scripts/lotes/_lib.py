"""Ayudante para agregar bloques (asignatura × curso) a la taxonomía.

Cada lote llama a add(prefix, topics, edges):
  prefix  'ma3_' (asignatura + curso)
  topics  (slug, tipo 'C'|'P', nombre, descripción, [3 evidencias], pregunta con {{name}}, [n° de OA])
  edges   (tema, prerrequisito, 'h'|'s', razón)  — IDs completos; 'h' = necesario, 's' = de apoyo
El eje (domain), la asignatura y la edad salen del primer OA del tema.
"""
import json, os, sys

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
P = lambda f: os.path.join(ROOT, 'data', f)


def _load(f):
    return json.load(open(P(f)))


def _save(f, obj):
    with open(P(f), 'w') as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=2)
        fh.write('\n')


def add(prefix, topics, edges):
    std, top, dep = _load('curriculum-standards.json'), _load('topics.json'), _load('dependencies.json')
    oas = {t['key']: t['data'] for c in std['curricula'] for t in c['topics']}
    code = prefix[:2].upper() + '%02d' % int(prefix[2:-1])
    grade = int(prefix[2:-1])
    have = {t['id'] for t in top['topics']}
    new = []
    for slug, ty, name, desc, ev, q, nums in topics:
        tid = prefix + slug
        assert tid not in have, f'ya existe: {tid}'
        assert len(ev) == 3, f'{tid}: se esperan 3 evidencias'
        assert '{{name}}' in q, f'{tid}: la pregunta debe usar {{{{name}}}}'
        stds = [f'cl-bases-2012:{code}.OA.{n:02d}' for n in nums]
        for s in stds:
            assert s in oas, f'{tid}: OA inexistente {s}'
        d0 = oas[stds[0]]
        new.append({"id": tid, "type": {'C': 'CONCEPTUAL', 'P': 'PROCEDURAL'}[ty], "subject": d0['subject'],
                    "domain": d0['domain'], "name": name, "description": desc,
                    "ageRangeStart": grade + 5, "ageRangeEnd": grade + 6, "evidence": ev,
                    "assessmentPrompt": q, "standards": stds})
        have.add(tid)
    # cobertura del bloque
    block = {k for k in oas if k.startswith(f'cl-bases-2012:{code}.')}
    covered = {s for t in top['topics'] + new for s in t['standards'] if s in block}
    missing = sorted(block - covered)
    top['topics'].extend(new)
    top['topicCount'] = len(top['topics'])
    seen = {(e['topicId'], e['prerequisiteId']) for e in dep['dependencies']}
    n_e = 0
    for t, p, h, r in edges:
        assert t in have, f'arista: tema inexistente {t}'
        assert p in have, f'arista: prerrequisito inexistente {p}'
        assert t != p and (t, p) not in seen, f'arista repetida o propia: {t} ← {p}'
        seen.add((t, p))
        dep['dependencies'].append({"topicId": t, "prerequisiteId": p,
                                    "strength": {'h': 'hard', 's': 'soft'}[h], "reason": r})
        n_e += 1
    dep['edgeCount'] = len(dep['dependencies'])
    _save('topics.json', top)
    _save('dependencies.json', dep)
    print(f'{code}: +{len(new)} micro-temas, +{n_e} aristas' + (f' — OA sin cubrir: {missing}' if missing else ' — bloque completo'))
