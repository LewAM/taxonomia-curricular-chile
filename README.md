# Taxonomía Curricular Chile

Un grafo de aprendizaje abierto del currículum nacional chileno (Bases
Curriculares, Decreto 439/2012), siguiendo el método de
[os-taxonomy](https://github.com/withmarbleapp/os-taxonomy): cada Objetivo de
Aprendizaje oficial descompuesto en micro-temas enseñables, conectados por
prerrequisitos pedagógicos con razones explícitas.

## Estado actual

Las 10 asignaturas de 1° a 6° básico: **791 OA oficiales** extraídos verbatim del
PDF del Mineduc. El horario del sitio muestra el avance de cada bloque
(asignatura × curso). Todo el contenido es **borrador**: preparado con IA desde el
texto oficial, sin revisión docente todavía. Los errores se reportan desde la
ficha de cada tema.

## Sitio

[lewam.github.io/taxonomia-curricular-chile](https://lewam.github.io/taxonomia-curricular-chile/)

- **Horario**: asignaturas × cursos; cada celda abre un bloque.
- **Tres vistas por bloque**: Familias (preguntas para la casa y señales de logro),
  Docentes (texto oficial de cada OA, micro-temas y qué revisar antes),
  Estudiantes (camino con lo que ya sé y mi siguiente paso).
- **Ficha de cada tema**, con «Reportar un error».
- **Cono 3D** y **Datos abiertos** (JSON).

## Estructura

```
fuentes/     OA extraídos del PDF oficial (oas-bases-2012.json)
data/        los tres JSON canónicos (estándares, temas, dependencias)
scripts/     extract_oas.py · validate.py · build_site.py · lotes/ (scripts por bloque)
templates/   site/ (index.html, app.js, styles.css) y explorer-3d.html
docs/        sitio generado — GitHub Pages
PIPELINE.md  el método para construir cada bloque
```

## Uso

```bash
python3 scripts/validate.py            # integridad del grafo (--strict exige cubrir todos los OA)
python3 scripts/build_site.py          # regenera docs/ desde data/
python3 scripts/extract_oas.py bases.pdf > fuentes/oas-bases-2012.json   # requiere pymupdf
```

## Licencias

- Texto de los OA: © Ministerio de Educación de Chile, publicado abiertamente
  en curriculumnacional.cl (Bases Curriculares 1° a 6° básico, Decretos 433 y 439
  de 2012). Se conserva verbatim con atribución.
- Descomposición, grafo y exploradores: datos propios de este proyecto.
- Formato de datos inspirado en os-taxonomy (Marble); no contiene sus datos.

## Inspiración

Este proyecto nace de [os-taxonomy](https://github.com/withmarbleapp/os-taxonomy),
la taxonomía abierta de [Marble](https://withmarble.com): la primaria
descompuesta en micro-temas y prerrequisitos, publicada en abierto. Su mapa
interactivo está en [withmarble.com/curriculum](https://withmarble.com/curriculum).
¡Gracias, Marble!
