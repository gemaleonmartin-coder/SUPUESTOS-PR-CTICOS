"""Opciones de las plantillas, versión 2.3.2 (9 de diciembre de 2026): las plantillas para estudiar, sin siglas.

Sobre la versión 2.3 (opciones_plantillas_3.py, que no se toca):
- Las reglas, las notas y los títulos de los huecos se escriben sin siglas: con el nombre completo.
- En los cuadros (el texto del examen), cada norma lleva su título completo la primera vez y cada sigla se define con
  «(en adelante, …)» la primera vez que sale, como en los supuestos. Fuera los «[nombre completo]» y los «…» que
  recortaban criterios, descriptores y normas: los textos van enteros, copiados de los supuestos.
- El Diseño Universal para el Aprendizaje se define en su primera marca de la secuencia (4.2.3), que es donde sale
  por primera vez en los supuestos; en el 4.2.4 ya va como DUA.
- Tabla nueva de siglas: qué significa cada una y dónde sale por primera vez.
- Ejemplos por bloque, solo de los temas definitivos, la libreta mágica y el manual educativo, sin notas de
  instrucciones.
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
  'El párrafo de la Ley Orgánica de Educación va aquí, y nunca en el marco normativo.')
C('NEAE: solo categorías reales y nombres de pila inventados (Mario y Lucía; en el tema 1, intercambiados). Nunca '
  '«tímido» ni la etiqueta sola.',
  'Necesidades específicas de apoyo educativo: solo categorías reales y nombres de pila inventados (Mario y Lucía; en '
  'el tema 1, intercambiados). Nunca «tímido» ni la etiqueta sola.')
C('Marco normativo: exactamente tres normas. Real Decreto 157/2022 + Decreto 101/2023 (artículo 7.3, con las áreas '
  'transversales) + instrucciones del área. Cuatro normas, prohibidísimo.',
  'Marco normativo: exactamente tres normas: el Real Decreto 157/2022, el Decreto 101/2023 (artículo 7.3, con las '
  'áreas transversales) y las instrucciones del área. Cuatro normas, prohibidísimo.')
C('Sin LOE (va en la introducción) y sin principios pedagógicos (van en la metodología).',
  'Sin la Ley Orgánica de Educación (va en la introducción) y sin principios pedagógicos (van en la metodología).')
C('Corto. Primero, el Decreto 483/2026 que modifica al 328/2010 (artículo 21.3, letras a, b y c).',
  'Corto. Primero, el Decreto 483/2026, de 31 de agosto, que modifica al Decreto 328/2010, de 13 de julio (artículo '
  '21.3, letras a, b y c).')
C('Después, el ETCP y el equipo de ciclo; un criterio pedagógico con su ejemplo (el apoyo dentro del aula).',
  'Después, el Equipo Técnico de Coordinación Pedagógica y el equipo de ciclo; un criterio pedagógico con su ejemplo '
  '(el apoyo dentro del aula).')
C('Título, efeméride, sesiones y semanas, y ODS.',
  'Título, efeméride, sesiones y semanas, y el Objetivo de Desarrollo Sostenible.')
C('Marcas del DUA: pauta 3.1 en la activación, 8.2 en la estructuración y 7.2 en la conclusión.',
  'Marcas del Diseño Universal para el Aprendizaje: pauta 3.1 en la activación, 8.2 en la estructuración y 7.2 en la '
  'conclusión.')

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
  'Tres normas, nunca cuatro: el Real Decreto 157/2022, el Decreto 101/2023 y la tercera. La Ley Orgánica de '
  'Educación va en la introducción')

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
# Sigla o nombre corto · qué significa · dónde sale por primera vez en el supuesto
SIGLAS = [
    ['LOE', 'Ley Orgánica 2/2006, de 3 de mayo, de Educación', '1. Introducción'],
    ['LOMLOE', 'Ley Orgánica 3/2020, de 29 de diciembre, que modifica la anterior', '1. Introducción'],
    ['LEA', 'Ley 17/2007, de 10 de diciembre, de Educación de Andalucía', '1. Introducción (tema 1)'],
    ['IA', 'inteligencia artificial', '1. Introducción (tema 6)'],
    ['PIRLS, OCDE y UNESCO', 'estudio internacional de comprensión lectora; Organización para la Cooperación y el '
                             'Desarrollo Económicos; Organización de las Naciones Unidas para la Educación, la Ciencia y '
                             'la Cultura', '1. Introducción, en el dato'],
    ['AMPA y CEIP', 'asociación de madres y padres del alumnado; colegio de educación infantil y primaria',
     '2. Contextualización'],
    ['NEAE', 'necesidades específicas de apoyo educativo', '2. Contextualización'],
    ['TDAH', 'trastorno por déficit de atención e hiperactividad', '2. Contextualización'],
    ['Decreto 101/2023', D101, '3. Marco normativo'],
    ['Orden de 30 de mayo de 2023', ORDEN_31, '3. Marco normativo, si es la tercera norma; si no, 4.2.1'],
    ['Decreto 483/2026 que modifica al 328/2010', 'Decreto 483/2026, de 31 de agosto, que modifica al Decreto '
                                                  '328/2010, de 13 de julio', '4.1'],
    ['ETCP', 'Equipo Técnico de Coordinación Pedagógica', '4.1'],
    ['EOE', 'Equipo de Orientación Educativa', '4.1'],
    ['PT', 'Pedagogía Terapéutica (el profesorado de)', '4.1'],
    ['AL', 'Audición y Lenguaje (el profesorado de)', '4.1'],
    ['ODS', 'Objetivo de Desarrollo Sostenible', '4.2 (en el tema 6, en la introducción)'],
    ['CCL2, STEM5…', 'código del descriptor operativo de una competencia clave', '4.2.1'],
    ['DUA', 'Diseño Universal para el Aprendizaje', '4.2.3, en la primera marca'],
    ['CAST', 'Center for Applied Special Technology, autora de las pautas del Diseño Universal para el Aprendizaje',
     '4.2.4'],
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
# Corrección de Gem: «coge de los temas ya hechos definitivos; si todavía no se ha trabajado y no está en la libreta
# mágica o el manual educativo, no lo pongas, y no pongas instrucciones en la plantilla para estudiar».
# 1) Se recupera lo que la versión 2.2.5 (opciones_plantillas_2.py) tenía en cada hueco y la 2.3 dejó fuera, tal cual
#    (solo sin siglas). Sale la del alumno «tímido», que choca con la regla de la 2.3.
# 2) Por bloque, solo lo que está en el tema 12 (Educación Artística), en la libreta mágica 2.2.2 o en el manual
#    educativo. Lo que no está (frase o autor de Matemáticas y de Conocimiento del Medio en un tema, por ejemplo), no va.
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
FUERA_225 = ('un alumno tímido',)      # choca con la regla «nunca «tímido»» de la versión 2.3


def _sin_siglas(t):
    for a, b in SIN_SIGLAS_225:
        t = t.replace(a, b)
    return t


RECUPERADAS = set()


def v225(clave, n):
    """Lo que la versión 2.2.5 tenía en ese hueco y la 2.3 dejó fuera, tal cual (solo sin siglas)."""
    ops = []
    for op in O2.OPCIONES[clave][n]['ops']:
        if any(f in op[1] for f in FUERA_225):
            continue
        lista = [_sin_siglas(e) for e in (op[2] if len(op) > 2 else []) if e not in _EN_23]
        if op[1] in _EN_23 and not lista:
            continue
        nivel = 'C' if op[0] == '1' else op[0]       # la 1.ª opción sigue siendo la de la versión 2.3
        nueva = (nivel, _sin_siglas(op[1]), lista) if len(op) > 2 else (nivel, _sin_siglas(op[1]))
        RECUPERADAS.add(nueva[1])
        ops.append(nueva)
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
          'en sí misma», como defendía John Dewey. Glosa: «Dewey entendía la educación como un proceso de vida y no como '
          'una preparación para la vida futura». § Manual educativo: resume una idea de Dewey, de 1897.'),
    JOHNSON, PINKER, COMER,
    ('1', '**Educación Artística.** «El arte no reproduce lo visible, sino que hace visible», escribió Paul Klee. Glosa: '
          '«Conectando con la idea de Klee, el área de Educación Artística va más allá de reproducir la realidad, '
          'enseñando al alumnado a interpretar su entorno y expresar aquello que no se percibe a simple vista». '
          '§ Tema 12.'),
    ('C', '**Educación Artística, otra.** «Las artes enseñan a la infancia que los problemas pueden tener más de una '
          'solución y que las preguntas pueden tener más de una respuesta», como señalaba Elliot Eisner. § Tema 12, '
          'conclusión.'),
    DE_LA_LIBRETA,
] + v225('7.1', 1)}
# lo recuperado del antiguo hueco 1 se reparte: los datos, al hueco del dato; la pregunta, al de la pregunta
_rec = OPCIONES['1'][1]['ops']
_datos = [op for op in _rec if op[1] in RECUPERADAS and op[0] in '1C' and not op[1].startswith('Pregunta')]
_preg = [op for op in _rec if op[1] in RECUPERADAS and op[1].startswith('Pregunta')]
OPCIONES['1'][1]['ops'] = [op for op in _rec if op not in _datos and op not in _preg]
assert len(_datos) == 4 and len(_preg) == 1, (len(_datos), len(_preg))

anade('1', 2, _datos)
anade('1', 3, [
    ('C', '**Matemáticas.** «¿Se aprenden las matemáticas sin descubrir para qué sirven en la vida real?» o «¿Qué '
          'ocurriría si, en lugar de memorizar procedimientos, se enseñara a pensar matemáticamente?» § Libreta mágica, '
          'Parte II.'),
    ('C', '**Conocimiento del Medio, ciencias y medio ambiente.** «¿Cómo esperar que las nuevas generaciones protejan el '
          'planeta si no aprenden a valorarlo?» o «¿Por qué se empañan los cristales? ¿Por qué cambia la sombra según la '
          'altura del sol?» § Libreta mágica, Parte II.'),
    ('C', '**Conocimiento del Medio, patrimonio andaluz.** «¿Qué sabe el alumnado del patrimonio que pisa cada día de '
          'camino al colegio?» § Libreta mágica, Parte II.'),
] + _preg)
anade('1', 4, [
    ('1', '**Educación Artística.** «Siguiendo esta idea, Blanco y Cidrás (2022) plantean el dibujo como un lenguaje '
          'espontáneo al ser humano, mediante el cual el alumnado puede jugar, crear y compartir su mirada sobre el '
          'mundo». § Tema 12.'),
    ('C', '**Educación Artística, proyectos.** «Jové (2025) propone proyectos de indagación que despierten la curiosidad '
          'y favorezcan el aprendizaje mediante prácticas artísticas contemporáneas». § Tema 12.'),
    ('C', '**Educación Artística, pensamiento.** Nomen (2019): el arte para estimular el pensamiento. § Libreta mágica, '
          'banco de autores.'),
    ('C', '**Matemáticas.** Alsina (2019): de lo concreto a lo abstracto; matemáticas para problemas reales, en la línea '
          'del método común de las Instrucciones de 18 de junio de 2024. § Libreta mágica, banco de autores.'),
    ('C', '**Conocimiento del Medio, ciencias.** Laspra (2018): la alfabetización científica como competencia ciudadana; '
          'o Vílchez (2021): el trabajo en equipo, la creatividad y la perseverancia en el aprendizaje científico. '
          '§ Libreta mágica, banco de autores.'),
])
anade('1', 5, [
    ('1', '**Educación Artística.** **16.2.** «fija como finalidad de la Educación Primaria facilitar, entre otros, los '
          'aprendizajes del sentido artístico, la creatividad y la afectividad». § Tema 12.'),
    ('C', '**Matemáticas.** **16.2.** «fija como finalidad de la Educación Primaria facilitar, entre otros, los '
          'aprendizajes del cálculo». § Libreta mágica (normas: el 16.2 recoge el cálculo).'),
] + v225('7.1', 3)[:1])
anade('1', 7, v225('7.1', 3)[1:])

# ----------------------------------------------------------------------------------------------- 2. Contexto
anade('2', 2, v225('7.2', 2), antes_de='Truco')
anade('2', 5, v225('7.2', 5))
OPCIONES['2'][5]['titulo'] = 'Fortaleza o interés del grupo (y, si cabe, su cohesión según el sociograma)'
anade('2', 6, v225('7.2', 7))

# ----------------------------------------------------------------------------------------------- 3. Marco
anade('3', 2, [
    ('1', '**Educación Artística.** «Cabe valorar positivamente esta relación, pues pone en práctica uno de los principios '
          'didácticos que defienden Sánchez y Ariza (2026), la conexión del aula con la vida». § Tema 12.'),
], antes_de='Una tercera frase')
anade('3', 3, v225('7.3', 2))
anade('3', 5, [
    ('C', f'**Educación Artística.** «Por último, el anexo II de la {ORDEN_31} (en adelante, Orden de 30 de mayo de 2023), '
          'fija como finalidad que el alumnado conozca y disfrute las manifestaciones culturales y artísticas de su '
          'entorno y desarrolle su identidad, su gusto estético y su sentido crítico». § Tema 12.'),
] + v225('7.3', 3), antes_de='Una resolución')

# ----------------------------------------------------------------------------------------------- 4.1
anade('4.1', 1, v225('7.5', 1))
anade('4.1', 3, v225('7.5', 4) + v225('7.5', 5) + v225('7.5', 6) + v225('7.5', 7) + v225('7.5', 8))
anade('4.1', 4, v225('7.5', 11))
anade('4.1', 5, v225('7.5', 9) + v225('7.5', 10))

# ----------------------------------------------------------------------------------------------- 4.2.1
anade('4.2.1', 1, v225('7.7', 1))
anade('4.2.1', 3, v225('7.7', 3), antes_de='Matemáticas 8')

# ----------------------------------------------------------------------------------------------- sin siglas (resto)
C('§ Programación, UDP 4.', '§ Programación, unidad didáctica 4.')
C('§ Como en la UDP 5.', '§ Como en la unidad didáctica 5 de la programación.')
C('el de incendios de la UDP 4', 'el de incendios de la unidad didáctica 4 de la programación')

# ----------------------------------------------------------------------------------------------- ejemplos por bloque
# Página resumen: lo de cada bloque que ya está en tus temas definitivos, en la libreta mágica o en el manual educativo.
# Si un bloque no tiene algo en esas fuentes, la fila no va.
# (bloque, área para el color o None, filas [qué, ejemplo])
POR_BLOQUE = [
    ('Bloque general (temas 1 a 6)', None, [
        ['Frase', 'Rousseau (tema 1), Séneca (tema 2) o Culkin (tema 6); y la idea de Dewey: «la educación es la vida '
                  'en sí misma».'],
        ['Dato', 'UNESCO (2024) en inteligencia artificial: los modelos de lenguaje asocian a las mujeres con el hogar. '
                 'PISA 2022, solo como contexto (quince años).'],
        ['Pregunta', '«¿Juega hoy la infancia como jugaban sus abuelos?» (tema 1).'],
        ['Autor del tema', 'Papalia y Martorell (2021), tema 1; López (2020), tema 2; Gómez (2026), tema 6.'],
        ['Ley Orgánica de Educación', 'Un fin o un principio: artículo 2.1.a (desarrollo), 2.1.c (convivencia) o 2.1.l '
                                      '(sociedad digital) y 1.l (igualdad).'],
        ['Marco teórico', 'Moya y Luengo (2023) + Sánchez y Ariza (2026), la conexión del aula con la vida.'],
        ['Tercera norma', 'Orden de 30 de mayo de 2023 (artículo 3 o anexo II); en lo digital, la Orden de 29 de marzo '
                          'de 2021.'],
        ['Objetivo de etapa', 'k) salud (tema 1), c) conflictos (tema 2) o i) tecnología (tema 6).'],
        ['Competencia principal', 'La del área eje: Educación Física 1, estilo de vida activo y saludable (tema 1).'],
    ]),
    ('Lengua (temas 14 a 19)', 'LCL', [
        ['Frase', 'Johnson, «el lenguaje es el vestido del pensamiento»; Pinker (lengua oral); Comer (comunidad y '
                  'relación).'],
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
        ['Dato', 'PISA 2022 (quince años): España, 473 en matemáticas; promedio de la OCDE, 472.'],
        ['Pregunta', '«¿Cómo esperar que el alumnado resuelva problemas si no comprende sus enunciados?», «¿Se aprenden '
                     'las matemáticas sin descubrir para qué sirven en la vida real?» o «¿Qué ocurriría si, en lugar de '
                     'memorizar procedimientos, se enseñara a pensar matemáticamente?»'],
        ['Autor del tema', 'Alsina (2019): de lo concreto a lo abstracto; matemáticas para problemas reales.'],
        ['Ley Orgánica de Educación', 'Artículo 16.2: los aprendizajes del cálculo.'],
        ['Tercera norma', 'Instrucciones de 18 de junio de 2024, sobre el razonamiento matemático, con sus siete pasos '
                          'heurísticos.'],
        ['Objetivo de etapa', 'g) las competencias matemáticas básicas y la resolución de problemas.'],
        ['Competencia principal', 'Matemáticas 2, criterio 2.1.a, descriptor STEM1; para emociones o equipos, '
                                  'Matemáticas 8.'],
    ]),
    ('Conocimiento del Medio (temas 7 a 11)', 'CMN', [
        ['Dato', 'PISA 2022 (quince años): España, 485 en ciencias, igual que el promedio de la OCDE.'],
        ['Pregunta', '«¿Cómo esperar que las nuevas generaciones protejan el planeta si no aprenden a valorarlo?», «¿Por '
                     'qué se empañan los cristales?» o «¿Qué sabe el alumnado del patrimonio que pisa cada día de camino '
                     'al colegio?»'],
        ['Autor del tema', 'Laspra (2018): la alfabetización científica como competencia ciudadana; Vílchez (2021): '
                           'trabajo en equipo, creatividad y perseverancia en el aprendizaje científico.'],
        ['Objetivo de etapa', 'h) las ciencias, la geografía, la historia y la cultura; o), el patrimonio cultural de '
                              'Andalucía.'],
        ['Competencia principal', 'Conocimiento del Medio 6, criterio 6.1.a, descriptor CC4 de la competencia '
                                  'ciudadana.'],
    ]),
    ('Educación Artística (temas 12 y 13)', 'EAR', [
        ['Frase', 'Klee, «el arte no reproduce lo visible, sino que hace visible»; o Eisner, «los problemas pueden tener '
                  'más de una solución».'],
        ['Autor del tema', 'Blanco y Cidrás (2022): el dibujo como lenguaje espontáneo para jugar, crear y compartir; '
                           'Jové (2025), proyectos de indagación; Nomen (2019), el arte para estimular el pensamiento.'],
        ['Ley Orgánica de Educación', 'Artículo 16.2: los aprendizajes del sentido artístico, la creatividad y la '
                                      'afectividad.'],
        ['Marco teórico', 'Moya y Luengo (2023) + Sánchez y Ariza (2026), la conexión del aula con la vida.'],
        ['Tercera norma', 'Orden de 30 de mayo de 2023, anexo II: que el alumnado conozca y disfrute las manifestaciones '
                          'culturales y artísticas de su entorno.'],
        ['Objetivo de etapa', 'j) las representaciones y expresiones artísticas; o), el patrimonio cultural de '
                              'Andalucía.'],
        ['Competencia principal', 'Educación Artística 3, criterio 3.3.a, descriptor CCEC3 de la competencia en '
                                  'conciencia y expresión culturales.'],
    ]),
]
