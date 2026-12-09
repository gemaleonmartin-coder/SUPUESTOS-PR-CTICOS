"""Opciones de las plantillas, versión 2.3.2 (9 de diciembre de 2026): las plantillas para estudiar, sin siglas.

Sobre la versión 2.3 (opciones_plantillas_3.py, que no se toca):
- Las reglas, las notas y los títulos de los huecos se escriben sin siglas: con el nombre completo.
- En los cuadros (el texto del examen), cada norma lleva su título completo la primera vez y cada sigla se define con
  «(en adelante, …)» la primera vez que sale, como en los supuestos. Fuera los «[nombre completo]» y los «…» que
  recortaban criterios, descriptores y normas: los textos van enteros, copiados de los supuestos.
- El Diseño Universal para el Aprendizaje se define en su primera marca de la secuencia (4.2.3), que es donde sale
  por primera vez en los supuestos; en el 4.2.4 ya va como DUA.
- Tabla nueva de siglas: qué significa cada una y en qué apartado se define.
"""
import copy

import opciones_plantillas_3 as O3

TITULOS = copy.deepcopy(O3.TITULOS)
PLANTILLAS = copy.deepcopy(O3.PLANTILLAS)
OPCIONES = copy.deepcopy(O3.OPCIONES)
REGLAS = copy.deepcopy(O3.REGLAS)
ORDEN = list(O3.ORDEN)
CLAVES = list(O3.CLAVES)
ORDEN_31, D101, RD157, LOE = O3.ORDEN_31, O3.D101, O3.RD157, O3.LOE

LEY = 'la Ley Orgánica 2/2006, de Educación, modificada por la Ley Orgánica 3/2020'


def _cambia(x, viejo, nuevo, cuenta):
    if isinstance(x, str):
        if viejo in x:
            cuenta[0] += x.count(viejo)
            return x.replace(viejo, nuevo)
        return x
    if isinstance(x, dict):
        for k in list(x):
            x[k] = _cambia(x[k], viejo, nuevo, cuenta)
        return x
    if isinstance(x, list):
        for i, v in enumerate(x):
            x[i] = _cambia(v, viejo, nuevo, cuenta)
        return x
    if isinstance(x, tuple):
        return tuple(_cambia(v, viejo, nuevo, cuenta) for v in x)
    return x


def C(viejo, nuevo, n=1):
    """Cambia un texto en plantillas, opciones y reglas; comprueba cuántas veces sale."""
    cuenta = [0]
    for datos in (PLANTILLAS, OPCIONES, REGLAS):
        _cambia(datos, viejo, nuevo, cuenta)
    assert cuenta[0] == n if n is not None else cuenta[0] > 0, (viejo, cuenta[0])


# =================================================================================================== reglas
C('Junto a la frase, un dato si lo hay: PIRLS 2021 en Lengua; UNESCO (2024) en inteligencia artificial.',
  'Junto a la frase, un dato si lo hay: el estudio internacional de comprensión lectora PIRLS 2021 en Lengua; el '
  'informe de la UNESCO (2024) en inteligencia artificial.')
C('El párrafo de la LOE va aquí, y nunca en el marco normativo.',
  'El párrafo de la Ley Orgánica de Educación va aquí, y nunca en el marco normativo. Se escribe entera: «Ley Orgánica '
  '2/2006, de 3 de mayo, de Educación (LOE), modificada por la Ley Orgánica 3/2020, de 29 de diciembre (LOMLOE)».')
C('NEAE: solo categorías reales y nombres de pila inventados (Mario y Lucía; en el tema 1, intercambiados). Nunca '
  '«tímido» ni la etiqueta sola.',
  'Necesidades específicas de apoyo educativo: solo categorías reales y nombres de pila inventados (Mario y Lucía; en '
  'el tema 1, intercambiados). Nunca «tímido» ni la etiqueta sola. La primera vez, «necesidades específicas de apoyo '
  'educativo (en adelante, NEAE)», y el trastorno, igual: «(en adelante, TDAH)».')
C('Marco normativo: exactamente tres normas. Real Decreto 157/2022 + Decreto 101/2023 (artículo 7.3, con las áreas '
  'transversales) + instrucciones del área. Cuatro normas, prohibidísimo.',
  'Marco normativo: exactamente tres normas, cada una con su título completo: el Real Decreto 157/2022, el Decreto '
  '101/2023 (artículo 7.3, con las áreas transversales) y las instrucciones del área. Cuatro normas, prohibidísimo.')
C('Sin LOE (va en la introducción) y sin principios pedagógicos (van en la metodología).',
  'Sin la Ley Orgánica de Educación (va en la introducción) y sin principios pedagógicos (van en la metodología).')
C('Corto. Primero, el Decreto 483/2026 que modifica al 328/2010 (artículo 21.3, letras a, b y c).',
  'Corto. Primero, el Decreto 483/2026, de 31 de agosto, que modifica al Decreto 328/2010, de 13 de julio, con los '
  'dos títulos completos y «(en adelante, Decreto 483/2026 que modifica al 328/2010)»; artículo 21.3, letras a, b y c.')
C('Después, el ETCP y el equipo de ciclo; un criterio pedagógico con su ejemplo (el apoyo dentro del aula).',
  'Después, el Equipo Técnico de Coordinación Pedagógica, «(en adelante, ETCP)», y el equipo de ciclo; un criterio '
  'pedagógico con su ejemplo (el apoyo dentro del aula).')
REGLAS['4.1'].insert(2, 'El Equipo de Orientación Educativa y el profesorado de Pedagogía Terapéutica y de Audición y '
                        'Lenguaje, con su nombre completo y «(en adelante, EOE)», «(en adelante, PT)» y «(en adelante, '
                        'AL)»: se definen aquí y valen para el 4.2.4.')
C('Título, efeméride, sesiones y semanas, y ODS.',
  'Título, efeméride, sesiones y semanas, y el Objetivo de Desarrollo Sostenible, con su nombre completo: «el Objetivo '
  'de Desarrollo Sostenible (ODS) 4, Educación de calidad». En el tema 6 ya sale en la introducción.')
C('Sin ristras de siglas.',
  'Sin ristras de siglas: el descriptor, con su código y el nombre entero de su competencia («el descriptor operativo '
  'CCL2 de la competencia en comunicación lingüística»).')
C('Marcas del DUA: pauta 3.1 en la activación, 8.2 en la estructuración y 7.2 en la conclusión.',
  'Marcas del Diseño Universal para el Aprendizaje: pauta 3.1 en la activación, 8.2 en la estructuración y 7.2 en la '
  'conclusión. La primera, con el nombre completo: «(pauta 3.1 del Diseño Universal para el Aprendizaje, en adelante '
  'DUA)»; las otras dos, «(DUA, pauta 8.2)».')
