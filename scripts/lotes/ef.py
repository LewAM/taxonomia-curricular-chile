import _lib, json, re, os
std = json.load(open(os.path.join(_lib.ROOT, 'data', 'curriculum-standards.json')))
OA = {t['key'].split(':')[1]: t['data']['description'] for t in std['curricula'][0]['topics']}
def core(text):
    """El OA sin la lista de ejemplos: hasta ', por ejemplo', ', como' o ':'."""
    s = re.split(r',? (?:por ejemplo|como:|como (?=[a-záéíóú]+(?:r|ndo)\b))|:', text)[0].strip().rstrip('.,;')
    return s
SLOTS = [  # (slug, tipo, nombre, evidencias, pregunta)
 ('habilidades_motrices', 'P', 'Habilidades motrices básicas', ['Corre, salta y lanza con control', 'Mantiene el equilibrio', 'Combina habilidades en juegos'], '¿Puede {{name}} saltar, lanzar y atrapar una pelota con buen control en la plaza?'),
 ('juegos_estrategia', 'P', 'Ubicación espacial y estrategias de juego', ['Se ubica bien en el espacio de juego', 'Sigue y propone estrategias', 'Ajusta sus movimientos a otros'], 'En un juego en grupo, ¿se ubica {{name}} bien en el espacio y entiende la estrategia del equipo?'),
 ('juegos_deportes', 'P', 'Juegos y deportes', ['Participa en juegos con y sin oposición', 'Respeta reglas adaptadas', 'Aplica principios de juego'], '¿Participa {{name}} en juegos o deportes con otros niños respetando las reglas?'),
 ('entornos', 'P', 'Actividad física en distintos entornos', ['Se mueve en plazas, parques o playa', 'Cuida y ordena los espacios', 'Adapta la actividad al lugar'], '¿Busca {{name}} jugar o moverse al aire libre, cuidando el lugar donde está?'),
 ('expresion_danza', 'P', 'Expresión corporal y danza', ['Se mueve al ritmo de la música', 'Expresa emociones con el cuerpo', 'Ejecuta pasos de danzas tradicionales'], '¿Puede {{name}} bailar algunos pasos de una danza tradicional, como la cueca?'),
 ('condicion_fisica', 'P', 'Condición física', ['Hace actividad moderada a vigorosa', 'Trabaja resistencia, fuerza, flexibilidad o velocidad', 'Mejora sus resultados personales'], '¿Hace {{name}} actividad física que lo deje agitado varias veces a la semana?'),
 ('vida_activa', 'P', 'Vida activa', ['Se mantiene activo fuera del colegio', 'Elige actividades que le gustan', 'Lo hace de forma cada vez más autónoma'], '¿Qué actividad física hace {{name}} por gusto fuera del colegio?'),
 ('respuestas_corporales', 'C', 'Respuestas del cuerpo al ejercicio', ['Reconoce sudor, agitación y cansancio', 'Toma su pulso', 'Ajusta la intensidad'], 'Después de correr, ¿puede {{name}} tomarse el pulso o describir cómo responde su cuerpo?'),
 ('habitos_saludables', 'P', 'Higiene, postura y vida saludable', ['Se hidrata y asea después de la clase', 'Mantiene buena postura', 'Come una colación saludable'], '¿Se lava, se cambia o se hidrata {{name}} después de hacer ejercicio?'),
 ('juego_limpio', 'P', 'Trabajo en equipo y juego limpio', ['Cumple roles en el equipo', 'Respeta reglas y decisiones', 'Acepta el resultado'], '¿Cómo reacciona {{name}} cuando pierde un juego?'),
 ('seguridad', 'P', 'Comportamientos seguros', ['Hace calentamiento', 'Usa bien los materiales', 'Sigue instrucciones de seguridad'], '¿Sabe {{name}} por qué hay que calentar antes de hacer ejercicio?'),
]
for g in range(1, 7):
    T = [(slug, ty, name, core(OA[f'EF{g:02d}.OA.{i+1:02d}']), ev, q, [i + 1]) for i, (slug, ty, name, ev, q) in enumerate(SLOTS)]
    E = [(f'ef{g}_juegos_deportes', f'ef{g}_habilidades_motrices', 'h', 'Los juegos y deportes aplican las habilidades motrices'),
         (f'ef{g}_condicion_fisica', f'ef{g}_habilidades_motrices', 's', 'La condición física se trabaja con habilidades conocidas'),
         (f'ef{g}_respuestas_corporales', f'ef{g}_condicion_fisica', 's', 'Las respuestas del cuerpo se notan al ejercitarse'),
         (f'ef{g}_vida_activa', f'ef{g}_condicion_fisica', 's', 'La vida activa lleva la actividad a la rutina'),
         (f'ef{g}_juego_limpio', f'ef{g}_juegos_deportes', 's', 'El juego limpio se practica jugando')]
    if g > 1:
        E += [(f'ef{g}_{s[0]}', f'ef{g-1}_{s[0]}', 'h', 'Profundiza la misma habilidad con mayor control y autonomía') for s in SLOTS]
    E += {1: [('ef1_juegos_estrategia', 'ma1_posicion_espacial', 's', 'Derecha, izquierda, adelante y atrás se trabajan en Matemática'),
              ('ef1_habitos_saludables', 'cn1_habitos_saludables', 's', 'Los hábitos de vida saludable se estudian en Ciencias')],
          2: [('ef2_respuestas_corporales', 'cn2_actividad_fisica', 's', 'El efecto del ejercicio en el corazón se estudia en Ciencias')],
          4: [('ef4_respuestas_corporales', 'cn4_movimiento_cuerpo', 's', 'Músculos y articulaciones se estudian en Ciencias')],
          5: [('ef5_respuestas_corporales', 'cn5_circulatorio', 's', 'El pulso refleja el trabajo del sistema circulatorio')],
          6: [('ef6_habitos_saludables', 'cn6_cuidado_pubertad', 's', 'La higiene en la pubertad se estudia en Ciencias')]}.get(g, [])
    _lib.add(f'ef{g}_', T, E)
