import _lib
# Texto específico por curso para los OA que cambian
ESCUCHAR = {1: 'Escuchar cualidades del sonido (altura, timbre, intensidad, duración) y elementos del lenguaje musical (pulsos, acentos, patrones, secciones) y representarlos de distintas formas',
            3: 'Escuchar cualidades del sonido y elementos del lenguaje musical como reiteraciones, contrastes, variaciones, dinámica, tempo, preguntas-respuestas y formas A-AB-ABA, y representarlos',
            5: 'Describir la música escuchada e interpretada según los elementos del lenguaje musical (patrones rítmicos y melódicos, dinámica, tempo, secciones, texturas) y su propósito expresivo'}
CANTAR = {1: 'Cantar al unísono y tocar instrumentos de percusión convencionales y no convencionales',
          3: 'Cantar al unísono y en cánones simples, y tocar instrumentos de percusión, melódicos (metalófono, flauta dulce) y/o armónicos',
          5: 'Cantar al unísono y a más voces, y tocar instrumentos de percusión, melódicos y/o armónicos (guitarra, teclado)'}
CREAR = {1: 'Explorar e improvisar ideas musicales con la voz e instrumentos, usando las cualidades del sonido y el lenguaje musical',
         3: 'Improvisar y crear ideas musicales con un propósito dado, usando las cualidades del sonido y el lenguaje musical',
         5: 'Improvisar y crear ideas musicales con un propósito dado y un adecuado dominio del lenguaje musical'}
CONTEXTO = {1: ('Experiencias musicales en mi vida', 'Identificar y describir experiencias musicales y sonoras en su propia vida'),
            3: ('La música en mi vida y en la sociedad', 'Identificar y describir experiencias musicales en su vida y en la sociedad: celebraciones, reuniones, festividades y situaciones cotidianas'),
            5: ('Música y contexto', 'Explicar la relación entre las obras escuchadas o interpretadas y el contexto en que surgen')}
lvl = lambda g, d: d[1 if g <= 2 else 3 if g <= 4 else 5]
for g in range(1, 7):
    T = [
     ('escuchar_elementos', 'C', 'Cualidades del sonido y lenguaje musical', lvl(g, ESCUCHAR), ['Distingue sonidos agudos y graves, fuertes y suaves', 'Sigue el pulso con el cuerpo', 'Reconoce partes que se repiten en una canción'], f'Al escuchar una canción, ¿puede {{{{name}}}} marcar el pulso con las palmas y decir cuándo suena más fuerte?', [1]),
     ('expresar_musica', 'P', 'Expresar lo que sugiere la música', 'Expresar sensaciones, emociones e ideas que le sugiere la música, usando medios verbales, corporales, musicales y visuales' + (', con creciente elaboración' if g > 2 else ''), ['Describe lo que siente con una música', 'Se mueve o dibuja según la música', 'Relaciona música y emociones'], f'¿Puede {{{{name}}}} decir qué le hace sentir una canción y dibujar o moverse según ella?', [2]),
     ('escuchar_diversidad', 'C', 'Escuchar música de diversos contextos', 'Escuchar abundante música de diversos contextos y culturas: tradición escrita (docta), tradición oral (folclor y pueblos originarios) y música popular', ['Reconoce música folclórica chilena', 'Escucha obras doctas breves', 'Compara músicas de distintos lugares'], f'¿Puede {{{{name}}}} reconocer una cueca o una canción folclórica y decir de dónde es?', [3]),
     ('cantar_tocar', 'P', 'Cantar y tocar instrumentos', lvl(g, CANTAR), ['Canta afinado con el grupo', 'Mantiene el pulso al tocar', 'Toca una melodía simple'], f'¿Puede {{{{name}}}} cantarte una canción o tocar algo en un instrumento que esté aprendiendo?', [4]),
     ('improvisar_crear', 'P', 'Improvisar y crear', lvl(g, CREAR), ['Inventa un ritmo', 'Crea una melodía corta', 'Usa la voz o instrumentos para crear'], f'¿Puede {{{{name}}}} inventar un ritmo con objetos de la casa?', [5]),
     ('presentar', 'P', 'Presentar su trabajo musical', 'Presentar su trabajo musical en forma individual y grupal al curso y la comunidad' + (', con compromiso y responsabilidad' if g in (3, 4) else ', con responsabilidad, dominio y musicalidad' if g > 4 else ''), ['Participa en una presentación', 'Coordina con su grupo', 'Muestra su trabajo con confianza'], f'¿Se anima {{{{name}}}} a mostrar a la familia una canción que preparó?', [6]),
     ('musica_contexto', 'C', lvl(g, CONTEXTO)[0], lvl(g, CONTEXTO)[1], ['Describe música de su vida diaria', 'Relaciona música y celebraciones', 'Explica de dónde viene una música'], f'¿Puede {{{{name}}}} contar en qué momentos de la vida familiar hay música y qué tipo?', [7]),
    ]
    if g >= 3:
        T.append(('reflexionar', 'C', 'Reflexionar sobre sus fortalezas musicales', 'Reflexionar sobre sus fortalezas y lo que puede mejorar al escuchar, interpretar y crear' + (', propio y de otros, con respeto y autocrítica' if g > 4 else ''), ['Dice qué hizo bien', 'Propone qué mejorar', 'Comenta con respeto el trabajo de otros'], f'Después de practicar una canción, ¿puede {{{{name}}}} decir qué le salió bien y qué quiere mejorar?', [8]))
    E = [(f'mu{g}_cantar_tocar', f'mu{g}_escuchar_elementos', 's', 'Interpretar se apoya en escuchar con atención'),
         (f'mu{g}_improvisar_crear', f'mu{g}_escuchar_elementos', 'h', 'Crear usa las cualidades del sonido y el lenguaje musical'),
         (f'mu{g}_presentar', f'mu{g}_cantar_tocar', 'h', 'Se presenta lo que se ha preparado')]
    if g >= 3:
        E.append((f'mu{g}_reflexionar', f'mu{g}_presentar', 's', 'Reflexionar sobre el propio trabajo después de mostrarlo'))
    if g > 1:
        E += [(f'mu{g}_{s}', f'mu{g-1}_{s}', 'h', 'Profundiza la misma habilidad con mayor elaboración')
              for s in ['escuchar_elementos', 'expresar_musica', 'escuchar_diversidad', 'cantar_tocar', 'improvisar_crear', 'presentar', 'musica_contexto']]
    if g > 3:
        E.append((f'mu{g}_reflexionar', f'mu{g-1}_reflexionar', 'h', 'Profundiza la autoevaluación'))
    if g == 3:
        E.append(('mu3_escuchar_elementos', 'cn3_sonido', 's', 'Las características del sonido se estudian en Ciencias'))
    if g == 5:
        E.append(('mu5_musica_contexto', 'hi5_vida_colonial', 's', 'Relacionar obras con su contexto histórico'))
    _lib.add(f'mu{g}_', T, E)
