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

### 1. FUENTE — el PDF oficial, no la memoria

Los 791 OA de 1° a 6° básico ya están en `data/curriculum-standards.json`,
extraídos verbatim de *Bases Curriculares 1° a 6° Básico* (Mineduc, ed. 2018;
Decretos 433 y 439/2012) con `scripts/extract_oas.py`. Usar SIEMPRE ese texto.
Si algo se ve raro (fracciones, superíndices), comparar con la imagen de la página
del PDF y documentar la corrección en `FIXES` dentro del extractor.

### 2. CÓDIGOS E IDs

- OA: `cl-bases-2012:MA02.OA.12` (LE, MA, CN, HI, IN, AR, MU, EF, TE, OR + curso).
- Micro-temas: prefijo asignatura + curso, p. ej. `ma3_`, `le1_`, `cn6_`, `in5_`.
  `validate.py` exige que el prefijo coincida con el primer OA del tema.
- `domain` = nombre del eje tal como aparece en el estándar.

### Cómo se cargó cada bloque

Cada bloque está en `scripts/lotes/` (por ejemplo `ma3.py`, `le34.py`) y usa
`scripts/lotes/_lib.py`, que completa eje, asignatura y edad desde el OA, revisa
que el bloque quede completo y que cada arista apunte a temas existentes.
Para ver los OA de un bloque: `python3 scripts/oas.py MA03`.
Para corregir un tema ya cargado, editar `data/topics.json` o `data/dependencies.json`
directamente y volver a validar (los lotes no se vuelven a ejecutar).

### 3. DESCOMPONER — un OA → 1 a 3 micro-temas

Cada micro-tema es UNA idea enseñable, evaluable por sí sola. Criterios:
- Si un OA junta dos habilidades separables (leer números Y representarlos con
  material), evaluar si un niño puede dominar una sin la otra → separar.
- Si un OA lista estrategias distintas (completar 10 / dobles / compensación),
  cada estrategia con lógica propia es un micro-tema.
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
python3 scripts/build_site.py
```

Si la validación falla, corregir los datos, no el validador.

### 6. ENTREGAR PARA QA HUMANO

Publicar como borrador. La revisión es pública: cada ficha de tema tiene
«Reportar un error», que abre un issue en GitHub con el ID del tema.
Corregir los datos (no el sitio) y volver a validar.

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
