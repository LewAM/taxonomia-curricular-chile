#!/usr/bin/env python3
"""Carga fuentes/oas-bases-2012.json en data/curriculum-standards.json.
Conserva los títulos escritos a mano; para el resto usa las primeras palabras del OA."""
import json, re
src = json.load(open('fuentes/oas-bases-2012.json'))
std = json.load(open('data/curriculum-standards.json'))
cur = std['curricula'][0]
old = {t['key']: t for t in cur['topics']}
EJE = {"Números y Operaciones": "Números y operaciones", "Patrones y Álgebra": "Patrones y álgebra",
       "Datos y Probabilidades": "Datos y probabilidades", "Ciencias de la Vida": "Ciencias de la vida",
       "Ciencias Físicas y Químicas": "Ciencias físicas y químicas",
       "Ciencias de la Tierra y el Universo": "Ciencias de la Tierra y el universo",
       "Formación Ciudadana": "Formación ciudadana",
       "Tecnologías de la Información y la Comunicación": "Tecnologías de la información y la comunicación"}
HAND = ('MA01', 'MA02')
def short(desc):
    head = re.split(r'[:;]', desc)[0].strip().rstrip('.')
    w = head.split()
    if len(w) < 4: w = desc.split()
    return ' '.join(w[:10]).rstrip(',.:;') + ('…' if len(w) > 10 else '')
out = []
for o in src:
    k = o['key']
    title = old[k]['data']['title'] if k in old and k.split(':')[1][:4] in HAND else short(o['description'])
    out.append({"key": k, "code": o['code'], "data": {"title": title, "domain": EJE.get(o['eje'], o['eje']),
                "subject": o['subject'], "grade": o['grade'], "description": o['description']}})
cur['topics'] = out; cur['topicCount'] = len(out)
with open('data/curriculum-standards.json', 'w') as f:
    json.dump(std, f, ensure_ascii=False, indent=2); f.write('\n')
print(f'{len(out)} OA cargados')
