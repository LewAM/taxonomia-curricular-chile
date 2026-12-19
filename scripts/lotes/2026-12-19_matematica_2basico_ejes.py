#!/usr/bin/env python3
"""Agrega Matemática 2° básico, ejes Patrones, Geometría, Medición y Datos (OA 12–22).
Texto de OA verbatim desde Bases Curriculares 1° a 6° básico (ed. 2018), p. 232 del documento."""
import json

STD = 'data/curriculum-standards.json'
TOP = 'data/topics.json'
DEP = 'data/dependencies.json'

std = json.load(open(STD))
top = json.load(open(TOP))
dep = json.load(open(DEP))
cur = std['curricula'][0]

# --- corrección: OA 9 al texto oficial exacto -------------------------------
for s in cur['topics']:
    if s['key'] == 'cl-bases-2012:MA02.OA.09':
        s['data']['description'] = (
            "Demostrar que comprende la adición y la sustracción en el ámbito del 0 al 100: "
            "usando un lenguaje cotidiano y matemático para describir acciones desde su propia experiencia; "
            "resolviendo problemas con una variedad de representaciones concretas y pictóricas, de manera manual "
            "y/o usando software educativo; registrando el proceso en forma simbólica; aplicando los resultados "
            "de las adiciones y las sustracciones de los números del 0 a 20 sin realizar cálculos; aplicando el "
            "algoritmo de la adición y la sustracción sin considerar reserva; creando problemas matemáticos en "
            "contextos familiares y resolviéndolos")

# --- estándares OA 12–22 ----------------------------------------------------
P, G, M, D = 'Patrones y álgebra', 'Geometría', 'Medición', 'Datos y probabilidades'
new_std = [
 (12, P, "Patrones numéricos", "Crear, representar y continuar una variedad de patrones numéricos y completar los elementos faltantes, de manera manual y/o usando software educativo."),
 (13, P, "Igualdad y desigualdad hasta 20", "Demostrar, explicar y registrar la igualdad y la desigualdad en forma concreta y pictórica del 0 al 20, usando el símbolo igual (=) y los símbolos no igual (>, <)."),
 (14, G, "Posición de objetos y personas", "Representar y describir la posición de objetos y personas con relación a sí mismos y a otros objetos y personas, incluyendo derecha e izquierda y usando material concreto y dibujos."),
 (15, G, "Figuras 2D", "Describir, comparar y construir figuras 2D (triángulos, cuadrados, rectángulos y círculos) con material concreto."),
 (16, G, "Figuras 3D", "Describir, comparar y construir figuras 3D (cubos, paralelepípedos, esferas y conos) con diversos materiales."),
 (17, M, "Calendario", "Identificar días, semanas, meses y fechas en el calendario."),
 (18, M, "Horas en relojes digitales", "Leer horas y medias horas en relojes digitales, en el contexto de la resolución de problemas."),
 (19, M, "Longitud en cm y m", "Determinar la longitud de objetos, usando unidades de medidas no estandarizadas y unidades estandarizadas (cm y m), en el contexto de la resolución de problemas."),
 (20, D, "Recolectar datos de juegos", "Recolectar y registrar datos para responder preguntas estadísticas sobre juegos con monedas y dados, usando bloques y tablas de conteo y pictogramas."),
 (21, D, "Registrar juegos aleatorios", "Registrar en tablas y gráficos de barra simple, resultados de juegos aleatorios con dados y monedas."),
 (22, D, "Pictogramas y gráficos de barra", "Construir, leer e interpretar pictogramas con escala y gráficos de barra simple."),
]
have = {s['key'] for s in cur['topics']}
for n, dom, title, text in new_std:
    key = f"cl-bases-2012:MA02.OA.{n:02d}"
    assert key not in have, key
    cur['topics'].append({"key": key, "code": f"MA02 OA {n:02d}",
        "data": {"title": title, "domain": dom, "subject": "Matemática", "grade": "2° básico", "description": text}})
cur['topicCount'] = len(cur['topics'])

# --- micro-temas ------------------------------------------------------------
def T(id_, type_, dom, name, desc, ev, prompt, oas):
    return {"id": id_, "type": type_, "subject": "Matemática", "domain": dom, "name": name,
            "description": desc, "ageRangeStart": 7, "ageRangeEnd": 8, "evidence": ev,
            "assessmentPrompt": prompt, "standards": [f"cl-bases-2012:MA02.OA.{o:02d}" for o in oas]}

