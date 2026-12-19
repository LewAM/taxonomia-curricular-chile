import _lib, json, re, os
std = json.load(open(os.path.join(_lib.ROOT, 'data', 'curriculum-standards.json')))
OA = {t['key'].split(':')[1]: t['data']['description'] for t in std['curricula'][0]['topics']}
from te_or_core import core

def build(code, prefix, slots, extra_edges):
    prev = None
    done = {t['id'].split('_')[0] for t in json.load(open(os.path.join(_lib.ROOT, 'data', 'topics.json')))['topics']}
    for g in range(1, 7):
        keys = sorted(k for k in OA if k.startswith(f'{code}{g:02d}.'))
        T, used = [], []
        for k in keys:
            txt, n = OA[k], int(k[-2:])
            slot = next((s for s in slots if re.search(s[0], txt)), None)
            assert slot, f'sin tema para {k}: {txt[:80]}'
            _, slug, ty, name, ev, q = slot
            assert slug not in used, f'{k}: tema repetido {slug}'
            used.append(slug)
            T.append((slug, ty, name, core(txt), ev, q, [n]))
        E = [(f'{prefix}{g}_{a}', f'{prefix}{g}_{b}', h, r) for a, b, h, r in extra_edges(g) if a in used and b in used]
        if prev:
            E += [(f'{prefix}{g}_{s}', f'{prefix}{g-1}_{s}', 'h', 'Profundiza la misma habilidad con más autonomía') for s in used if s in prev]
        E += [e for e in CROSS.get(f'{prefix}{g}', []) if e[0].split('_', 1)[1] in used]
        if f'{prefix}{g}' not in done:   # reanudable: no repite bloques ya cargados
            _lib.add(f'{prefix}{g}_', T, E)
        prev = used

TE = [
 (r'^Crear diseños', 'disenar', 'P', 'Diseñar objetos tecnológicos', ['Dibuja su idea a mano alzada', 'Explica qué problema resuelve', 'Considera productos existentes'], '¿Puede {{name}} dibujar un invento simple que resuelva un problema de la casa?'),
 (r'^(Distinguir las tareas|Organizar las tareas|Planificar)', 'planificar', 'P', 'Planificar la elaboración', ['Ordena los pasos', 'Elige materiales y herramientas', 'Considera la seguridad'], 'Antes de construir algo, ¿puede {{name}} decir qué pasos seguirá y qué materiales necesita?'),
 (r'^Elaborar', 'elaborar', 'P', 'Elaborar objetos tecnológicos', ['Mide, corta y une con precisión', 'Usa herramientas de forma segura', 'Elige materiales adecuados'], '¿Puede {{name}} construir algo con cartón y pegamento siguiendo un plan?'),
 (r'^Probar', 'probar_evaluar', 'C', 'Probar y evaluar trabajos', ['Prueba si su objeto funciona', 'Evalúa con criterios', 'Propone mejoras'], 'Cuando algo que construyó no funciona, ¿puede {{name}} explicar por qué y cómo mejorarlo?'),
 (r'software de dibujo', 'software_dibujo', 'P', 'Software de dibujo', ['Usa herramientas de dibujo digital', 'Representa una idea con imágenes', 'Guarda su trabajo'], '¿Puede {{name}} hacer un dibujo en un programa del computador o tablet?'),
 (r'software educativos', 'software_educativo', 'P', 'Software educativo', ['Usa simuladores o libros digitales', 'Navega con propósito', 'Interactúa de forma apropiada'], '¿Usa {{name}} alguna aplicación educativa y puede explicarte para qué sirve?'),
 (r'(presentación|organizar y comunicar)', 'presentar_tic', 'P', 'Presentar y organizar con software', ['Hace una presentación digital', 'Organiza ideas con imágenes y texto', 'Usa hojas de cálculo si corresponde'], '¿Puede {{name}} hacer una presentación digital con imágenes y poco texto?'),
 (r'procesador de textos', 'procesador_textos', 'P', 'Procesador de textos', ['Crea y edita un documento', 'Da formato', 'Guarda su archivo'], '¿Puede {{name}} escribir un documento en el computador, darle formato y guardarlo?'),
 (r'internet', 'internet_segura', 'P', 'Internet con seguridad', ['Busca información con buscadores', 'Evalúa la seguridad de la fuente', 'Cuida su privacidad'], '¿Sabe {{name}} cómo reconocer si una página es confiable y qué datos no debe compartir en internet?'),
]
def te_edges(g):
    return [('planificar', 'disenar', 's', 'Se planifica lo que se diseñó'),
            ('elaborar', 'planificar', 'h', 'Elaborar sigue el plan'),
            ('probar_evaluar', 'elaborar', 'h', 'Se prueba lo que se elaboró'),
            ('presentar_tic', 'procesador_textos', 's', 'Ambos son herramientas para comunicar')]
