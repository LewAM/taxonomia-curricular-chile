# PIPELINE.md — Método de descomposición curricular

Instrucciones para Claude Code (o cualquier LLM) para agregar una nueva celda
grado×asignatura a la taxonomía. Este documento ES el método: seguirlo paso a
paso produce datos consistentes con lo ya construido.

## Contexto

Este repo mapea las Bases Curriculares chilenas (Decreto 439/2012) como un
grafo de aprendizaje al estilo [os-taxonomy](https://github.com/withmarbleapp/os-taxonomy):

- `data/curriculum-standards.json` — OAs oficiales, texto verbatim, códigos Mineduc
- `data/topics.json` — micro-temas (ideas enseñables individuales) derivados de los OAs
- `data/dependencies.json` — aristas de prerrequisito con fuerza (hard/soft) y razón pedagógica

## Proceso por celda (ej: "Matemática 3° básico")

### 1. VERIFICAR — nunca confiar en memoria

Buscar el texto oficial de CADA OA en curriculumnacional.cl (vía búsqueda web;
el sitio bloquea fetch directo — usar snippets de búsqueda y fuentes que citan
el texto oficial verbatim, como los textos escolares "Sumo Primero" o kimche).
La numeración de OAs NO es predecible entre grados: en 2° básico, la
multiplicación resultó ser OA 11 y no OA 10 como sugería el patrón de 1°.
Confirmar número + texto exacto de cada OA antes de escribir nada.

### 2. REGISTRAR — estándares verbatim

Agregar cada OA a `curriculum-standards.json` con key `cl-bases-2012:MAxx.OA.yy`
(o LExx para Lenguaje, CNxx Ciencias, HIxx Historia), texto oficial sin editar,
y `grade` correcto. Actualizar `topicCount`.

### 3. DESCOMPONER — un OA → 1 a 3 micro-temas

Cada micro-tema es UNA idea enseñable, evaluable por sí sola. Criterios:
- Si un OA junta dos habilidades separables (leer números Y representarlos con
  material), evaluar si un niño puede dominar una sin la otra → separar.
- Si un OA lista estrategias distintas (completar 10 / dobles / compensación),
  cada estrategia con lógica propia es un micro-tema.
- `id`: prefijo por grado (`mt_cl_` 1°, `mt_cl2_` 2°, `mt_cl3_` 3°, …) + slug corto.
- `type`: CONCEPTUAL (comprender qué/por qué) o PROCEDURAL (saber hacer).
- 3 `evidence` observables, redactadas como conductas verificables.
- `assessmentPrompt` en segunda persona para apoderados, con `{{name}}`,
  usando situaciones cotidianas chilenas (monedas, frutas, juguetes).
- Todo en español de Chile.

### 4. CONECTAR — aristas con razón

Dos tipos, ambos obligatorios:
- **Intra-grado**: entre micro-temas de la misma celda.
- **Entre grados** (la columna vertebral): cada micro-tema nuevo que extiende
  uno anterior DEBE colgarse de él ("contar hasta 1.000" ← "conteo a saltos").
  Buscar activamente estos enlaces leyendo los topics existentes del grado anterior.
- `strength`: `hard` = no se puede aprender sin el prerrequisito;
  `soft` = lo facilita pero no lo bloquea.
- `reason`: una frase pedagógica que un profesor validaría.
- El grafo debe seguir siendo acíclico (DAG).

### 5. VALIDAR — siempre, antes de commitear

```bash
python3 scripts/validate.py     # debe imprimir ✓
python3 scripts/build_explorers.py
```

Si la validación falla, corregir los datos, no el validador.

### 6. ENTREGAR PARA QA HUMANO

Abrir `docs/explorer-3d.html`, revisar la celda nueva con las banderas 🚩,
y pegar las notas QA de vuelta para correcciones. Ningún lote se considera
terminado sin revisión humana.

## Advertencias conocidas

- **Lenguaje** tiene OAs recursivos (habilidades que se profundizan, no temas
  nuevos). La descomposición debe capturar el NIVEL de la habilidad por grado
  ("comprensión literal de textos breves" vs "inferencias en textos narrativos"),
  y las aristas entre grados serán casi todas hard (misma habilidad, nivel superior).
- **Actualización curricular**: las Bases 2012 siguen vigentes (implementación
  de las nuevas: 1°–3° en 2027, 4°–6° en 2028, si el CNED aprueba). Cuando
  cambien, se agrega un nuevo curriculum slug (`cl-bases-2027`) y se mapea el
  diff — no se sobreescribe.
- Emojis y comillas tipográficas en los OA: conservar el texto oficial tal cual.