REGLAS['4.2.4'].append('Sus siglas ya están definidas antes: LOMLOE en la introducción, NEAE en la contextualización, '
                       'EOE, PT y AL en el 4.1 y DUA en la primera marca de la secuencia.')

# =================================================================================================== 1. Introducción
C('Bloque de Lengua · párrafo 2: autor del tema y LOE', 'Bloque de Lengua · párrafo 2: autor del tema y Ley Orgánica '
                                                        'de Educación')
C('Bloque general · párrafo 2: autor del tema y LOE', 'Bloque general · párrafo 2: autor del tema y Ley Orgánica de '
                                                      'Educación')
C('el artículo [5|artículo de la LOE] de la', 'el artículo [5|número del artículo] de la')
C('[7|fin, principio u objetivo de la LOE]', '[7|fin, principio u objetivo de la ley]')
C('Artículo de la LOE (bloque de Lengua)', 'Artículo de la Ley Orgánica de Educación (bloque de Lengua)')
C('Fin, principio u objetivo de la LOE (bloque general)', 'Fin, principio u objetivo de la Ley Orgánica de Educación '
                                                          '(bloque general)')

# =================================================================================================== 2. Contexto
C('Los dos perfiles de NEAE (fijos; categorías reales y nombres inventados)',
  'Los dos perfiles de necesidades específicas de apoyo educativo (fijos; categorías reales y nombres inventados)')

# =================================================================================================== 3. Marco
C('Marco normativo. [3|Real Decreto 157/2022: el artículo y lo que dice]. En Andalucía, el ',
  f'Marco normativo. El artículo [3|número del artículo] del {RD157}, [lo que dice el artículo]. En Andalucía, el ')
C('Por último, [5|tercera norma y lo que se toma de ella].',
  'Por último, [5|tercera norma, con su título completo], [lo que se toma de ella].')
C('«Conforme al artículo 6.3 del Real Decreto 157/2022…, la expresión oral se trabaja en todas las áreas, como al '
  'explicar un experimento o justificar un procedimiento matemático». § Tema 17; equivale al artículo 19.2 de la LOMLOE.',
  f'«Conforme al artículo 6.3 del {RD157}, la expresión oral se trabaja en todas las áreas, como al explicar un '
  'experimento o justificar un procedimiento matemático». § Tema 17; equivale al artículo 19.2 de la Ley Orgánica de '
  'Educación.')
C('«El artículo 11.1 del Real Decreto 157/2022 define el currículo como',
  f'«El artículo 11.1 del {RD157}, define el currículo como')
C('**Artículo 10.2, situaciones de aprendizaje.** Para la adquisición y el desarrollo de las competencias clave y de las '
  'competencias específicas, el equipo docente planificará situaciones de aprendizaje.',
  f'**Artículo 10.2, situaciones de aprendizaje.** «Conforme al artículo 10.2 del {RD157}, para la adquisición y el '
  'desarrollo de las competencias clave y de las competencias específicas, el equipo docente planificará situaciones '
  'de aprendizaje».')
C('«el anexo II de la Orden de 30 de mayo de 2023 vincula, en cada área,',
  f'«el anexo II de la {ORDEN_31} (en adelante, Orden de 30 de mayo de 2023), vincula, en cada área,')
C('Tres normas, nunca cuatro: Real Decreto 157/2022 + Decreto 101/2023 + la tercera. La LOE va en la introducción',
  'Tres normas, nunca cuatro: el Real Decreto 157/2022, el Decreto 101/2023 y la tercera, cada una con su título '
  'completo. La Ley Orgánica de Educación va en la introducción')

# =================================================================================================== 4.1
C('La planificación del tiempo escolar y extraescolar, con la actividad complementaria: «… orientan la actividad',
  'La planificación del tiempo escolar y extraescolar, con la actividad complementaria: «orientan la actividad')

# =================================================================================================== 4.2
C('Junto al ODS, un reto del siglo XXI del anexo I del Real Decreto 157/2022, literal (están en el 7.3).',
  'Junto al Objetivo de Desarrollo Sostenible, un reto del siglo XXI del anexo I del Real Decreto 157/2022, literal '
  '(están en las opciones del marco, apartado 3).')

# =================================================================================================== 4.2.1
C('que se valorará mediante el criterio 4.1.a, «leer de manera silenciosa y en voz alta textos escritos y multimodales '
  'sencillos, identificando el sentido global y la información relevante…». Moviliza',
  'que se valorará mediante el criterio 4.1.a, «leer de manera silenciosa y en voz alta textos escritos y multimodales '
  'sencillos, identificando el sentido global y la información relevante, realizando inferencias directas de manera '
  'acompañada y superando la interpretación literal para construir conocimiento». Moviliza')
C('que implica comprender, interpretar y valorar textos…».',
  'que implica comprender, interpretar y valorar textos orales, escritos, signados o multimodales sencillos para '
  'participar activamente en contextos cotidianos y construir conocimiento».')
C('que se valorará mediante el criterio 1.1.a, «…». Moviliza saberes del bloque de vida activa y saludable… Esta '
  'competencia conecta con el descriptor operativo STEM5…, que implica',
  'que se valorará mediante el criterio 1.1.a, «identificar los efectos beneficiosos a nivel físico y mental de la '
  'actividad física, lúdica y deportiva como paso previo para su integración en la vida diaria, analizando situaciones '
  'cotidianas». Moviliza saberes del bloque de vida activa y saludable, como los efectos beneficiosos de un estilo de '
  'vida activo y la responsabilidad personal en el cuidado del cuerpo. Esta competencia conecta con el descriptor '
  'operativo STEM5 de la competencia matemática y competencia en ciencia, tecnología e ingeniería, que implica')
C('Lengua: «…la competencia específica 5,', 'Lengua: «Además, en Lengua Castellana y Literatura se trabaja la '
                                           'competencia específica 5,')
C('Matemáticas: «…la competencia específica 2,', 'Matemáticas: «Además, en Matemáticas se trabaja la competencia '
                                                 'específica 2,')
C('«…la competencia específica 8,', '«Además, en Matemáticas se trabaja la competencia específica 8,')

# =================================================================================================== 4.2.2
C('Ejemplo de DUA: cómo se lleva a la propuesta', 'Ejemplo del Diseño Universal para el Aprendizaje: cómo se lleva a la '
                                                  'propuesta')
C('el KPSI o el Q-sort al comenzar', 'el cuestionario de conocimientos previos KPSI o el Q-sort al comenzar',
  n=None)