OR = [
 (r'^(Observar, describir y valorar sus características|Demostrar una valoración positiva)', 'autoconocimiento', 'C', 'Conocerse y valorarse', ['Describe sus características', 'Reconoce fortalezas', 'Se propone mejorar algo'], '¿Puede {{name}} decir tres cosas que hace bien y una que quiere mejorar?'),
 (r'emociones', 'emociones', 'C', 'Reconocer y manejar emociones', ['Nombra emociones', 'Reconoce emociones en otros', 'Usa estrategias para calmarse'], 'Cuando {{name}} siente rabia, ¿puede nombrar la emoción y usar alguna forma de calmarse?'),
 (r'afecto y cariño', 'afecto', 'C', 'Expresiones de afecto', ['Reconoce cómo da y recibe cariño', 'Valora el afecto familiar', 'Da ejemplos de buen trato'], '¿Puede {{name}} decir cómo demuestra cariño a su familia y cómo lo recibe?'),
 (r'sexualidad como expresión', 'sexualidad', 'C', 'Sexualidad, afecto y vínculos', ['Relaciona sexualidad con afecto y respeto', 'Usa lenguaje adecuado', 'Sabe a quién preguntar'], '¿Se siente {{name}} con confianza para hacer preguntas en casa sobre el afecto y las relaciones?'),
 (r'desarrollo afectivo y sexual', 'pubertad', 'C', 'Desarrollo afectivo y pubertad', ['Describe cambios de la pubertad', 'Respeta distintos ritmos de desarrollo', 'Relaciona cambios físicos y afectivos'], '¿Puede {{name}} conversar en casa sobre los cambios de la pubertad con tranquilidad?'),
 (r'conductas protectoras', 'autocuidado', 'P', 'Autocuidado y conductas protectoras', ['Cuida su cuerpo y su intimidad', 'No entrega datos personales a desconocidos', 'Sabe a qué adulto de confianza acudir'], '¿Sabe {{name}} a qué adulto de confianza recurrir si algo lo incomoda o le da miedo?'),
 (r'consumo de drogas', 'prevencion_drogas', 'C', 'Prevención del consumo de drogas', ['Describe causas y consecuencias', 'Identifica factores protectores', 'Propone estrategias para enfrentarlo'], '¿Puede {{name}} decir qué haría si alguien le ofrece cigarros, alcohol u otra droga?'),
 (r'solidaridad y respeto', 'convivencia', 'P', 'Solidaridad, respeto y buen trato', ['Usa formas de buen trato', 'Actúa con empatía', 'Rechaza la violencia y la discriminación'], '¿Cómo reacciona {{name}} si ve que alguien es excluido o maltratado?'),
 (r'[Cc]onflictos', 'conflictos', 'P', 'Resolver conflictos', ['Escucha al otro', 'Describe lo que siente el otro', 'Busca acuerdos'], 'Si {{name}} pelea con un amigo, ¿puede proponer una forma de arreglarlo?'),
 (r'(grupos de pertenencia|Participar)', 'participacion', 'P', 'Participar en la comunidad', ['Participa en su curso y familia', 'Asume responsabilidades', 'Toma decisiones de forma democrática'], '¿Participa {{name}} en tareas de la casa o del curso de forma responsable?'),
 (r'hábitos y actitudes', 'habitos_estudio', 'P', 'Hábitos de estudio', ['Organiza sus útiles y su tiempo', 'Cumple con sus trabajos', 'Pregunta cuando no entiende'], '¿Organiza {{name}} su mochila y sus tareas sin ayuda?'),
]
def or_edges(g):
    return [('conflictos', 'emociones', 's', 'Resolver conflictos exige manejar las emociones'),
            ('conflictos', 'convivencia', 's', 'Se apoya en la empatía y el buen trato'),
            ('pubertad', 'autoconocimiento', 's', 'Conocerse incluye aceptar los cambios'),
            ('prevencion_drogas', 'autocuidado', 'h', 'La prevención es una forma de autocuidado'),
            ('participacion', 'convivencia', 's', 'Participar requiere buena convivencia')]
CROSS = {
 'te1': [('te1_disenar', 'cn1_disenar_instrumentos', 's', 'El diseño de instrumentos también se trabaja en Ciencias')],
 'te3': [('te3_internet_segura', 'le3_biblioteca_investigacion', 's', 'Buscar información se aprende en Lenguaje')],
 'te5': [('te5_presentar_tic', 'ma4_conclusiones_graficos', 's', 'Los gráficos de las hojas de cálculo se estudian en Matemática'),
         ('te5_internet_segura', 'le5_evaluar_fuentes', 's', 'Evaluar fuentes se aprende en Lenguaje')],
 'or1': [('or1_convivencia', 'hi1_actitudes_ciudadanas', 's', 'El respeto se trabaja también en Historia')],
 'or4': [('or4_conflictos', 'hi4_resolver_conflictos', 's', 'Resolver conflictos se trabaja también en Historia')],
 'or5': [('or5_pubertad', 'cn5_celulas', 's', 'El cuerpo humano se estudia en Ciencias')],
 'or6': [('or6_pubertad', 'cn6_pubertad', 's', 'Los cambios de la pubertad se estudian en Ciencias'),
         ('or6_prevencion_drogas', 'cn6_drogas', 's', 'Los efectos de las drogas se estudian en Ciencias')],
}
build('TE', 'te', TE, te_edges)
build('OR', 'or', OR, or_edges)