new_topics = [
 T("mt_cl2_patrones_100", "PROCEDURAL", P, "Patrones numéricos hasta 100",
   "Crear, representar y continuar patrones numéricos crecientes y decrecientes hasta 100, con material, dibujos o en una tabla de 100, describiendo la regla con palabras",
   ["Continúa una secuencia como 35, 40, 45… y dice la regla (\"suma 5\")",
    "Crea su propio patrón numérico y explica cómo sigue",
    "Representa un patrón pintando casillas en una tabla del 1 al 100"],
   "Si {{name}} ve la secuencia 90, 80, 70…, ¿puede decir los tres números que siguen y explicar la regla?", [12]),
 T("mt_cl2_patrones_faltantes", "CONCEPTUAL", P, "Elementos faltantes en un patrón",
   "Encontrar los números que faltan en un patrón numérico, deduciendo la regla a partir de los números que sí aparecen, también cuando el hueco está al inicio o en el medio",
   ["Completa 12, 14, __, 18, __ y explica cómo lo supo",
    "Encuentra el número que falta al inicio de un patrón (__, 30, 40, 50)",
    "Detecta y corrige un número equivocado dentro de un patrón"],
   "En la secuencia 25, __, 35, 40, __, ¿puede {{name}} decir qué números faltan y por qué?", [12]),
 T("mt_cl2_igualdad_20", "CONCEPTUAL", P, "Igualdad y desigualdad hasta 20",
   "Mostrar con material concreto y dibujos cuándo dos expresiones valen lo mismo y cuándo no (8 + 5 y 10 + 3), y registrar las igualdades con el símbolo =",
   ["Usa una balanza o cubos para mostrar que 9 + 4 vale lo mismo que 10 + 3",
    "Registra una igualdad con dos operaciones a cada lado del símbolo =",
    "Explica por qué 6 + 6 = 13 es falso"],
   "¿Puede {{name}} mostrar con porotos o fichas que 7 + 5 es lo mismo que 10 + 2, y escribirlo con el signo igual?", [13]),
 T("mt_cl2_mayor_menor", "PROCEDURAL", P, "Símbolos mayor que y menor que",
   "Registrar desigualdades hasta 20 con los símbolos > y <, leyéndolos correctamente y relacionándolos con la balanza desequilibrada",
   ["Escribe > o < entre dos números o expresiones hasta 20",
    "Lee en voz alta \"15 > 9\" como \"15 es mayor que 9\"",
    "Relaciona el lado más pesado de la balanza con el lado mayor del símbolo"],
   "Si le muestras a {{name}} 12 __ 17, ¿puede poner el símbolo correcto (> o <) y leer la frase completa?", [13]),
 T("mt_cl2_derecha_izquierda", "CONCEPTUAL", G, "Derecha e izquierda desde otros puntos de vista",
   "Describir y representar la posición de objetos y personas usando derecha e izquierda, tanto desde su propio cuerpo como desde el punto de vista de otra persona u objeto, con material concreto y dibujos",
   ["Sigue instrucciones como \"pon el lápiz a la derecha del cuaderno\"",
    "Indica qué mano es la derecha de una persona que está frente a él o ella",
    "Dibuja una escena siguiendo indicaciones de posición"],
   "Si estás frente a {{name}}, ¿puede decir cuál es tu mano derecha? ¿Y dejar un juguete a la izquierda de una taza?", [14]),
 T("mt_cl2_figuras_2d", "CONCEPTUAL", G, "Describir y construir figuras 2D",
   "Describir y comparar triángulos, cuadrados, rectángulos y círculos según sus lados y vértices, y construirlos con material concreto (palitos, lana, plasticina)",
   ["Cuenta lados y vértices de un triángulo, un cuadrado y un rectángulo",
    "Explica en qué se parecen y en qué se diferencian un cuadrado y un rectángulo",
    "Construye un triángulo y un cuadrado con palitos de helado o bombillas"],
   "¿Puede {{name}} armar un cuadrado y un rectángulo con palitos y explicar en qué se diferencian?", [15]),
 T("mt_cl2_figuras_3d", "CONCEPTUAL", G, "Describir y construir figuras 3D",
   "Describir y comparar cubos, paralelepípedos, esferas y conos según sus caras, aristas y vértices, si ruedan o no, y construirlos con diversos materiales",
   ["Nombra la forma de las caras de un cubo y de una caja de leche (paralelepípedo)",
    "Separa figuras que ruedan de figuras que no ruedan y explica por qué",
    "Construye un cubo con plasticina y palitos o con una red de papel"],
   "¿Puede {{name}} decir en qué se parece y en qué se diferencia un dado de una caja de cereal?", [16]),
 T("mt_cl2_calendario", "PROCEDURAL", M, "Uso del calendario",
   "Identificar días, semanas, meses y fechas en un calendario: encontrar una fecha, saber qué día de la semana cae y contar días o semanas que faltan para un evento",
   ["Encuentra en el calendario la fecha de su cumpleaños o de las Fiestas Patrias",
    "Dice qué día de la semana es una fecha dada",
    "Cuenta cuántos días faltan para una fecha importante"],
   "Con un calendario, ¿puede {{name}} encontrar el 18 de septiembre y decir qué día de la semana cae?", [17]),
 T("mt_cl2_hora_digital", "PROCEDURAL", M, "Hora y media hora en reloj digital",
   "Leer horas en punto y medias horas en relojes digitales (7:00, 7:30) y usarlas para resolver problemas cotidianos de horarios",
   ["Lee 3:00 como \"las tres\" y 3:30 como \"las tres y media\"",
    "Relaciona una hora digital con una actividad del día (almuerzo, salida del colegio)",
    "Resuelve problemas simples como \"la película empieza a las 5:00 y dura media hora, ¿a qué hora termina?\""],
   "Si el microondas o el celular marca 6:30, ¿puede {{name}} decir qué hora es con palabras?", [18]),
 T("mt_cl2_medir_no_estandar", "PROCEDURAL", M, "Medir con unidades no estandarizadas",
   "Medir longitudes repitiendo una misma unidad no estandarizada (clips, cuartas, pasos, lápices) sin dejar espacios ni superponerla, y comparar medidas hechas con unidades distintas",
   ["Mide el largo de la mesa con clips puestos uno tras otro, sin huecos",
    "Explica por qué la medida cambia si se usan pasos de un adulto o de un niño",
    "Compara dos objetos según cuántas unidades mide cada uno"],
   "¿Puede {{name}} medir el largo de la cama con sus cuartas y explicar por qué tú obtienes un número distinto?", [19]),
 T("mt_cl2_medir_cm_m", "PROCEDURAL", M, "Medir en centímetros y metros",
   "Medir longitudes en centímetros con regla y en metros con huincha, partiendo desde el cero, eligiendo la unidad adecuada y resolviendo problemas de longitud",
   ["Mide un lápiz con la regla partiendo desde el 0 y dice la medida en cm",
    "Decide si conviene medir una sala en cm o en m",
    "Resuelve problemas como \"una cinta mide 20 cm y otra 35 cm, ¿cuánto más larga es la segunda?\""],
   "¿Puede {{name}} medir un lápiz con una regla, empezando desde el cero, y decir cuántos centímetros mide?", [19]),
 T("mt_cl2_datos_juegos", "PROCEDURAL", D, "Recolectar datos de juegos con dados y monedas",
   "Plantear preguntas estadísticas sobre juegos con monedas y dados (¿qué número sale más?), recolectar los resultados y registrarlos con bloques, tablas de conteo y pictogramas",
   ["Lanza un dado varias veces y anota cada resultado en una tabla de conteo",
    "Usa marcas agrupadas de a 5 en la tabla de conteo",
    "Responde la pregunta inicial mirando su registro"],
   "Si {{name}} lanza una moneda 20 veces, ¿puede anotar los resultados en una tabla de conteo y decir qué salió más?", [20]),
 T("mt_cl2_azar", "CONCEPTUAL", D, "Resultados de juegos de azar",
   "Reconocer que en un juego de azar no se puede saber con certeza qué saldrá, identificar todos los resultados posibles de un dado o una moneda y registrar en tablas cuántas veces salió cada uno",
   ["Nombra todos los resultados posibles al lanzar una moneda o un dado",
    "Explica que no puede saber de antemano qué número saldrá",
    "Registra en una tabla cuántas veces salió cada cara del dado"],
   "Antes de lanzar un dado, ¿puede {{name}} decir todos los números que podrían salir, y explicar por qué no puede adivinar cuál saldrá?", [21]),
 T("mt_cl2_graficos_barra", "PROCEDURAL", D, "Gráficos de barra simple",
   "Construir, leer e interpretar gráficos de barra simple a partir de tablas, comparando la altura de las barras para responder preguntas sobre los datos",
   ["Construye un gráfico de barras con los resultados de un juego registrados en una tabla",
    "Lee cuántos datos representa cada barra usando el eje",
    "Responde \"¿cuál salió más?\" y \"¿cuántos más?\" comparando barras"],
   "Con un gráfico de barras de las frutas favoritas del curso, ¿puede {{name}} decir cuál fue la más elegida y por cuántos votos le ganó a otra?", [21, 22]),
 T("mt_cl2_pictograma_escala", "CONCEPTUAL", D, "Pictogramas con escala",
   "Construir, leer e interpretar pictogramas en que cada dibujo representa más de un dato (por ejemplo, cada ícono vale 2 o 5), contando a saltos para leerlos",
   ["Lee un pictograma donde cada dibujo vale 2 y dice el total de una categoría",
    "Interpreta medio dibujo cuando cada ícono vale 2",
    "Construye un pictograma con escala a partir de una tabla"],
   "Si en un pictograma cada pelota vale 5 niños, ¿puede {{name}} decir cuántos niños hay en una fila con 4 pelotas?", [22]),
]
ids = {t['id'] for t in top['topics']}
for t in new_topics:
    assert t['id'] not in ids, t['id']