C('(herramienta de evaluación y de DUA,', '(herramienta de evaluación y del Diseño Universal para el Aprendizaje,')
C('§ Consideración 7.2 del DUA 3.0.', '§ Consideración 7.2 del Diseño Universal para el Aprendizaje, versión 3.0.')
C('§ Consideración 7.3, nueva en el DUA 3.0.', '§ Consideración 7.3, nueva en la versión 3.0 del Diseño Universal para '
                                              'el Aprendizaje.')
C('**Aprendizaje-servicio (ApS).**', '**Aprendizaje-servicio.**')
C('**Aprendizaje basado en proyectos (ABP).**', '**Aprendizaje basado en proyectos.**')
C('como varias IA o Canva', 'como varias herramientas de inteligencia artificial o Canva')

# =================================================================================================== 4.2.3 y 4.2.4
C('Las cinco fases, con su marca del DUA', 'Las cinco fases, con su marca del Diseño Universal para el Aprendizaje')
C('[qué se hace] (DUA, pauta 3.1).', '[qué se hace] (pauta 3.1 del Diseño Universal para el Aprendizaje, en adelante '
                                    'DUA).')
C('dispone que las medidas se rijan por los principios del Diseño Universal para el Aprendizaje (en adelante, DUA). '
  'Siguiendo su versión 3.0', 'dispone que las medidas se rijan por los principios del DUA. Siguiendo su versión 3.0')

# =================================================================================================== siglas
# Sigla o nombre corto · qué significa · dónde se define (con «en adelante») o cómo se escribe
SIGLAS = [
    ['LOE', 'Ley Orgánica 2/2006, de 3 de mayo, de Educación', '1. Introducción, en el párrafo de la ley'],
    ['LOMLOE', 'Ley Orgánica 3/2020, de 29 de diciembre, que modifica la anterior', '1. Introducción, en la misma '
                                                                                   'frase'],
    ['LEA', 'Ley 17/2007, de 10 de diciembre, de Educación de Andalucía', '1. Introducción (solo en el tema 1)'],
    ['IA', 'inteligencia artificial', '1. Introducción (tema 6): «la inteligencia artificial (en adelante, IA)»'],
    ['PIRLS, OCDE y UNESCO', 'estudio internacional de comprensión lectora; Organización para la Cooperación y el '
                             'Desarrollo Económicos; Organización de las Naciones Unidas para la Educación, la Ciencia y '
                             'la Cultura', '1. Introducción, en el dato: se escriben tal cual, como en tus supuestos'],
    ['AMPA y CEIP', 'asociación de madres y padres del alumnado; colegio de educación infantil y primaria',
     '2. Contextualización: se escriben tal cual, como en tus supuestos'],
    ['NEAE', 'necesidades específicas de apoyo educativo', '2. Contextualización: «(en adelante, NEAE)»'],
    ['TDAH', 'trastorno por déficit de atención e hiperactividad', '2. Contextualización: «(en adelante, TDAH)»'],
    ['Decreto 101/2023', D101, '3. Marco normativo: «(en adelante, Decreto 101/2023)»'],
    ['Orden de 30 de mayo de 2023', ORDEN_31, '3. Marco normativo, si es la tercera norma; si no, 4.2.1: «(en '
                                              'adelante, Orden de 30 de mayo de 2023)»'],
    ['Decreto 483/2026 que modifica al 328/2010', 'Decreto 483/2026, de 31 de agosto, que modifica al Decreto '
                                                  '328/2010, de 13 de julio (los dos títulos, enteros, en la plantilla)',
     '4.1: «(en adelante, Decreto 483/2026 que modifica al 328/2010)»'],
    ['ETCP', 'Equipo Técnico de Coordinación Pedagógica', '4.1: «(en adelante, ETCP)»'],
    ['EOE', 'Equipo de Orientación Educativa', '4.1: «(en adelante, EOE)»'],
    ['PT', 'Pedagogía Terapéutica (el profesorado de)', '4.1: «(en adelante, PT)»'],
    ['AL', 'Audición y Lenguaje (el profesorado de)', '4.1: «(en adelante, AL)»'],
    ['ODS', 'Objetivo de Desarrollo Sostenible', '4.2: «el Objetivo de Desarrollo Sostenible (ODS) 4, Educación de '
                                                 'calidad» (en el tema 6, en la introducción)'],
    ['CCL2, STEM5…', 'código del descriptor operativo, siempre con el nombre de su competencia', '4.2.1: «el '
                                                                                             'descriptor operativo CCL2 '
                                                                                             'de la competencia en '
                                                                                             'comunicación lingüística»'],
    ['DUA', 'Diseño Universal para el Aprendizaje', '4.2.3, en la primera marca: «(pauta 3.1 del Diseño Universal para '
                                                    'el Aprendizaje, en adelante DUA)»'],
    ['CAST', 'la organización autora de las pautas del Diseño Universal para el Aprendizaje (Center for Applied Special '
             'Technology)', '4.2.4: es la autora, se cita «(CAST, 2024)»'],
]
DESCRIPTORES = {
    'CCL': 'comunicación lingüística', 'CP': 'plurilingüe', 'STEM': 'matemática y en ciencia, tecnología e ingeniería',
    'CD': 'digital', 'CPSAA': 'personal, social y de aprender a aprender', 'CC': 'ciudadana', 'CE': 'emprendedora',
    'CCEC': 'conciencia y expresión culturales',
}
AREAS = {'CMN': 'Conocimiento del Medio', 'LCL': 'Lengua', 'MAT': 'Matemáticas', 'EAR': 'Educación Artística'}
BLOQUES = {
    'CMN': {'A': 'Cultura científica', 'B': 'Tecnología y digitalización', 'C': 'Sociedades y territorios'},
    'LCL': {'A': 'Las lenguas y sus hablantes', 'B': 'Comunicación', 'C': 'Educación literaria',
            'D': 'Reflexión sobre la lengua'},
    'MAT': {'A': 'Sentido numérico', 'B': 'Sentido de la medida', 'C': 'Sentido espacial', 'D': 'Sentido algebraico',
            'E': 'Sentido estocástico', 'F': 'Sentido socioafectivo'},
    'EAR': {'A': 'Recepción y análisis', 'B': 'Creación e interpretación'},
}
BLOQUES['EAR'].update({'C': 'Artes plásticas, visuales y audiovisuales', 'D': 'Música y artes escénicas y performativas'})


