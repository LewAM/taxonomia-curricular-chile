import _lib
# Por curso: (entorno OA1, lenguaje visual OA2, procedimientos OA3, apreciar OA4, evaluar OA5)
G = {
 1: ('paisaje, animales, plantas, vida cotidiana y familiar, y obras de arte de Chile y el mundo',
     'línea (gruesa, delgada, recta, ondulada, irregular), color (puro, mezclado, fríos y cálidos) y textura (visual y táctil)',
     'dibujo, pintura, collage, escultura y dibujo digital',
     'Observar obras de arte y comunicar oralmente sus primeras impresiones',
     'Explicar sus preferencias frente a su trabajo y el de sus pares usando el lenguaje visual'),
 2: ('la figura humana, paisajes chilenos, personas y patrimonio cultural de Chile, y obras de arte de Chile y el mundo',
     'línea (vertical, horizontal, diagonal, espiral, quebrada), colores primarios y secundarios y formas geométricas',
     'dibujo, pintura, collage, escultura y dibujo digital',
     'Comunicar y explicar lo que sienten y piensan frente a obras de arte',
     'Explicar sus preferencias frente a su trabajo y el de sus pares usando el lenguaje visual'),
 3: ('animales, plantas, fenómenos naturales, creencias de distintas culturas, arte de la Antigüedad, fauvismo, expresionismo y art nouveau',
     'color (frío, cálido y expresivo), textura (en plano y volumen) y forma (real y recreada)',
     'dibujo, pintura, grabado, escultura, técnicas mixtas, artesanía y fotografía',
     'Describir obras de arte y objetos usando el lenguaje visual y expresando lo que sienten',
     'Describir fortalezas y aspectos a mejorar en su trabajo y el de sus pares'),
 4: ('la naturaleza y el paisaje americano, tradiciones y artesanía americana, arte precolombino, muralismo mexicano, naif y surrealismo',
     'líneas de contorno, color (tono y matiz) y forma (figurativa y no figurativa)',
     'dibujo, pintura, grabado, escultura, técnicas mixtas, artesanía y fotografía',
     'Describir obras de arte y objetos usando el lenguaje visual y expresando lo que sienten',
     'Describir fortalezas y aspectos a mejorar aplicando criterios de materiales y procedimientos'),
 5: ('Chile, su paisaje y costumbres en el pasado y el presente, impresionismo, postimpresionismo y diseño',
     'color complementario, formas abiertas y cerradas, y luz y sombra',
     'pintura, escultura, construcción, fotografía, video y diseño',
     'Analizar e interpretar obras de arte y diseño según lenguaje visual, contexto, materiales y estilo',
     'Describir y comparar trabajos propios y de pares: fortalezas, materiales y procedimientos'),
 6: ('el ser humano contemporáneo y la ciudad, el arte contemporáneo y el arte en el espacio público (murales y esculturas)',
     'color (gamas y contrastes) y volumen (lleno y vacío)',
     'pintura, grabado, escultura, instalación y técnicas mixtas',
     'Analizar e interpretar obras de arte y objetos según lenguaje visual, contexto, materiales y estilo',
     'Evaluar críticamente trabajos propios y de pares, considerando la expresión de emociones y problemáticas sociales'),
}
for g, (ent, lv, proc, apr, eva) in G.items():
    T = [
     ('crear_entorno', 'P', 'Crear a partir del entorno', f'Crear trabajos de arte a partir de la observación de {ent}', ['Crea un trabajo inspirado en lo que observó', 'Explica qué observó para crearlo', 'Expresa una idea o emoción propia'], f'¿Puede {{{{name}}}} mostrarte un dibujo o trabajo de arte y contarte qué lo inspiró?', [1]),
     ('lenguaje_visual', 'C', 'Lenguaje visual', f'Experimentar y aplicar elementos del lenguaje visual: {lv}', ['Nombra los elementos que usó', 'Los aplica con intención', 'Reconoce estos elementos en obras'], f'Mirando un cuadro o una ilustración, ¿puede {{{{name}}}} señalar qué colores, líneas o formas usó el artista?', [2]),
     ('materiales_tecnicas', 'P', 'Materiales, herramientas y técnicas', f'Expresar ideas y emociones experimentando con materiales, herramientas y procedimientos como {proc}', ['Elige materiales para su idea', 'Usa herramientas con cuidado', 'Prueba distintas técnicas'], f'¿Puede {{{{name}}}} explicar qué materiales y técnica usó en su último trabajo de arte?', [3]),
     ('apreciar_obras', 'C', 'Apreciar obras de arte', f'{apr}', ['Comenta una obra con vocabulario visual', 'Dice qué siente frente a ella', 'Observa obras chilenas y del mundo'], f'Frente a una obra de arte (en un museo, libro o internet), ¿puede {{{{name}}}} decir qué le hace sentir y por qué?', [4]),
     ('evaluar_trabajos', 'C', 'Comentar trabajos propios y de pares', f'{eva}', ['Comenta trabajos con respeto', 'Usa el lenguaje visual', 'Propone mejoras'], f'¿Puede {{{{name}}}} decir qué le gusta de un trabajo suyo y qué mejoraría?', [5]),
    ]
    E = [(f'ar{g}_evaluar_trabajos', f'ar{g}_lenguaje_visual', 'h', 'Comentar trabajos exige usar el lenguaje visual'),
         (f'ar{g}_crear_entorno', f'ar{g}_materiales_tecnicas', 's', 'Crear se apoya en el manejo de materiales')]
    if g > 1:
        E += [(f'ar{g}_{s}', f'ar{g-1}_{s}', 'h', 'Profundiza la misma habilidad con nuevos temas, elementos y técnicas')
              for s in ['crear_entorno', 'lenguaje_visual', 'materiales_tecnicas', 'apreciar_obras', 'evaluar_trabajos']]
    E += {3: [('ar3_crear_entorno', 'hi3_grecia', 's', 'El arte de la Antigüedad se estudia también en Historia')],
          4: [('ar4_crear_entorno', 'hi4_comparar_civilizaciones', 's', 'El arte precolombino se relaciona con Historia de 4°')],
          5: [('ar5_crear_entorno', 'hi5_patrimonio_colonial', 's', 'Las costumbres de Chile en el pasado se estudian en Historia')]}.get(g, [])
    _lib.add(f'ar{g}_', T, E)