top['topics'].extend(new_topics)
top['topicCount'] = len(top['topics'])

# --- aristas (topicId depende de prerequisiteId) ----------------------------
E = [
 ("mt_cl2_patrones_100", "mt_cl_patrones_numericos", "hard", "Extiende al ámbito del 100 los patrones numéricos que aprendió hasta 20"),
 ("mt_cl2_patrones_100", "mt_cl2_conteo_1000", "soft", "Contar a saltos de 2, 5 y 10 ya es seguir un patrón numérico"),
 ("mt_cl2_patrones_100", "mt_cl2_lectura_100", "soft", "Para continuar un patrón hasta 100 debe leer y escribir esos números"),
 ("mt_cl2_patrones_faltantes", "mt_cl2_patrones_100", "hard", "Completar un hueco exige deducir la regla, algo que se aprende continuando patrones"),
 ("mt_cl2_igualdad_20", "mt_cl_igualdad_balanza", "hard", "Profundiza la idea de igualdad como equilibrio de la balanza"),
 ("mt_cl2_igualdad_20", "mt_cl_simbolo_igual", "hard", "Usa el = como \"lo mismo a ambos lados\", ahora con operaciones en los dos lados"),
 ("mt_cl2_igualdad_20", "mt_cl_composicion_20", "soft", "Ver que 8 + 5 = 10 + 3 se apoya en descomponer números hasta 20"),
 ("mt_cl2_mayor_menor", "mt_cl_comparacion", "hard", "Los símbolos > y < registran comparaciones de cantidades que ya sabe hacer"),
 ("mt_cl2_mayor_menor", "mt_cl2_igualdad_20", "soft", "La desigualdad se entiende como la balanza que no queda equilibrada"),
 ("mt_cl2_derecha_izquierda", "mt_cl_posicion_espacial", "hard", "Agrega derecha e izquierda, y el punto de vista de otros, al vocabulario de posición"),
 ("mt_cl2_figuras_2d", "mt_cl_figuras_2d", "hard", "Pasa de reconocer las figuras 2D a describirlas por lados y vértices"),
 ("mt_cl2_figuras_2d", "mt_cl_lineas", "soft", "Distinguir líneas rectas y curvas ayuda a describir lados rectos y el borde del círculo"),
 ("mt_cl2_figuras_3d", "mt_cl_figuras_3d", "hard", "Pasa de reconocer figuras 3D a describirlas y construirlas"),
 ("mt_cl2_figuras_3d", "mt_cl_relacion_2d_3d", "hard", "Describir caras exige reconocer en ellas figuras 2D"),
 ("mt_cl2_figuras_3d", "mt_cl2_figuras_2d", "soft", "Describir caras es más fácil si ya describe figuras 2D por lados y vértices"),
 ("mt_cl2_calendario", "mt_cl_secuencia_temporal", "hard", "El calendario organiza días, semanas y meses que ya sabe nombrar y ordenar"),
 ("mt_cl2_calendario", "mt_cl_conteo_1en1_100", "soft", "Contar días hasta una fecha requiere contar con seguridad hasta 31 y más"),
 ("mt_cl2_hora_digital", "mt_cl2_lectura_100", "hard", "Leer 7:30 exige leer números de dos dígitos"),
 ("mt_cl2_hora_digital", "mt_cl_duracion_eventos", "soft", "La noción de duración da sentido a las horas y medias horas"),
 ("mt_cl2_hora_digital", "mt_cl2_dobles_mitades", "soft", "La media hora se entiende mejor sabiendo que 30 es la mitad de 60"),
 ("mt_cl2_medir_no_estandar", "mt_cl_longitud", "hard", "Medir con unidades parte de comparar longitudes alineando un punto de inicio"),
 ("mt_cl2_medir_no_estandar", "mt_cl_conteo_1en1_100", "hard", "Medir es contar cuántas veces cabe la unidad"),
 ("mt_cl2_medir_cm_m", "mt_cl2_medir_no_estandar", "hard", "Repetir una unidad sin huecos es la idea que hay detrás de la regla"),
 ("mt_cl2_medir_cm_m", "mt_cl2_lectura_100", "hard", "Leer la regla y la huincha exige leer números hasta 100"),
 ("mt_cl2_medir_cm_m", "mt_cl2_adicion_sustraccion_100", "soft", "Los problemas de longitud se resuelven sumando o restando medidas"),
 ("mt_cl2_datos_juegos", "mt_cl_recolectar_datos", "hard", "Aplica a juegos de azar la recolección con bloques y tablas de conteo"),
 ("mt_cl2_datos_juegos", "mt_cl_construir_pictogramas", "soft", "Puede mostrar sus registros en pictogramas, que ya sabe construir"),
 ("mt_cl2_datos_juegos", "mt_cl2_conteo_1000", "soft", "Agrupar marcas de a 5 en la tabla de conteo se lee contando a saltos"),
 ("mt_cl2_azar", "mt_cl2_datos_juegos", "hard", "Reconocer el azar exige haber lanzado y registrado resultados reales"),
 ("mt_cl2_graficos_barra", "mt_cl_leer_pictogramas", "soft", "La barra reemplaza la fila de dibujos: misma lógica de lectura"),
 ("mt_cl2_graficos_barra", "mt_cl_recolectar_datos", "hard", "Un gráfico de barras se construye desde una tabla de conteo"),
 ("mt_cl2_graficos_barra", "mt_cl2_orden_100", "soft", "Comparar barras es comparar cantidades"),
 ("mt_cl2_graficos_barra", "mt_cl2_azar", "soft", "Los resultados de juegos de azar son un contexto natural para el primer gráfico de barras"),
 ("mt_cl2_pictograma_escala", "mt_cl_leer_pictogramas", "hard", "Extiende la lectura de pictogramas a dibujos que valen más de uno"),
 ("mt_cl2_pictograma_escala", "mt_cl_construir_pictogramas", "hard", "Construir con escala parte de saber construir pictogramas simples"),
 ("mt_cl2_pictograma_escala", "mt_cl2_conteo_1000", "hard", "Leer un pictograma con escala es contar a saltos de 2, 5 o 10"),
 ("mt_cl2_pictograma_escala", "mt_cl2_multiplicacion", "soft", "Leer íconos que valen 5 es sumar sumandos iguales, como en la multiplicación"),
]
for t, p, s, r in E:
    dep['dependencies'].append({"topicId": t, "prerequisiteId": p, "strength": s, "reason": r})
dep['edgeCount'] = len(dep['dependencies'])

for path, obj in [(STD, std), (TOP, top), (DEP, dep)]:
    with open(path, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')
print(f"+{len(new_std)} OA, +{len(new_topics)} micro-temas, +{len(E)} aristas")
