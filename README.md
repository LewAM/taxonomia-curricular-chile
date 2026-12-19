# Taxonomía Curricular Chile

Un grafo de aprendizaje abierto del currículum nacional chileno (Bases
Curriculares, Decreto 439/2012), siguiendo el método de
[os-taxonomy](https://github.com/withmarbleapp/os-taxonomy): cada Objetivo de
Aprendizaje oficial descompuesto en micro-temas enseñables, conectados por
prerrequisitos pedagógicos con razones explícitas.

## Estado actual

| Celda | OAs | Micro-temas | Estado |
|---|---|---|---|
| Matemática 1° básico (5 ejes) | 20 | 34 | ✅ completo, QA pendiente |
| Matemática 2° básico (5 ejes) | 22 | 30 | ✅ completo, QA pendiente |
| Matemática 3° → 6° y demás asignaturas | — | — | ⏳ vía PIPELINE.md |

**64 micro-temas · 108 aristas (39 entre grados) · 42 OAs verificados**

## Estructura

```
data/        los tres JSON canónicos (estándares, temas, dependencias)
scripts/     validate.py (chequeos automáticos) + build_explorers.py
templates/   plantillas HTML de la portada y los exploradores
docs/        portada (index.html) + exploradores generados (2D cuaderno + 3D cono) — listos para GitHub Pages
PIPELINE.md  el método completo para agregar nuevas celdas grado×asignatura
```

## Uso

```bash
python3 scripts/validate.py          # valida integridad del grafo
python3 scripts/build_explorers.py   # regenera docs/ (portada + exploradores) desde data/
open docs/explorer-3d.html           # explorar y marcar 🚩 para QA
```

## Licencias

- Texto de los OA: © Ministerio de Educación de Chile, publicado abiertamente
  en curriculumnacional.cl. Se conserva verbatim con atribución.
- Descomposición, grafo y exploradores: datos propios de este proyecto.
- Formato de datos inspirado en os-taxonomy (Marble); no contiene sus datos.

## Inspiración

Este proyecto nace de [os-taxonomy](https://github.com/withmarbleapp/os-taxonomy),
la taxonomía abierta de [Marble](https://withmarble.com): la primaria
descompuesta en micro-temas y prerrequisitos, publicada en abierto. Su mapa
interactivo está en [withmarble.com/curriculum](https://withmarble.com/curriculum).
¡Gracias, Marble!