# =================================================================================================== ejemplos
# Petición de Gem (9 de diciembre de 2026): «ponme los ejemplos de ideas por bloque (general, Lengua, Matemáticas,
# Conocimiento del Medio y Artística) y los ejemplos que ya había en la versión que te di los dejas».
# 1) Se recupera todo lo que la versión 2.2.5 (opciones_plantillas_2.py) tenía en cada hueco y la 2.3 dejó fuera: va
#    tal cual, con «De la versión 2.2.5 ·» delante y sin siglas. Si choca con una regla nueva, lleva un aviso.
# 2) Se añaden ejemplos de Matemáticas, Conocimiento del Medio y Educación Artística. Fuentes: tu tema 12, tus libretas,
#    la «Bibliografía por temas» de la programación, los criterios del BOJA y los descriptores del Real Decreto 157/2022.
#    Lo que no sale de tus temas va marcado («nueva», «idea a partir del título») para que lo compruebes.
import opciones_plantillas_2 as O2


def _hojas(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from _hojas(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from _hojas(v)


_EN_23 = set(_hojas(O3.OPCIONES)) | set(_hojas(O3.PLANTILLAS))
SIN_SIGLAS_225 = [
    ('**TDAH.**', '**Trastorno por déficit de atención e hiperactividad.**'),
    ('trastorno por déficit de atención e hiperactividad (TDAH)', 'trastorno por déficit de atención e hiperactividad'),
    ('TDAH', 'trastorno por déficit de atención e hiperactividad'),
    ('medidas del DUA', 'medidas del Diseño Universal para el Aprendizaje'),
    ('aprovechan el DUA', 'aprovechan el Diseño Universal para el Aprendizaje'),
    ('BOJA n.º 57', 'Boletín Oficial de la Junta de Andalucía n.º 57'),
    ('§ Gancho de T2 lectura.', '§ Gancho de los supuestos de lectura.'),
    ('(T5a)', '(supuestos de escuela rural)'),
    ('§ T2 lengua; T1 comunicación.', '§ Lengua y comunicación.'),
    ('§ T2 lengua oral.', '§ Lengua oral.'),
    ('§ T3, solo si se domina', '§ Supuestos de atención a la diversidad, solo si se domina'),
    ('(T2a)', '(supuestos de lectura)'),
    ('(T2b)', '(supuestos de resolución de problemas)'),
    ('«LOE, 16.2»', '«Ley Orgánica de Educación, artículo 16.2»'),
]


def _sin_siglas(t):
    for a, b in SIN_SIGLAS_225:
        t = t.replace(a, b)
    return t


def v225(clave, n, aviso=None):
    """Lo que la versión 2.2.5 tenía en ese hueco y la 2.3 dejó fuera, tal cual (solo sin siglas)."""
    ops = []
    for op in O2.OPCIONES[clave][n]['ops']:
        lista = [_sin_siglas(e) for e in (op[2] if len(op) > 2 else []) if e not in _EN_23]
        if op[1] in _EN_23 and not lista:
            continue
        texto = 'De la versión 2.2.5 · ' + _sin_siglas(op[1])
        if aviso and aviso[0] in op[1]:
            texto += ' ' + aviso[1]
        nivel = 'C' if op[0] == '1' else op[0]       # la 1.ª opción sigue siendo la de la versión nueva
        ops.append((nivel, texto, lista) if len(op) > 2 else (nivel, texto))
    assert ops, (clave, n)
    return ops


def anade(clave, n, ops, antes_de=None):
    """Añade opciones a un hueco; con antes_de, delante de la primera opción que empieza así."""
    lista = OPCIONES[clave][n]['ops']
    if antes_de is None:
        lista.extend(ops)
        return
    i = next(k for k, op in enumerate(lista) if op[1].startswith(antes_de))
    lista[i:i] = ops


# ----------------------------------------------------------------------------------------------- 1. Introducción
REGLAS['1'][0] = ('Una frase célebre de tus temas y un solo autor del tema, de 2018 en adelante. Nunca dos frases ni dos '
                  'autores. Los ejemplos van por bloques: general, Lengua, Matemáticas, Conocimiento del Medio y '
                  'Educación Artística.')
C('Bloque de Lengua · párrafo 2: autor del tema y Ley Orgánica de Educación',
  'Bloque de áreas (Lengua, Matemáticas, Conocimiento del Medio y Educación Artística) · párrafo 2: autor del tema y Ley '
  'Orgánica de Educación')
C('[4|autor del tema de Lengua, de 2018 en adelante]', '[4|autor del tema del área, de 2018 en adelante]')
C('Artículo de la Ley Orgánica de Educación (bloque de Lengua)', 'Artículo de la Ley Orgánica de Educación (bloque de '
                                                               'áreas)')
OPCIONES['1'][4]['titulo'] = 'Autor del tema del área (sí o sí; de 2018 en adelante)'

JOHNSON, ROUSSEAU, SENECA, CULKIN, PINKER, COMER, DE_LA_LIBRETA = OPCIONES['1'][1]['ops']
OPCIONES['1'][1] = {'titulo': 'Frase célebre (de tus temas; sin año) y su glosa, por bloques', 'ops': [
    ROUSSEAU, SENECA, CULKIN,
    ('C', '**Bloque general, educación y vida.** «La educación no es preparación para la vida; la educación es la vida '
          'en sí misma», como defendía John Dewey. Glosa: «Dewey entendía la escuela como un proceso de vida y no como '
          'una preparación para la vida futura». § De tu libreta definitiva: resume una idea de Dewey de 1897, por eso '
          '«como defendía» y no «escribió».'),
    (JOHNSON[0], JOHNSON[1].replace('**Lengua.**', '**Lengua, temas 14, 15 y 16.**')),
    (PINKER[0], PINKER[1].replace('**Lengua oral.**', '**Lengua, tema 17 (oralidad).**')),
    (COMER[0], COMER[1].replace('**Comunidad y relación.**', '**Lengua, tema 18 (comunidad y relación).**')),
    ('C', '**Matemáticas.** «El libro de la naturaleza está escrito en lengua matemática», como sostenía Galileo Galilei. '
          'Glosa: «Galileo presentaba así las matemáticas como la lengua que permite leer el mundo». § Nueva: no sale en '
          'tus temas ni en tus libretas. Es la forma breve con que se cita su idea de El ensayador (1623), por eso «como '
          'sostenía» y no «escribió». Si tu tema de Matemáticas trae otra, usa la tuya.'),
    ('C', '**Matemáticas y ciencias, retos de descubrimiento.** «Cada vez que se le enseña prematuramente a un niño algo '
          'que hubiera podido descubrir por sí mismo, se le impide inventarlo y, en consecuencia, entenderlo '
          'completamente», como se atribuye a Jean Piaget. Glosa: «Piaget defendía así que el alumnado comprende de '
          'verdad lo que descubre por sí mismo». § De tu libreta definitiva (estrategias metodológicas). Es atribuida: '
          '«como se atribuye a Piaget», no «escribió».'),
    ('C', '**Conocimiento del Medio, ciencias de la naturaleza.** «Si un niño ha de mantener vivo su innato sentido del '
          'asombro sin ese don de las hadas, necesita la compañía de por lo menos un adulto que pueda compartirlo, redescubriendo con él la '
          'alegría, la emoción y el misterio del mundo en que vivimos», escribió Rachel Carson. Glosa: «Con esta '
          'reflexión de El sentido del asombro, la bióloga situaba la curiosidad en el origen de la ciencia». § Nueva: no '
          'sale en tus temas, y la traducción varía. Si tu tema trae otra, usa la tuya.'),
    ('C', '**Conocimiento del Medio, historia y patrimonio.** «La historia es testigo de los tiempos, luz de la verdad, '
          'vida de la memoria, maestra de la vida», escribió Cicerón. Glosa: «Con estas palabras de Sobre el orador, '
          'Cicerón defendía que conocer el pasado ayuda a comprender el presente». § Nueva: no sale en tus temas. Sirve '
          'para historia, patrimonio y cultura andaluza.'),
    ('1', '**Educación Artística, temas 12 y 13.** «El arte no reproduce lo visible, sino que hace visible», escribió '
          'Paul Klee. Glosa, la de tu tema 12: «Conectando con la idea de Klee, el área de Educación Artística va más '
          'allá de reproducir la realidad, enseñando al alumnado a interpretar su entorno y expresar aquello que no se '
          'percibe a simple vista». § Es la frase de tu tema 12.'),
    ('C', '**Educación Artística, otra.** «Las artes enseñan a la infancia que los problemas pueden tener más de una '
          'solución y que las preguntas pueden tener más de una respuesta», como señalaba Elliot Eisner. § Cierra la '
          'conclusión de tu tema 12. En el supuesto, o esta o la de Klee: nunca las dos.'),
    DE_LA_LIBRETA,
] + v225('7.1', 1, aviso=('Citas literales verificadas', '§ Sirven para la frase del párrafo 1.'))}
# lo recuperado del antiguo hueco 1 se reparte: los datos, al hueco del dato; la pregunta, al de la pregunta
_rec = OPCIONES['1'][1]['ops']
_datos = [op for op in _rec if op[1].startswith('De la versión 2.2.5 · ') and op[0] in '1C' and 'Pregunta' not in op[1]]
_preg = [op for op in _rec if op[1].startswith('De la versión 2.2.5 · Pregunta')]
OPCIONES['1'][1]['ops'] = [op for op in _rec if op not in _datos and op not in _preg]
assert len(_datos) == 4 and len(_preg) == 1, (len(_datos), len(_preg))

anade('1', 2, [
    ('C', '**Matemáticas y Conocimiento del Medio.** «en el estudio internacional de matemáticas y ciencias TIMSS 2023, '
          'el alumnado español de cuarto de Primaria obtuvo 498 puntos en matemáticas y 504 en ciencias, por debajo de '
          'sus resultados de 2019 (502 y 511)». § Es el equivalente de PIRLS para estas áreas. Cifras del informe '
          'español del Ministerio (diciembre de 2024): compruébalas antes de estudiarlas. La de Andalucía no la he '
          'podido comprobar, así que no va.'),
    ('D', '**Educación Artística.** En tus fuentes no hay dato: se pasa directamente a la pregunta, como permite la '
          'regla.'),
] + _datos)
anade('1', 3, [
    ('C', '**Matemáticas.** Con la frase de Galileo: «Si el mundo está escrito en lengua matemática, ¿cuántos estudiantes '
          'terminan Primaria sabiendo leerlo?». Con el dato de TIMSS, la de tu libreta: «¿Cómo esperar que el alumnado '
          'resuelva problemas si no comprende sus enunciados?».'),
    ('C', '**Conocimiento del Medio.** Con Carson: «Si el asombro es el punto de partida de la ciencia, ¿qué queda de él '
          'cuando la ciencia se reduce a definiciones para memorizar?». Con Cicerón: «Y si la historia es maestra de la '
          'vida, ¿qué aprende el alumnado de la de su propio pueblo?».'),
    ('C', '**Educación Artística.** Con Klee: «Si el arte hace visible lo invisible, ¿qué deja ver el alumnado cuando, en '
          'lugar de copiar un modelo, crea el suyo?».'),
] + _preg)
anade('1', 4, [
    ('1', '**Educación Artística, tema 12 (el tuyo).** «Siguiendo esta idea, Blanco y Cidrás (2022) plantean el dibujo '
          'como un lenguaje espontáneo al ser humano, mediante el cual el alumnado puede jugar, crear y compartir su '
          'mirada sobre el mundo». § Copiado de tu tema 12; también vale para el 13.'),
    ('C', '**Educación Artística, proyectos.** «Jové (2025) propone proyectos de indagación que despierten la curiosidad '
          'y favorezcan el aprendizaje mediante prácticas artísticas contemporáneas». § De tu tema 12.'),
    ('C', '**Matemáticas, temas 20 a 25.** «Siguiendo esta idea, Alsina (2019) propone un itinerario didáctico que parte '
          'de contextos informales, como las situaciones de la vida cotidiana, los materiales manipulativos y los '
          'juegos, pasa por contextos intermedios, como los recursos literarios y tecnológicos, y llega a los formales, '
          'con las representaciones gráficas y simbólicas». § Itinerarios didácticos para la enseñanza de las '
          'matemáticas (6-12 años), en la bibliografía de los temas 20 a 25. Compruébala con tu tema.'),
    ('D', '**Matemáticas, tema 20.** Beltrán-Pellicer (2026), Matemáticas para Taeko. Cómo se aprenden (y se deberían '
          'enseñar) las matemáticas. § Solo tengo el título: escribe su idea cuando tengas tu tema 20.'),
    ('C', '**Conocimiento del Medio, ciencias (temas 7, 9 y 10).** Jiménez (2022), Modelizar en las clases de ciencias: '
          'el alumnado aprende ciencias construyendo y revisando modelos de los fenómenos que observa; o Cantó (2026), '
          'Didáctica de las ciencias experimentales: panorama, avances, retos y perspectivas para la mejora de la '
          'educación científica. § La idea sale del título: compruébala con tu tema.'),
    ('C', '**Conocimiento del Medio, geografía e historia (temas 7, 8 y 9).** Granados (2021), Enseñar y aprender '
          'geografía para un mundo sostenible, o Arias y Egea (2022), Didáctica de Geografía e Historia en Educación '
          'Primaria. § Idea a partir del título: compruébala con tu tema.'),
    ('D', '**Conocimiento del Medio, ciudadanía (tema 11).** Domínguez (2022), 8 ideas clave: Educación ciudadana. Un '
          'enfoque competencial. § Idea a partir del título.'),
])
anade('1', 5, [
    ('1', '**Educación Artística (tu tema 12).** **16.2.** «fija como finalidad de la Educación Primaria facilitar, entre '
          'otros, los aprendizajes del sentido artístico, la creatividad y la afectividad».'),
    ('C', '**Matemáticas.** **16.2.** «fija como finalidad de la Educación Primaria facilitar, entre otros, los '
          'aprendizajes del cálculo».'),
    ('C', '**Conocimiento del Medio.** **16.2.** «fija como finalidad de la Educación Primaria facilitar, entre otros, la '
          'adquisición de nociones básicas de la cultura»; o **19.2.**, «dispone que el fomento de la creatividad, del '
          'espíritu científico y del emprendimiento se trabaje en todas las áreas».'),
] + v225('7.1', 3)[:1])
_lit = OPCIONES['1'][5]['ops'][-1]
OPCIONES['1'][5]['ops'][-1] = ('D', _lit[1].replace('El del área eje, copiado tal cual:', 'el objetivo del artículo 17 '
                                                    'del área eje, literal, para estudiarlo (en el supuesto, desarrollado '
                                                    'con tus palabras):'), _lit[2])
anade('1', 7, [(op[0] if op[0] != '1' else 'C', op[1] + ('' if 'Si ningún' in op[1] or 'principio' in op[1] else
                                                         ' § Literales, para estudiarlos; en el supuesto, con tus '
                                                         'palabras.'), *op[2:])
               for op in v225('7.1', 3)[1:]])

# ----------------------------------------------------------------------------------------------- 2. Contexto
anade('2', 2, [
    ('C', 'Por bloque, ya con sustantivo (propuestas):', [
        '**Conocimiento del Medio.** «el impulso de la indagación científica a partir de la observación y la '
        'experimentación en el entorno»',
        '**Educación Artística.** «la promoción de la expresión artística y del conocimiento del patrimonio cultural '
        'andaluz»']),
] + v225('7.2', 2, aviso=('Una de las cuatro', '(En el supuesto, pásala a sustantivo con el truco de abajo.)'))
      + [], antes_de='Truco')
for _i, _op in enumerate(OPCIONES['2'][2]['ops']):
    if _op[1].startswith('De la versión 2.2.5 · Otras, inventables'):
        OPCIONES['2'][2]['ops'][_i] = (_op[0], _op[1] + ' (En el supuesto, en sustantivo.)', _op[2])
anade('2', 3, [
    ('C', '**Si es de Conocimiento del Medio** (propuesta). «reducir el consumo de agua y de papel del centro con la '
          'implicación de toda la comunidad educativa»'),
    ('C', '**Si es de Educación Artística** (propuesta). «aumentar la participación del alumnado en la vida cultural del '
          'centro y del entorno»'),
])
anade('2', 5, v225('7.2', 5))
OPCIONES['2'][5]['titulo'] = 'Fortaleza o interés del grupo (y, si cabe, su cohesión según el sociograma)'
anade('2', 6, v225('7.2', 7, aviso=('un alumno tímido', 'Ojo: en el supuesto, nunca «tímido».')))

# ----------------------------------------------------------------------------------------------- 3. Marco
anade('3', 1, [
    ('C', 'Para los demás bloques (propuestas):', [
        'organizar un mercadillo solidario moviliza saberes de Matemáticas y de Conocimiento del Medio § Matemáticas.',
        'investigar el agua del río del pueblo moviliza saberes de Conocimiento del Medio y de Matemáticas '
        '§ Conocimiento del Medio.',
        'montar un museo efímero en la casa de la cultura moviliza saberes de Educación Artística y de Lengua '
        '§ Educación Artística.']),
])
anade('3', 2, [
    ('1', '**Matemáticas, Conocimiento del Medio y Educación Artística.** El mismo de bloque general, Sánchez y Ariza '
          '(2026): sale en la bibliografía de tus temas 7, 12 y 20, y tu tema 12 lo usa así: «pone en práctica uno de '
          'los principios didácticos que defienden Sánchez y Ariza (2026), la conexión del aula con la vida». Cierres '
          '(propuestas):', [
              '«como al calcular precios y cambios en un mercadillo solidario» § Matemáticas.',
              '«como al analizar el agua del río de su localidad» § Conocimiento del Medio.',
              '«como al exponer sus obras ante el público de la casa de la cultura» § Educación Artística.']),
    ('C', 'Si prefieres un autor propio del área (nunca el mismo que en la introducción):', [
        '**Matemáticas.** Alsina (2019) y su itinerario de los contextos informales a los formales (ver la '
        'introducción, hueco 4).',
        '**Conocimiento del Medio.** Jiménez (2022), modelizar en las clases de ciencias, o Granados (2021), la '
        'geografía para un mundo sostenible (idea a partir del título).',
        '**Educación Artística.** Jové (2025), proyectos de indagación con prácticas artísticas contemporáneas (de tu '
        'tema 12).']),
], antes_de='Una tercera frase')
anade('3', 3, v225('7.3', 2))
anade('3', 5, [
    ('C', f'**Conocimiento del Medio** (no tiene instrucciones propias). «Por último, la {ORDEN_31} (en adelante, Orden '
          'de 30 de mayo de 2023), en su anexo II, orienta el área de Conocimiento del Medio Natural, Social y Cultural '
          'hacia la indagación sobre el entorno y la actuación sostenible». § Si hay lectura, mejor las instrucciones '
          'de lectura.'),
    ('C', f'**Educación Artística** (no tiene instrucciones propias). «Por último, el anexo II de la {ORDEN_31} (en '
          'adelante, Orden de 30 de mayo de 2023), fija como finalidad del área que el alumnado conozca y disfrute las '
          'manifestaciones culturales y artísticas de su entorno y desarrolle su identidad, su gusto estético y su '
          'sentido crítico». § De tu tema 12.'),
], antes_de='Una resolución')
anade('3', 5, v225('7.3', 3), antes_de='Una resolución')

# ----------------------------------------------------------------------------------------------- 4.1
anade('4.1', 1, v225('7.5', 1, aviso=('La que justifica', '§ El acuerdo del equipo técnico puede nacer de ella.')))
anade('4.1', 3, v225('7.5', 4, aviso=('revisar si las medidas', '§ Para la reunión con orientación, si el enunciado '
                                                                 'trae otro perfil.'))
      + v225('7.5', 5) + v225('7.5', 6) + v225('7.5', 7) + v225('7.5', 8))
anade('4.1', 4, v225('7.5', 11))
anade('4.1', 5, v225('7.5', 9) + v225('7.5', 10))

# ----------------------------------------------------------------------------------------------- 4.2.1
anade('4.2.1', 1, [(op[0] if op[0] != '1' else 'D', op[1].replace('El del área eje:', 'el objetivo del área eje, '
                                                                  'literal, para estudiarlo (en el supuesto, uno solo '
                                                                  'y con tus palabras):'), *op[2:])
                   for op in v225('7.7', 1)])
anade('4.2.1', 2, [
    ('C', 'Modelo de Matemáticas: «en Matemáticas se centra en la competencia específica 2, resolver situaciones '
          'problematizadas aplicando diferentes estrategias y formas de razonamiento, que se valorará mediante el '
          'criterio 2.1.a, «comparar, comenzar a seleccionar y emplear entre diferentes estrategias para resolver un '
          'problema tomando decisiones, aplicándose en la resolución y justificando la estrategia seleccionada». '
          'Moviliza saberes del bloque de sentido numérico, como las estrategias para reconocer qué operaciones simples '
          'o combinadas son útiles para resolver situaciones problematizadas. Esta competencia conecta con el '
          'descriptor operativo STEM1 de la competencia matemática y competencia en ciencia, tecnología e ingeniería, '
          'que implica utilizar, de manera guiada, algunos métodos inductivos y deductivos propios del razonamiento '
          'matemático en situaciones conocidas, y seleccionar y emplear algunas estrategias para resolver problemas '
          'reflexionando sobre las soluciones obtenidas». § Criterio del BOJA y descriptor del Real Decreto 157/2022, '
          'literales.'),
    ('C', 'Modelo de Conocimiento del Medio: «en Conocimiento del Medio Natural, Social y Cultural se centra en la '
          'competencia específica 6, identificar las causas y consecuencias de la intervención humana en el entorno '
          'para actuar de forma sostenible, que se valorará mediante el criterio 6.1.a, «identificar estilos de vida '
          'sostenible y consecuentes con el respeto, los cuidados y la protección de las personas y del planeta, a '
          'partir del análisis crítico de la intervención humana en el entorno». Moviliza saberes del bloque de '
          'sociedades y territorios, como los hábitos de vida sostenible, la huella ecológica y la necesidad de reducir, '
          'reutilizar y reciclar. Esta competencia conecta con el descriptor operativo CC4 de la competencia ciudadana, '
          'que implica comprender las relaciones sistémicas entre las acciones humanas y el entorno, e iniciarse en la '
          'adopción de estilos de vida sostenibles, para contribuir a la conservación de la biodiversidad desde una '
          'perspectiva tanto local como global». § Criterio del BOJA y descriptor del Real Decreto 157/2022, '
          'literales.'),
    ('C', 'Modelo de Educación Artística (el de tu tema 12): «en Educación Artística se centra en la competencia '
          'específica 3, expresar y comunicar de manera creativa ideas, sentimientos y emociones, que se valorará '
          'mediante el criterio 3.3.a, «utilizar distintas posibilidades expresivas propias de las manifestaciones '
          'artísticas y culturales andaluzas a través de su aplicación práctica, respetando y valorando las '
          'producciones tanto propias como ajenas». Moviliza saberes del bloque de música y artes escénicas y '
          'performativas, como las técnicas básicas dramáticas y dancísticas y la improvisación guiada y creativa. Esta '
          'competencia conecta con el descriptor operativo CCEC3 de la competencia en conciencia y expresión '
          'culturales, que implica expresar ideas, opiniones, sentimientos y emociones de forma creativa y con una '
          'actitud abierta e inclusiva, empleando distintos lenguajes artísticos y culturales, integrando su propio '
          'cuerpo, interactuando con el entorno y desarrollando sus capacidades afectivas». § Criterio del BOJA y '
          'descriptor del Real Decreto 157/2022, literales.'),
], antes_de='La del área eje')
anade('4.2.1', 3, [
    ('C', 'Conocimiento del Medio: «Además, en Conocimiento del Medio Natural, Social y Cultural se trabaja la '
          'competencia específica 6, identificar las causas y consecuencias de la intervención humana para actuar de '
          'forma sostenible».'),
] + v225('7.7', 3), antes_de='Matemáticas 8')

# ----------------------------------------------------------------------------------------------- sin siglas (resto)
C('§ Programación, UDP 4.', '§ Programación, unidad didáctica 4.')
C('§ Como en la UDP 5.', '§ Como en la unidad didáctica 5 de la programación.')
C('el de incendios de la UDP 4', 'el de incendios de la unidad didáctica 4 de la programación')
C('§ Criterio del BOJA y descriptor del Real Decreto 157/2022, literales.',
  '§ Criterio (anexo II de la Orden de 30 de mayo de 2023) y descriptor (anexo I del Real Decreto 157/2022), literales.',
  n=3)
SIGLAS[4] = ['PIRLS, TIMSS, OCDE y UNESCO', 'estudios internacionales de comprensión lectora (PIRLS) y de matemáticas '
             'y ciencias (TIMSS); Organización para la Cooperación y el Desarrollo Económicos; Organización de las '
             'Naciones Unidas para la Educación, la Ciencia y la Cultura', '1. Introducción, en el dato: se escriben '
                                                                           'tal cual, como en tus supuestos']

# ----------------------------------------------------------------------------------------------- ejemplos por bloque
# Página resumen de las plantillas: lo que se estudia una vez y sirve para todos los supuestos del bloque.
# (bloque, área para el color o None, filas [qué, ejemplo])
POR_BLOQUE = [
    ('Bloque general (temas 1 a 6)', None, [
        ['Frase', 'Rousseau (tema 1), Séneca (tema 2) o Culkin (tema 6); de comodín, la idea de Dewey: «la educación es '
                  'la vida en sí misma».'],
        ['Dato', 'UNESCO (2024) en inteligencia artificial: los modelos de lenguaje asocian a las mujeres con el hogar. '
                 'PISA 2022, solo como contexto (quince años).'],
        ['Pregunta', '«¿Juega hoy la infancia como jugaban sus abuelos?» (tema 1).'],
        ['Autor del tema', 'Papalia y Martorell (2021), tema 1; López (2020), tema 2; Gómez (2026), tema 6.'],
        ['Ley Orgánica de Educación', 'Un fin o un principio: artículo 2.1.a (desarrollo), 2.1.c (convivencia) o 2.1.l '
                                      '(sociedad digital) y 1.l (igualdad).'],
        ['Marco teórico', 'Moya y Luengo (2023) + Sánchez y Ariza (2026), la conexión del aula con la vida.'],
        ['Tercera norma', 'Orden de 30 de mayo de 2023 (artículo 3 o anexo II), con su título completo; en lo digital, '
                          'la Orden de 29 de marzo de 2021.'],
        ['Objetivo de etapa', 'k) salud (tema 1), c) conflictos (tema 2) o i) tecnología (tema 6), desarrollado.'],
        ['Competencia principal', 'La del área eje: Educación Física 1, estilo de vida activo y saludable (tema 1).'],
    ]),
    ('Lengua (temas 14 a 19)', 'LCL', [
        ['Frase', 'Johnson, «el lenguaje es el vestido del pensamiento» (14, 15 y 16); Pinker (17); Comer (18).'],
        ['Dato', 'PIRLS 2021: España, 521; Unión Europea, 528; OCDE, 533; Andalucía, 523.'],
        ['Pregunta', '«Si el lenguaje viste las ideas, ¿qué ocurre cuando ese vestido no le sirve a todo el mundo?»'],
        ['Autor del tema', 'Cassany et al. (2019): la lengua permite interpretar el mundo y es la base del aprendizaje '
                           'permanente.'],
        ['Ley Orgánica de Educación', 'Artículo 16.2: los aprendizajes de la expresión y comprensión oral, la lectura y '
                                      'la escritura.'],
        ['Marco teórico', 'Moya y Luengo (2023) + Fabregat et al. (2023), el lenguaje como herramienta de pensamiento.'],
        ['Tercera norma', 'Instrucciones de 21 de junio de 2023, sobre el tratamiento de la lectura.'],
        ['Objetivo de etapa', 'e) la lengua castellana y los hábitos de lectura.'],
        ['Competencia principal', 'Lengua 4, criterio 4.1.a, descriptor CCL2 de la competencia en comunicación '
                                  'lingüística; segunda área, Educación Artística 3.'],
    ]),
    ('Matemáticas (temas 20 a 25)', 'MAT', [
        ['Frase', 'Galileo, «el libro de la naturaleza está escrito en lengua matemática» (nueva), o la que se atribuye a '
                  'Piaget sobre '
                  'descubrir por uno mismo (de tu libreta).'],
        ['Dato', 'TIMSS 2023: España, 498 en matemáticas en cuarto, frente a 502 en 2019 (compruébalo).'],
        ['Pregunta', '«Si el mundo está escrito en lengua matemática, ¿cuántos estudiantes terminan Primaria sabiendo '
                     'leerlo?»'],
        ['Autor del tema', 'Alsina (2019): itinerario de los contextos informales (vida cotidiana, materiales '
                           'manipulativos, juegos) a los formales (lo gráfico y lo simbólico).'],
        ['Ley Orgánica de Educación', 'Artículo 16.2: los aprendizajes del cálculo; o el objetivo g) del artículo 17.'],
        ['Marco teórico', 'Moya y Luengo (2023) + Sánchez y Ariza (2026), que está en la bibliografía del tema 20.'],
        ['Tercera norma', 'Instrucciones de 18 de junio de 2024, sobre el razonamiento matemático, con sus siete pasos '
                          'heurísticos.'],
        ['Objetivo de etapa', 'g) las competencias matemáticas básicas y la resolución de problemas.'],
        ['Competencia principal', 'Matemáticas 2, criterio 2.1.a, descriptor STEM1 de la competencia matemática y en '
                                  'ciencia, tecnología e ingeniería; para emociones o equipos, Matemáticas 8.'],
    ]),
    ('Conocimiento del Medio (temas 7 a 11)', 'CMN', [
        ['Frase', 'Rachel Carson, el sentido del asombro (ciencias), o Cicerón, «la historia es maestra de la vida» '
                  '(historia y patrimonio); las dos, nuevas.'],
        ['Dato', 'TIMSS 2023: España, 504 en ciencias en cuarto, frente a 511 en 2019 (compruébalo).'],
        ['Pregunta', '«Si el asombro es el punto de partida de la ciencia, ¿qué queda de él cuando la ciencia se reduce '
                     'a definiciones para memorizar?»'],
        ['Autor del tema', 'Jiménez (2022), modelizar en ciencias; Granados (2021) o Arias y Egea (2022), geografía e '
                           'historia; Domínguez (2022), ciudadanía. Ideas a partir del título: compruébalas.'],
        ['Ley Orgánica de Educación', 'Artículo 16.2: la adquisición de nociones básicas de la cultura; o 19.2: el '
                                      'espíritu científico, en todas las áreas.'],
        ['Marco teórico', 'Moya y Luengo (2023) + Sánchez y Ariza (2026), que está en la bibliografía del tema 7.'],
        ['Tercera norma', 'Orden de 30 de mayo de 2023 (anexo II del área); si hay lectura, las Instrucciones de 21 de '
                          'junio de 2023.'],
        ['Objetivo de etapa', 'h) las ciencias, la geografía, la historia y la cultura; y o), si es patrimonio andaluz.'],
        ['Competencia principal', 'Conocimiento del Medio 6, criterio 6.1.a, descriptor CC4 de la competencia '
                                  'ciudadana; o la 2, la indagación científica.'],
    ]),
    ('Educación Artística (temas 12 y 13)', 'EAR', [
        ['Frase', 'Klee, «el arte no reproduce lo visible, sino que hace visible» (tu tema 12); o Eisner, «los problemas '
                  'pueden tener más de una solución».'],
        ['Dato', 'No hay: se pasa a la pregunta.'],
        ['Pregunta', '«Si el arte hace visible lo invisible, ¿qué deja ver el alumnado cuando, en lugar de copiar un '
                     'modelo, crea el suyo?»'],
        ['Autor del tema', 'Blanco y Cidrás (2022): el dibujo como lenguaje espontáneo para jugar, crear y compartir '
                           '(tu tema 12); Jové (2025), proyectos de indagación.'],
        ['Ley Orgánica de Educación', 'Artículo 16.2: los aprendizajes del sentido artístico, la creatividad y la '
                                      'afectividad (tu tema 12).'],
        ['Marco teórico', 'Moya y Luengo (2023) + Sánchez y Ariza (2026), como en tu tema 12.'],
        ['Tercera norma', 'Orden de 30 de mayo de 2023, anexo II: que el alumnado conozca y disfrute las manifestaciones '
                          'artísticas de su entorno.'],
        ['Objetivo de etapa', 'j) las representaciones y expresiones artísticas; y o), el patrimonio cultural andaluz.'],
        ['Competencia principal', 'Educación Artística 3, criterio 3.3.a, descriptor CCEC3 de la competencia en '
                                  'conciencia y expresión culturales.'],
    ]),
]
