# -*- coding: utf-8 -*-
"""Plantillas por importancia, versión 2.3 (9 de diciembre de 2026).

Parte de opciones_plantillas_2.py (v22_5), que no se toca, y aplica lo aprendido al redactar los ocho supuestos
(temas 1, 2, 6, 14, 15, 16, 17 y 18) y las correcciones de Gem y de Edu:

- Los apartados se numeran como en el índice del supuesto: 1, 2, 3, 4.1, 4.2, 4.2.1, 4.2.2, 4.2.3 y 4.2.4.
- 1. Introducción: frase célebre de los temas + dato (PIRLS 2021 en Lengua; UNESCO, 2024, en IA) + pregunta retórica
  + un solo autor del tema, de 2018 en adelante + párrafo de la LOE. Dos variantes: bloque de Lengua y bloque general.
- 2. Contextualización: frase de entrada, Papalia y Martorell (2021), la línea general empieza por un sustantivo, el
  objetivo general sigue en infinitivo, y Mario y Lucía (categorías reales de NEAE, nombres inventados).
- 3. Marco teórico: Moya y Luengo (2023) + autor del bloque (Fabregat et al., 2023, en Lengua; Sánchez y Ariza, 2026,
  en general), sin autores de atención a la diversidad. Marco normativo: exactamente tres normas.
- 4.1, corta; 4.2.1, un solo objetivo de etapa desarrollado; 4.2.3, con las marcas del DUA y el párrafo final;
  4.2.4, fija.
- Cada apartado lleva arriba sus «reglas que no se negocian».
"""
import copy
import re

import opciones_plantillas_2 as O2

_P2 = copy.deepcopy(O2.PLANTILLAS)
_O2 = copy.deepcopy(O2.OPCIONES)

CLAVES = [('7.1', '1'), ('7.2', '2'), ('7.3', '3'), ('7.5', '4.1'), ('7.6', '4.2'), ('7.7', '4.2.1'), ('7.8', '4.2.2'),
          ('7.9', '4.2.3')]
TITULOS = {
    '1': '1. Introducción y justificación',
    '2': '2. Contextualización',
    '3': '3. Marco teórico y normativo',
    '4.1': '4.1. A nivel de centro: coordinación docente',
    '4.2': '4.2. A nivel de aula: situación de aprendizaje',
    '4.2.1': '4.2.1. Concreción curricular',
    '4.2.2': '4.2.2. Metodología',
    '4.2.3': '4.2.3. Secuencia didáctica',
    '4.2.4': '4.2.4. Atención a la diversidad (fija)',
}
PLANTILLAS = {nuevo: _P2[viejo] for viejo, nuevo in CLAVES}
OPCIONES = {nuevo: _O2[viejo] for viejo, nuevo in CLAVES}
for _k, _t in TITULOS.items():
    if _k in PLANTILLAS:
        PLANTILLAS[_k]['titulo'] = _t

ORDEN_31 = 'Orden de 30 de mayo de 2023, por la que se desarrolla el currículo correspondiente a la etapa de Educación ' \
           'Primaria en la Comunidad Autónoma de Andalucía'
D101 = 'Decreto 101/2023, de 9 de mayo, por el que se establece la ordenación y el currículo de la etapa de Educación ' \
       'Primaria en la Comunidad Autónoma de Andalucía'
RD157 = 'Real Decreto 157/2022, de 1 de marzo, por el que se establecen la ordenación y las enseñanzas mínimas de la ' \
        'Educación Primaria'
LOE = 'Ley Orgánica 2/2006, de 3 de mayo, de Educación (LOE), modificada por la Ley Orgánica 3/2020, de 29 de ' \
      'diciembre (LOMLOE)'

# =================================================================================================== reglas
REGLAS = {
    '1': [
        'Una frase célebre de tus temas y un solo autor del tema, de 2018 en adelante. Nunca dos frases ni dos autores.',
        'Junto a la frase, un dato si lo hay: PIRLS 2021 en Lengua; UNESCO (2024) en inteligencia artificial.',
        'Una pregunta retórica que retome la imagen de la frase («Si el lenguaje viste las ideas, ¿…?»).',
        'El párrafo de la LOE va aquí, y nunca en el marco normativo.',
        'La efeméride y el número de sesiones, aquí y otra vez en el 4.2.',
        'Las frases y los datos se reciclan de un supuesto a otro: se estudian una vez y sirven para todo el bloque.',
    ],
    '2': [
        'Se abre siempre con la misma frase de entrada.',
        'El alumnado, con Papalia y Martorell (2021): etapa de las operaciones concretas.',
        'La línea general de actuación pedagógica empieza por un sustantivo («la promoción de…», «el desarrollo de…»); '
        'el objetivo general de mejora, en infinitivo («mejorar…», «elevar…»).',
        'Con los nombres de 2026: «líneas generales de actuación pedagógica y de concreción curricular» y «objetivos '
        'generales de mejora del rendimiento escolar y de la calidad educativa».',
        'NEAE: solo categorías reales y nombres de pila inventados (Mario y Lucía; en el tema 1, intercambiados). Nunca '
        '«tímido» ni la etiqueta sola.',
    ],
    '3': [
        'Marco teórico: dos autores, Moya y Luengo (2023) y el del bloque (Fabregat et al., 2023, en Lengua; Sánchez y '
        'Ariza, 2026, en el bloque general).',
        'Ningún autor de atención a la diversidad en el marco (Elizondo, 2026, si acaso, en el 4.2.4).',
        'Marco normativo: exactamente tres normas. Real Decreto 157/2022 + Decreto 101/2023 (artículo 7.3, con las áreas '
        'transversales) + instrucciones del área. Cuatro normas, prohibidísimo.',
        'Si no hay lectura, biblioteca ni resolución de problemas, la tercera es la Orden de 30 de mayo de 2023 (por '
        'ejemplo, su artículo 3), una orden específica (la de 29 de marzo de 2021, en lo digital) o una resolución.',
        'Sin LOE (va en la introducción) y sin principios pedagógicos (van en la metodología).',
        'Solo normas y enunciados de tus temas: nada de «cosas raras».',
    ],
    '4.1': [
        'Corto. Primero, el Decreto 483/2026 que modifica al 328/2010 (artículo 21.3, letras a, b y c).',
        'Después, el ETCP y el equipo de ciclo; un criterio pedagógico con su ejemplo (el apoyo dentro del aula).',
        'Familias: «comunicación bidireccional y participación real, no solo información». Se dice «alumnado» (no '
        '«hijos e hijas»).',
        'La coordinación de los planes y programas (Resolución de 29 de junio de 2026) y, al final, la memoria de '
        'autoevaluación.',
    ],
    '4.2': ['Título, efeméride, sesiones y semanas, y ODS.'],
    '4.2.1': [
        'Un solo objetivo de etapa, desarrollado con tus palabras: ni entero ni en siglas.',
        'La Orden de 30 de mayo de 2023, con su nombre completo la primera vez que aparece y «(en adelante, Orden de 30 '
        'de mayo de 2023)». En el bloque general suele salir antes, en el marco normativo.',
        'La competencia específica principal con su criterio literal, el bloque descrito (sin códigos de saberes) y un '
        'descriptor explicado; una segunda competencia, resumida.',
        'Sin ristras de siglas.',
    ],
    '4.2.2': [
        'Los principios pedagógicos del artículo 6 del Decreto 101/2023 (solo aquí) y su artículo 7.2.',
        'La metodología principal, con su autor: Vergara (2021), proyectos; Batlle (2020), aprendizaje-servicio; '
        'Prieto-Andreu et al. (2022), gamificación; Basilotta y García (2023), tecnologías.',
        'Las técnicas cooperativas (Alonso et al., 2024), explicadas con un ejemplo de cómo funcionan.',
        'La orientación metodológica de la competencia específica (anexo II de la Orden de 30 de mayo de 2023).',
    ],
    '4.2.3': [
        'Apertura con las sesiones y el reto; cinco fases con nombre.',
        'Marcas del DUA: pauta 3.1 en la activación, 8.2 en la estructuración y 7.2 en la conclusión.',
        'Una actividad complementaria con aportación real, las familias y la cultura andaluza, sin nombres rebuscados.',
        'Párrafo final: contextos, agrupamientos, escenarios, Bloom, recursos, técnicas y complementaria.',
        'Máximo 2.600 palabras desde la introducción hasta aquí (se cuenta hasta «4.2.4. Atención a la diversidad»).',
    ],
    '4.2.4': ['Fija en todos los supuestos: solo cambian los ejemplos de la secuencia, el programa de refuerzo y los '
              'programas específicos.'],
}

# =================================================================================================== 1. Introducción
PLANTILLAS['1']['filas'] = [
    {'etiqueta': 'Los dos bloques · párrafo 1: frase, dato y pregunta',
     'texto': '«[1|Frase célebre de tus temas]», escribió [su autor]. [Glosa de la frase en una línea]. Esta idea cobra '
              'hoy especial relevancia, pues [2|dato]. [3|Pregunta retórica que retoma la imagen de la frase] '
              '[El problema del aula, en una frase].'},
    {'etiqueta': 'Bloque de Lengua · párrafo 2: autor del tema y LOE',
     'texto': 'Siguiendo esta idea, [4|autor del tema de Lengua, de 2018 en adelante] sostienen que [idea del autor]. '
              f'Por ello, el artículo [5|artículo de la LOE] de la {LOE}, [lo que fija, con tus palabras].'},
    {'etiqueta': 'Bloque general · párrafo 2: autor del tema y LOE',
     'texto': 'Por eso, como sostiene [6|autor del tema, de 2018 en adelante], [idea del autor]. Así lo respalda la '
              f'{LOE}, que recoge entre sus fines [7|fin, principio u objetivo de la LOE] (artículo [n.º]).'},
    {'etiqueta': 'Los dos bloques · párrafo 3: la propuesta',
     'texto': 'El presente supuesto se dirige al alumnado de [curso] de Educación Primaria, desde [área eje], en conexión '
              'con [segunda área]. A través de la propuesta «[título]», a lo largo de [n.º] sesiones, el grupo [reto] '
              'y [producto], que presentará el [fecha], [efeméride], [para qué].'},
    {'etiqueta': 'Los dos bloques · párrafo 4: fijo',
     'texto': 'A tal fin, tras contextualizar la propuesta y fundamentarla en la normativa vigente y en autores actuales, '
              'se desarrolla la intervención a nivel de centro y de aula.'},
]
OPCIONES['1'] = {
    1: {'titulo': 'Frase célebre (de tus temas; sin año) y su glosa', 'ops': [
        ('1', '**Lengua.** «El lenguaje es el vestido del pensamiento», escribió Samuel Johnson. Glosa: «Como expresó '
              'este escritor, las ideas solo alcanzan su fuerza cuando encuentran las palabras adecuadas». § Temas 14, '
              '15 y 16: la misma frase sirve para lectura, escritura y textos.'),
        ('1', '**Bloque general, tema 1 (desarrollo).** «La infancia tiene maneras de ver, de pensar y de sentir que le '
              'son propias; nada hay menos sensato que querer sustituirlas por las nuestras», escribió Jean-Jacques '
              'Rousseau. Glosa: «Rousseau reivindicaba así la infancia como etapa con entidad propia». § Tema 1.'),
        ('C', '**Bloque general, tema 2 (currículo).** «Ningún viento es favorable para quien no sabe a qué puerto se '
              'dirige», escribió Séneca. Glosa: «Del mismo modo que un barco sin destino no aprovecha ningún viento, la '
              'escuela necesita orientar su labor hacia una meta clara». § Tema 2.'),
        ('C', '**Bloque general, tema 6 (tecnología).** «Damos forma a nuestras herramientas y, después, ellas nos dan '
              'forma a nosotros», escribió John Culkin. Glosa: «Hoy esa herramienta es la inteligencia artificial, que '
              'ha irrumpido en la sociedad y cambia la forma de percibir la realidad». § Tema 6.'),
        ('C', '**Lengua oral.** «Las personas saben hablar más o menos en el mismo sentido en que las arañas saben tejer '
              'sus telas», escribió Steven Pinker. Glosa: «Con esta comparación de El instinto del lenguaje, Pinker '
              'subraya que la especie humana está preparada biológicamente para el lenguaje». § Tema 17.'),
        ('C', '**Comunidad y relación.** «Ningún aprendizaje significativo puede ocurrir sin una relación '
              'significativa», escribió James P. Comer. Glosa: «Como sostiene este psiquiatra infantil, la relación '
              'entre docente y estudiante es la base del aprendizaje». § Tema 18; sirve para tutoría, familias y '
              'comunidades de aprendizaje.'),
        ('D', 'De la libreta (Parte II), por si encajan mejor:', [
            '«Solo donde hay lenguaje hay mundo». Martin Heidegger § Lengua oral.',
            '«El arte no reproduce lo visible, sino que hace visible». Paul Klee § Educación Artística.']),
    ]},
    2: {'titulo': 'Dato (solo si lo hay; si no, se pasa a la pregunta)', 'ops': [
        ('1', '**Lengua.** «en PIRLS 2021 España obtuvo 521 puntos en comprensión lectora en cuarto de Primaria, por '
              'debajo de la Unión Europea (528) y de la OCDE (533), y Andalucía, 523». § Los cinco supuestos de Lengua; '
              'también vale para cualquier propuesta con lectura.'),
        ('1', '**Inteligencia artificial.** «La UNESCO (2024) comprobó que los grandes modelos de lenguaje asocian a las '
              'mujeres con el hogar y la familia, y a los hombres con los negocios y la carrera profesional». § Tema 6; '
              'aquí va después de la pregunta.'),
        ('C', 'PISA 2022: España, 474 en lectura, 473 en matemáticas y 485 en ciencias; promedios de la OCDE, 476, 472 y '
              '485 § Solo como contexto general: PISA mide a estudiantes de quince años.'),
        ('C', 'La Defensoría de la Infancia y la Adolescencia de Andalucía dedicó un informe especial a la atención '
              'educativa en los colegios públicos rurales (2022) § Escuela rural; sin cifras del informe.'),
    ]},
    3: {'titulo': 'Pregunta retórica (retoma la imagen de la frase y lleva al reto)', 'ops': [
        ('1', 'Las de tus supuestos de Lengua, con la frase de Johnson:', [
            '«Si el lenguaje viste las ideas, ¿qué ocurre cuando ese vestido no le sirve a todo el mundo?» § Tema 14.',
            '«Y, como todo vestido, ¿no debería ajustarse a cada ocasión?» § Tema 15.',
            '«Y si leer es la mejor manera de aprender a vestir las ideas, ¿cómo conseguir que un niño o una niña elija '
            'un libro en su tiempo libre, frente a las pantallas?» § Tema 16.']),
        ('1', 'Las del bloque general:', [
            '«¿Juega hoy la infancia como jugaban sus abuelos?» § Tema 1.',
            '«¿Puede un juego en el que nadie pierde acercar a esa meta?» § Tema 2.',
            '«Sin embargo, ¿qué realidad devuelve?» § Tema 6, antes del dato de la UNESCO.']),
        ('C', 'Con otras frases:', [
            '«Si hablar es tan natural, ¿por qué un niño o una niña llega a creer que su forma de hablar es '
            'incorrecta?» § Tema 17.',
            '«Si aprender es cuestión de relaciones, ¿puede un solo docente mejorar la lectura de todo su grupo?» '
            '§ Tema 18.']),
        ('D', 'De la libreta, para lectura o problemas: «¿Es posible aprender ciencias, historia o matemáticas sin '
              'comprender lo que se lee?» o «¿Cómo esperar que el alumnado resuelva problemas si no comprende sus '
              'enunciados?».'),
    ]},
    4: {'titulo': 'Autor del tema de Lengua (sí o sí; de 2018 en adelante)', 'ops': [
        ('1', '**Cassany et al. (2019)** sostienen que el área de Lengua Castellana y Literatura va más allá de leer y '
              'escribir, pues permite interpretar el mundo y sienta las bases del aprendizaje permanente. § Temas 14, 15, '
              '16 y 18.'),
        ('C', 'En la oralidad, el mismo autor con otra idea: «Precisamente porque hablar parece natural, advierten Cassany '
              'et al. (2019), la escuela suele dar por supuesto que el alumnado ya sabe escuchar y hablar». § Tema 17.'),
    ]},
    5: {'titulo': 'Artículo de la LOE (bloque de Lengua)', 'ops': [
        ('1', '**16.2.** «fija como finalidad de la Educación Primaria facilitar, entre otros, los aprendizajes de '
              'expresión y comprensión oral, la lectura y la escritura». § Temas 14, 15, 16 y 17.'),
        ('C', '**19.2.** La comprensión lectora y la expresión oral y escrita se trabajan en todas las áreas. § Es el '
              'mismo enunciado que el artículo 6.3 del Real Decreto 157/2022; si se usa aquí, no se repite en el marco.'),
        ('C', '**91.1.** Funciones del profesorado: «la tutoría de los alumnos, la dirección y la orientación de su '
              'aprendizaje y el apoyo en su proceso educativo, en colaboración con las familias». § Tema 18.'),
    ]},
    6: {'titulo': 'Autor del tema, bloque general (sí o sí; de 2018 en adelante)', 'ops': [
        ('1', '**Tema 1.** Papalia y Martorell (2021) confirman que el desarrollo físico, cognitivo y psicosocial avanza '
              'de forma interrelacionada. § En el tema 1 va en el párrafo de la frase y cierra con «Conocer al alumnado '
              'es, por tanto, condición indispensable para ajustar la enseñanza a sus posibilidades reales».'),
        ('1', '**Tema 2.** López (2020) señala el currículo como elemento clave y destaca su enfoque competencial, que '
              'prima movilizar los conocimientos sobre acumularlos.'),
        ('1', '**Tema 6.** Gómez (2026): el profesorado debe cuestionar, comprender e integrar la inteligencia '
              'artificial, para enseñar a usarla de forma adecuada y crítica.'),
        ('C', 'Para los demás temas, el autor de 2018 en adelante de cada tema (libreta 2.3, «Novedades 2.3», «Autores '
              'por bloque»).'),
    ]},
    7: {'titulo': 'Fin, principio u objetivo de la LOE (bloque general)', 'ops': [
        ('1', 'Los de tus supuestos:', [
            '**Desarrollo.** El pleno desarrollo de la personalidad y de las capacidades del alumnado (artículo 2.1.a). '
            '§ Tema 1; ahí se añade la Ley 17/2007, de 10 de diciembre, de Educación de Andalucía (LEA), artículo 4.1.a.',
            '**Convivencia.** La prevención de conflictos y su resolución pacífica (artículo 2.1.c). § Tema 2.',
            '**Digital e igualdad.** La plena inserción del alumnado en la sociedad digital (artículo 2.1.l) y, entre sus '
            'principios, la igualdad efectiva entre hombres y mujeres (artículo 1.l). § Tema 6.']),
        ('C', 'Otros principios y fines, según el tema:', [
            '**Inclusión.** La equidad y la inclusión educativa (artículo 1.b).',
            '**Diversidad.** La flexibilidad para adecuar la educación a la diversidad del alumnado (artículo 1.e).',
            '**Familias.** El papel de los padres, madres y tutores legales como primeros responsables de la educación '
            '(artículo 1.h bis).',
            '**Convivencia y acoso.** La educación para la convivencia y la prevención del acoso escolar y del '
            'ciberacoso (artículo 1.k).',
            '**Sostenibilidad.** La educación para la transición ecológica (artículo 1.r).',
            '**Autonomía y creatividad.** La capacidad de regular su propio aprendizaje y desarrollar la creatividad y '
            'el espíritu emprendedor (artículo 2.1.f).',
            '**Interculturalidad.** El respeto de la pluralidad lingüística y cultural (artículo 2.1.g).']),
        ('D', 'Un objetivo de la etapa del artículo 17, con tus palabras, o la finalidad del artículo 16.2.'),
    ]},
}

# =================================================================================================== 2. Contexto
PLANTILLAS['2']['filas'] = [
    {'etiqueta': 'Entrada fija',
     'texto': 'Toda propuesta parte de la realidad en la que se aplica, por lo que conviene situarla en su contexto.'},
    {'texto': 'Entorno. El centro se ubica en [localidad (provincia)], con familias de nivel socioeconómico [nivel] e '
              'implicadas a través de la AMPA. [1|Recurso o rasgo del entorno que después se use].'},
    {'texto': 'Centro. Es un CEIP de [n.º] líneas cuyo Proyecto Educativo recoge, entre sus líneas generales de '
              'actuación pedagógica y de concreción curricular, «[2|línea, empezando por un sustantivo]», y, entre sus '
              'objetivos generales de mejora del rendimiento escolar y de la calidad educativa, surgidos de la memoria '
              'de autoevaluación, el de «[3|objetivo, en infinitivo]», al que contribuye [parte de la propuesta]. '
              'Participa en [4|plan o programa].'},
    {'texto': 'Alumnado. El grupo de [curso] lo forman [n.º] estudiantes que, según Papalia y Martorell (2021), se '
              'encuentran en la etapa de las operaciones concretas y empiezan a acercarse a la abstracción. La evaluación '
              'inicial reveló que [5|fortaleza o interés del grupo], si bien [dificultad ligada al tema]. Según su '
              'informe de evaluación psicopedagógica, presentan necesidades específicas de apoyo educativo (en adelante, '
              'NEAE) [6|los dos perfiles]. Su respuesta educativa se concreta en el apartado 4.2.4.'},
]
_o = _O2['7.2']
OPCIONES['2'] = {
    1: _o[1],
    2: {'titulo': 'Línea general de actuación pedagógica y de concreción curricular: empieza por un sustantivo', 'ops': [
        ('1', 'Las de tus supuestos, entre comillas:', [
            '**Lectura.** «el desarrollo del hábito lector diario y la mejora de la capacidad comunicativa» § Temas 16 '
            'y 18.',
            '**Lengua en uso.** «la enseñanza de la lengua a partir de situaciones comunicativas reales» § Tema 15.',
            '**Oralidad.** «el impulso de la expresión oral y del debate en todas las áreas» § Tema 17.',
            '**Comunidades de aprendizaje.** «la implantación de actuaciones educativas de éxito con la participación de '
            'las familias» § Tema 14.',
            '**Salud.** «la promoción de hábitos de vida saludable y de la actividad física diaria» § Tema 1.',
            '**Cooperativo.** «el desarrollo del aprendizaje cooperativo en todas las áreas» § Tema 2.',
            '**Digital.** «el fomento del uso crítico y responsable de las herramientas tecnológicas» § Tema 6.']),
        ('C', 'Las de la programación y de las libretas, ya con sustantivo:', [
            '**Metodologías activas.** «el protagonismo del alumnado en su aprendizaje mediante metodologías activas que '
            'potencien la colaboración»',
            '**Diversidad.** «la flexibilización de la respuesta educativa para adaptarla a la diversidad de aptitudes, '
            'intereses y necesidades del alumnado»',
            '**Investigación.** «el impulso del pensamiento crítico a través de la búsqueda y el análisis de fuentes»',
            '**Matemáticas.** «la promoción de la resolución de problemas con material visual y manipulativo»',
            '**Andalucía.** «el acercamiento del alumnado al conocimiento de la cultura andaluza»',
            '**Medio ambiente.** «el compromiso del alumnado con el cuidado del medio ambiente»',
            '**Convivencia.** «el fomento de un clima de convivencia positiva basado en el diálogo y la resolución '
            'pacífica de los conflictos»',
            '**Igualdad.** «la promoción de la igualdad efectiva entre alumnas y alumnos y la superación de los '
            'estereotipos sexistas»',
            '**Familias y entorno.** «la apertura del centro a las familias y al entorno mediante propuestas que '
            'respondan a necesidades reales de la localidad»']),
        ('D', 'Truco: si te sale un infinitivo («fomentar…»), conviértelo en su sustantivo («el fomento de…»): promover → '
              'la promoción; desarrollar → el desarrollo; impulsar → el impulso; mejorar → la mejora.'),
    ]},
    3: {'titulo': 'Objetivo general de mejora del rendimiento escolar y de la calidad educativa: en infinitivo', 'ops': [
        ('1', 'Los de tus supuestos, entre comillas:', [
            '«mejorar la comprensión lectora más allá del nivel literal» § Tema 14.',
            '«elevar la expresión escrita del grupo-clase» § Tema 6.',
            '«aumentar la participación de las familias en la vida del centro» § Tema 1.']),
    ] + _o[3]['ops']},
    4: _o[4],
    5: _o[6],
    6: {'titulo': 'Los dos perfiles de NEAE (fijos; categorías reales y nombres inventados)', 'ops': [
        ('1', '«Mario, con dificultades de aprendizaje por dislexia, que destaca por su expresividad oral, y Lucía, con '
              'necesidades educativas especiales por trastorno por déficit de atención e hiperactividad (en adelante, '
              'TDAH), muy creativa». § Todos los supuestos menos el del tema 1.'),
        ('1', 'En el tema 1, intercambiados: «Mario, con necesidades educativas especiales por trastorno por déficit de '
              'atención e hiperactividad (en adelante, TDAH), muy creativo, y Lucía, con dificultades de aprendizaje por '
              'dislexia, que destaca por su expresividad oral».'),
        ('C', 'Si el enunciado impone otro perfil, con su categoría real, su necesidad y su fortaleza:', [
            e for e in [op[1] for op in _o[7]['ops'] if op[0] == 'C']]),
    ]},
}

# =================================================================================================== 3. Marco
PLANTILLAS['3']['filas'] = [
    {'etiqueta': 'Marco teórico · dos autores',
     'texto': 'Marco teórico. Moya y Luengo (2023) sitúan en las situaciones de aprendizaje el punto donde se integran '
              'todos los elementos del currículo, como aquí, donde [1|acción del reto] moviliza saberes de [área A] y de '
              '[área B]. [2|Autor del bloque y cómo se aplica a la propuesta]'},
    {'etiqueta': 'Marco normativo · tres normas, nunca cuatro',
     'texto': 'Marco normativo. [3|Real Decreto 157/2022: el artículo y lo que dice]. En Andalucía, el '
              f'{D101} (en adelante, Decreto 101/2023), garantiza en su artículo 7.3 un enfoque interdisciplinar, '
              'integrador y holístico, que aquí une [área A] y [área B], con [4|áreas transversales y dónde aparece '
              'cada una]. Por último, [5|tercera norma y lo que se toma de ella].'},
]
OPCIONES['3'] = {
    1: {'titulo': 'Acción del reto (lo que hace el alumnado) y las dos áreas', 'ops': [
        ('1', 'Las de tus supuestos:', [
            'adaptar una leyenda moviliza saberes de Lengua y de Educación Artística § Tema 14.',
            'organizar un mercadillo del trueque moviliza saberes de lectura, escritura y oralidad § Tema 15.',
            'preparar una feria lectora moviliza saberes de Lengua y de Educación Artística § Tema 16.',
            'preparar un juicio simulado moviliza saberes de oralidad y de reflexión sobre la lengua § Tema 17.',
            'grabar un audiolibro moviliza saberes de Lengua y de Educación Artística § Tema 18.',
            'un mismo juego popular moviliza saberes de Educación Física y de Conocimiento del Medio § Tema 1.',
            'un mismo juego moviliza saberes de Lengua y de Matemáticas § Tema 2.',
            'entrevistar a la IA moviliza saberes de Lengua y de Conocimiento del Medio § Tema 6.']),
    ]},
    2: {'titulo': 'Autor del bloque (sin autores de atención a la diversidad)', 'ops': [
        ('1', '**Bloque de Lengua.** «Por su parte, Fabregat et al. (2023) conciben el lenguaje como herramienta de '
              'pensamiento y de construcción del conocimiento, [y por eso / como cuando…]». Cierres de tus supuestos:', [
            '«y por eso reescribir una leyenda en lectura fácil obliga a comprender antes el original» § Tema 14.',
            '«antes de escribir, el alumnado analiza quién emite cada texto, a quién y para qué» § Tema 15.',
            '«y la lectura en familia prolonga ese aprendizaje fuera del aula» § Tema 16.',
            '«que la tertulia construye dialogando sobre lo leído» § Tema 18.']),
        ('1', '**Bloque general.** «Además, Sánchez y Ariza (2026) defienden la conexión del aula con la vida: cuando un '
              'reto moviliza varias áreas, el alumnado comprende para qué sirve lo que estudia[, como…]». Cierres de tus '
              'supuestos:', [
            '«como al recuperar los juegos de sus abuelos para cuidar su salud» § Tema 1.',
            '«como al descubrir los sesgos de la IA» § Tema 6.',
            'Sin cierre, si no cabe § Tema 2.']),
        ('C', 'Una tercera frase sin autor, solo si el tema la pide: el desarrollo motor en quinto (tema 1), qué es una '
              'Comunidad de Aprendizaje (tema 18) o que ninguna variedad lingüística es superior a otra (tema 17).'),
    ], 'nota': 'Sánchez y Ariza (2026) salen de tu Tema 12 y de la «Bibliografía por temas» de la programación.'},
    3: {'titulo': 'Real Decreto 157/2022: qué artículo y qué se dice (primera norma)', 'ops': [
        ('1', f'**Artículo 2, competencias clave.** «El artículo 2 del {RD157}, define las competencias clave como '
              '«desempeños que se consideran imprescindibles para que el alumnado pueda progresar con garantías de éxito '
              'en su itinerario formativo, y afrontar los principales retos y desafíos globales y locales»». § Temas 6, '
              '14, 15, 16 y 18: sirve para todo.'),
        ('C', '**Artículo 6.3, la expresión en todas las áreas.** «Conforme al artículo 6.3 del Real Decreto 157/2022…, '
              'la expresión oral se trabaja en todas las áreas, como al explicar un experimento o justificar un '
              'procedimiento matemático». § Tema 17; equivale al artículo 19.2 de la LOMLOE.'),
        ('C', '**Artículo 11.1, el currículo.** «El artículo 11.1 del Real Decreto 157/2022 define el currículo como el '
              'conjunto de objetivos, competencias, contenidos enunciados en forma de saberes básicos, métodos '
              'pedagógicos y criterios de evaluación». § Tema 2.'),
        ('C', '**Artículo 10.2, situaciones de aprendizaje.** Para la adquisición y el desarrollo de las competencias '
              'clave y de las competencias específicas, el equipo docente planificará situaciones de aprendizaje.'),
        ('D', 'En lugar del artículo, un reto del siglo XXI del anexo I, literal:', [
            e for op in _O2['7.3'][2]['ops'] for e in op[2]]),
    ]},
    4: {'titulo': 'Las áreas transversales del artículo 7.3 y dónde aparece cada una', 'ops': [
        ('1', 'Las de tus supuestos:', [
            '«con Conocimiento del Medio y Matemáticas como áreas transversales, en el plano de la Sevilla de Bécquer y '
            'la media de palabras por frase» § Tema 14.',
            '«con Conocimiento del Medio, Matemáticas y Educación Artística como áreas transversales, en la '
            'reutilización, los vales del trueque y los carteles» § Tema 15.',
            '«con Matemáticas y Educación Artística como áreas transversales, en la gráfica y el pódcast» § Tema 6.',
            '«con Lengua Castellana y Literatura, Matemáticas y Educación Artística como áreas transversales, en la '
            'entrevista, la gráfica y la guía» § Tema 1.']),
        ('D', 'Si el tema es andaluz, se añade al Decreto 101/2023 un objetivo de su artículo 5: «fija como objetivo '
              '«conocer y apreciar la peculiaridad lingüística andaluza en todas sus variedades» (letra ñ)» o «conocer y '
              'respetar el patrimonio cultural de Andalucía» (letra o). § Temas 6, 16 y 17; sigue siendo la misma norma.'),
    ]},
    5: {'titulo': 'Tercera norma: la instrucción del área o, si no hay, la orden o la resolución', 'ops': [
        ('1', '**Lengua o cualquier propuesta con lectura.** «Por último, las Instrucciones de 21 de junio de 2023, de la '
              'Viceconsejería de Desarrollo Educativo y Formación Profesional, sobre el tratamiento de la lectura para el '
              'despliegue de la competencia en comunicación lingüística en Educación Primaria y Educación Secundaria '
              'Obligatoria, conciben la lectura como fenómeno transversal a toda área, pues el alumnado pasa de aprender '
              'a leer a aprender leyendo». § Temas 14, 15, 16 y 18. Lo que se puede tomar, literal:',
         _O2['7.3'][3]['ops'][0][2]),
        ('1', '**Matemáticas.** Instrucciones de 18 de junio de 2024, de la Viceconsejería de Desarrollo Educativo y '
              'Formación Profesional, sobre las medidas para el fomento del razonamiento matemático a través del '
              'planteamiento y la resolución de retos y problemas. Lo que se puede tomar, literal:',
         _O2['7.3'][3]['ops'][1][2]),
        ('C', '**Biblioteca.** Instrucciones de 10 de septiembre de 2025, sobre la organización y funcionamiento de las '
              'bibliotecas escolares: la biblioteca como recurso para la mediación lectora, la alfabetización mediática e '
              'informacional y la inclusión.'),
        ('C', f'**Bloque general, sin lectura ni problemas.** La {ORDEN_31} (en adelante, Orden de 30 de mayo de '
              '2023): «Como el alumnado es una unidad biopsicosocial, no una suma de compartimentos estancos, el '
              'artículo 3 de la Orden de 30 de mayo de 2023 promueve situaciones de aprendizaje que integren las '
              'distintas áreas y atiendan a sus intereses y necesidades». § Tema 1. Con ella, la Orden ya sale aquí con '
              'su nombre completo.'),
        ('C', '**Bloque general, currículo.** «el anexo II de la Orden de 30 de mayo de 2023 vincula, en cada área, las '
              'competencias específicas con los saberes básicos y los criterios de evaluación». § Tema 2.'),
        ('C', '**Digital.** «Por último, la Orden de 29 de marzo de 2021, por la que se establecen los marcos de la '
              'Competencia Digital en el sistema educativo no universitario de la Comunidad Autónoma de Andalucía, '
              'distingue la competencia digital del centro, del profesorado y del alumnado y las familias (artículos 3 a '
              '5)». § Tema 6.'),
        ('D', 'Una resolución de tus temas, si es la que pide el enunciado (por ejemplo, la de 29 de junio de 2026, de '
              'planes y programas). § Una sola: si entra, sale otra.'),
    ], 'nota': 'Tres normas, nunca cuatro: Real Decreto 157/2022 + Decreto 101/2023 + la tercera. La LOE va en la '
               'introducción y los principios pedagógicos, en la metodología.'},
}

# =================================================================================================== 4.1. Centro
_o = _O2['7.5']
_segun = [f for f in PLANTILLAS['4.1']['filas'] if (f.get('etiqueta') or '').startswith('Según el supuesto')
          and not f['texto'].startswith('Familias y entorno.')]
for _k, _f in enumerate(_segun):
    _f['etiqueta'] = f'Según el supuesto · {_k + 1}.º' + (' (el más frecuente)' if _k == 0 else '')
PLANTILLAS['4.1']['filas'] = [
    {'etiqueta': 'Siempre · el decreto, primero',
     'texto': 'A nivel de centro, el Decreto 483/2026, de 31 de agosto, por el que se adoptan medidas para la mejora del '
              'funcionamiento del sistema educativo y de la gestión de la actividad docente en la enseñanza no '
              'universitaria en Andalucía, que modifica al Decreto 328/2010, de 13 de julio, por el que se aprueba el '
              'Reglamento Orgánico de las escuelas infantiles de segundo grado, de los colegios de educación primaria, '
              'de los colegios de educación infantil y primaria, y de los centros públicos específicos de educación '
              'especial (en adelante, Decreto 483/2026 que modifica al 328/2010), sitúa en el Proyecto Educativo los '
              'objetivos generales de mejora del rendimiento escolar y de la calidad educativa, las líneas generales de '
              'actuación pedagógica y la concreción curricular, y los criterios pedagógicos del centro (artículo 21.3, '
              'letras a, b y c). Conforme a ellos, el Equipo Técnico de Coordinación Pedagógica (en adelante, ETCP) '
              '[1|acuerdo del ETCP], y el equipo de ciclo concreta para [curso] [2|lo que concreta el ciclo].'},
    {'etiqueta': 'Siempre · orientación y un criterio pedagógico',
     'texto': 'Antes, la tutoría se reúne con la orientadora del Equipo de Orientación Educativa (en adelante, EOE) y con '
              'el profesorado de Pedagogía Terapéutica (en adelante, PT) y de Audición y Lenguaje (en adelante, AL) para '
              'ajustar las medidas de Mario y Lucía, como el Lector inmersivo de él y la agenda visual de ella. Por '
              'ejemplo, conforme a los criterios pedagógicos del Proyecto Educativo, que [3|criterio pedagógico y su '
              'ejemplo].'},
    {'etiqueta': 'Siempre · programas, familias y memoria',
     'texto': '[4|La coordinación de un plan o programa] [qué aporta]. Como la colaboración con las familias exige '
              'comunicación bidireccional y participación real, no solo información, estas, además de recibir los '
              'avisos por iPasen [y autorizar la difusión], [5|en qué participan]. Las conclusiones se trasladarán a la '
              'memoria de autoevaluación.'},
] + _segun
OPCIONES['4.1'] = {
    1: _o[2],
    2: _o[3],
    3: {'titulo': 'Un criterio pedagógico del Proyecto Educativo, con su ejemplo', 'ops': [
        ('1', '«priorizan el apoyo dentro del aula como medida organizativa de atención a la diversidad, la PT entrará en '
              'clase en [las sesiones de más carga lectora / los grupos interactivos], que se formarán de manera '
              'heterogénea a partir del sociograma». § Todos tus supuestos.'),
        ('C', 'La planificación del tiempo escolar y extraescolar, con la actividad complementaria: «… orientan la '
              'actividad complementaria [visita], que el equipo de ciclo incluye en la programación didáctica».',
         [op[1] for op in _o[6]['ops'] if op[0] == '1'] + [e for op in _o[6]['ops'] if op[0] == 'C' and len(op) > 2
                                                           for e in op[2]][:4]),
        ('C', 'El recurso digital común: ' + _o[7]['ops'][0][1]),
        ('C', 'La cultura andaluza: ' + _o[8]['ops'][0][1]),
    ]},
    4: {'titulo': 'La coordinación de un plan o programa (Resolución de 29 de junio de 2026) y qué aporta', 'ops': [
        ('1', 'Las de tus supuestos:', [
            '«La coordinación de transformación digital apoya el uso de Book Creator y del blog del centro» § Tema 14.',
            '«La coordinación del Plan de Actuación Digital configura las herramientas de IA en la cuenta docente, sin '
            'datos del alumnado» § Tema 6.',
            '«la coordinación de Hábitos de Vida Saludable contacta con el centro de salud, entidad aliada del servicio» '
            '§ Tema 1.',
            '«La coordinación de Aldea aporta pautas de reutilización, y la de Comunica abre la radio escolar» § Tema 15.',
            '«La coordinación de Comunica aporta pautas de oratoria» § Tema 17.',
            '«la coordinación de coeducación aporta un banco de mujeres andaluzas» § Tema 6.']),
        ('C', 'Con el entorno, en la misma frase: ' + _o[11]['ops'][0][1]),
    ]},
    5: {'titulo': 'En qué participan las familias (sin «hijos e hijas»: se dice «el alumnado»)', 'ops': [
        ('1', 'participan como voluntariado en los grupos interactivos. § Tema 14.'),
        ('C', 'Otras de tus supuestos, reescritas con «alumnado»:', [
            'realizan con el alumnado las entrevistas y comparten la mañana activa § Tema 1.',
            'reciben pautas para acompañar el uso de la IA en casa § Tema 6.',
            'colaboran en las entrevistas y forman el jurado popular § Tema 17.',
            'participan en una tertulia literaria de familiares, en la que leen la misma obra que el alumnado § Tema 18.']),
    ] + [op for op in _o[10]['ops'] if op[0] != '1']},
}
for _f in _segun:                                    # los bloques «según el supuesto» conservan sus opciones
    for _m in re.finditer(r'\[(\d+)\|', _f['texto']):
        _n = int(_m.group(1))
        _f['texto'] = _f['texto'].replace(f'[{_n}|', f'[{100 + _n}|')
        OPCIONES['4.1'][100 + _n] = _o[_n]

# =================================================================================================== 4.2
PLANTILLAS['4.2']['filas'] = [
    {'texto': 'A nivel de aula, la propuesta se concreta en la situación de aprendizaje «[título]», dirigida al grupo de '
              '[curso] y planteada desde [área eje], en conexión con [segunda área]. Se desarrolla a lo largo de [1|n.º] '
              'sesiones distribuidas en [n.º] semanas, hasta el [día], [2|efeméride], y culmina en [producto final] ante '
              '[destinatario], en coherencia con el Objetivo de Desarrollo Sostenible (ODS) [3|número y nombre].'},
]

# =================================================================================================== 4.2.1
PLANTILLAS['4.2.1']['filas'] = [
    {'texto': 'La situación de aprendizaje contribuye a que el alumnado [1|objetivo de etapa, desarrollado], objetivo de '
              'etapa [letra]) del artículo 5 del Decreto 101/2023. Conforme al anexo II de la '
              f'{ORDEN_31} (en adelante, Orden de 30 de mayo de 2023), en [área eje] se centra en la competencia '
              'específica [2|n.º e idea], que se valorará mediante el criterio [código], «[criterio, literal]». Moviliza '
              'saberes del bloque de [bloque, descrito y sin códigos], [saber]. Esta competencia conecta con el '
              'descriptor operativo [código] de la competencia [nombre], que implica [lo que dice el descriptor].'},
    {'texto': 'Además, en [3|segunda área] se trabaja la competencia específica [n.º], [idea resumida en una línea].'},
]
OPCIONES['4.2.1'] = {
    1: {'titulo': 'Un solo objetivo de etapa, desarrollado con tus palabras (ni entero ni en siglas)', 'ops': [
        ('1', 'Los de tus supuestos:', [
            '**e) Lengua.** «conozca y utilice de manera apropiada la lengua castellana y desarrolle hábitos de lectura» '
            '§ Temas 14, 15, 16 y 18; en la oralidad, solo la primera parte (tema 17).',
            '**k) Salud.** «valore la salud y utilice la educación física, el deporte y la alimentación como medios para '
            'favorecer su desarrollo personal y social» § Tema 1.',
            '**c) Conflictos.** «adquiera habilidades para la resolución pacífica de conflictos que le permitan '
            'desenvolverse con autonomía en el ámbito escolar» § Tema 2.',
            '**i) Tecnología.** «se inicie en el uso de las tecnologías para aprender, con espíritu crítico ante su '
            'funcionamiento y ante los mensajes que recibe y elabora» § Tema 6.']),
        ('C', 'Los demás, ya desarrollados:', [
            '**g) Matemáticas.** «desarrolle las competencias matemáticas básicas y se inicie en la resolución de '
            'problemas, aplicándolas a situaciones de su vida cotidiana»',
            '**h) Conocimiento del Medio.** «conozca los aspectos fundamentales de las ciencias, la geografía, la '
            'historia y la cultura, y valore y proteja la riqueza patrimonial de su Comunidad»',
            '**j) Educación Artística.** «utilice diferentes representaciones y expresiones artísticas y se inicie en la '
            'construcción de propuestas visuales y audiovisuales»',
            '**a) Convivencia.** «conozca y aprecie los valores y las normas de convivencia y se prepare para el '
            'ejercicio activo de la ciudadanía»',
            '**b) Trabajo en equipo.** «desarrolle hábitos de trabajo individual y de equipo, de esfuerzo y de '
            'responsabilidad en el estudio»',
            '**d) Igualdad.** «conozca, comprenda y respete las diferentes culturas y la igualdad de derechos y '
            'oportunidades de hombres y mujeres»',
            '**m) Emociones.** «desarrolle sus capacidades afectivas y una actitud contraria a la violencia, a los '
            'prejuicios y a los estereotipos sexistas»',
            '**l) Animales.** «conozca y valore los animales más próximos al ser humano y adopte modos de comportamiento '
            'que favorezcan su cuidado»',
            '**n) Educación vial.** «desarrolle hábitos de movilidad activa, autónoma y saludable y actitudes de respeto '
            'que prevengan los accidentes de tráfico»']),
        ('D', 'Los dos de Andalucía: **ñ)** «conozca y aprecie la peculiaridad lingüística andaluza en todas sus '
              'variedades»; **o)** «conozca y respete el patrimonio cultural de Andalucía, reconociéndola como comunidad '
              'de encuentro de culturas».'),
    ], 'nota': 'El literal de cada objetivo, para estudiarlo, en la Parte V de la libreta, apartado 0.2.'},
    2: {'titulo': 'Competencia específica principal: idea, criterio literal, bloque descrito y un descriptor', 'ops': [
        ('1', 'Modelo del tema 14: «en Lengua Castellana y Literatura se centra en la competencia específica 4, comprender '
              'e interpretar textos escritos y multimodales, que se valorará mediante el criterio 4.1.a, «leer de manera '
              'silenciosa y en voz alta textos escritos y multimodales sencillos, identificando el sentido global y la '
              'información relevante…». Moviliza saberes del bloque de comunicación, con las estrategias de comprensión '
              'lectora. Esta competencia conecta con el descriptor operativo CCL2 de la competencia en comunicación '
              'lingüística, que implica comprender, interpretar y valorar textos…».'),
        ('C', 'Modelo del tema 1: «en Educación Física se centra en la competencia específica 1, adoptar un estilo de '
              'vida activo y saludable, que se valorará mediante el criterio 1.1.a, «…». Moviliza saberes del bloque de '
              'vida activa y saludable… Esta competencia conecta con el descriptor operativo STEM5…, que implica '
              'participar en acciones fundamentadas científicamente para promover la salud».'),
        ('C', 'La del área eje en la tabla de elementos de abajo, con su criterio de quinto, su saber y sus descriptores.'),
    ]},
    3: {'titulo': 'Segunda área: solo la competencia específica, resumida en una línea', 'ops': [
        ('1', '«Además, en Educación Artística se trabaja la competencia específica 3, expresar y comunicar de manera '
              'creativa ideas, sentimientos y emociones». § Tema 14.'),
        ('C', '«De forma complementaria, en Conocimiento del Medio se trabaja la competencia específica 4, conocer el '
              'propio cuerpo y desarrollar hábitos saludables fundamentados en el conocimiento científico». § Tema 1.'),
        ('C', 'Lengua: «…la competencia específica 5, producir textos escritos y multimodales coherentes».'),
        ('C', 'Matemáticas: «…la competencia específica 2, resolver situaciones problematizadas con distintas estrategias '
              'y comprobar las soluciones».'),
        ('D', 'Matemáticas 8, la socioafectiva, para emociones o trabajo en equipo: «…la competencia específica 8, '
              'desarrollar destrezas sociales participando en equipos heterogéneos».'),
    ]},
}

# =================================================================================================== 4.2.2
_f = PLANTILLAS['4.2.2']['filas']
_f[1]['texto'] = _f[1]['texto'].replace(
    'y técnicas como [6|técnica 1] y [técnica 2]',
    'y técnicas cooperativas (Alonso et al., 2024) como [6|técnica 1], en la que [cómo funciona], y [técnica 2], en la '
    'que [cómo funciona]')
assert 'Alonso et al., 2024' in _f[1]['texto']
_f[2]['texto'] = ('Por último, conforme a la orientación metodológica que el anexo II de la Orden de 30 de mayo de 2023 '
                  'da a la competencia específica [n.º] de [área], [8|idea clave de la orientación], como [ejemplo en la '
                  'propuesta].')
_m = OPCIONES['4.2.2'][4]['ops']
_m.insert(3, ('C', '**Tecnologías digitales.** Como explican Basilotta y García (2023), las metodologías activas se '
                   'potencian con las tecnologías digitales, como varias IA o Canva. § Tema 6.'))
_m.insert(0, ('1', '**Grupos interactivos (Comunidades de Aprendizaje).** El aula se organiza en grupos heterogéneos que '
                   'rotan cada veinte minutos por varias actividades, dinamizadas por personas voluntarias de las '
                   'familias que promueven la interacción y la ayuda mutua. § Tema 14; una de las actuaciones educativas '
                   'de éxito.'))

# =================================================================================================== 4.2.3
PLANTILLAS['4.2.3']['filas'] = [
    {'etiqueta': 'Apertura',
     'texto': 'La secuencia se desarrolla en [n.º] sesiones a partir del reto de [reto], culmina en [producto y efeméride] '
              'y se organiza en cinco fases.'},
    {'etiqueta': 'Las cinco fases, con su marca del DUA',
     'texto': 'Motivación y activación (sesiones 1 y 2). «[Nombre]»: [qué se hace] (DUA, pauta 3.1). Exploración '
              '(sesiones 3 a 5). «[Nombre]»: [qué se hace]. Estructuración (sesiones 6 a 8). «[Nombre]»: [qué se hace] '
              '(DUA, pauta 8.2). Aplicación (sesiones 9 a 11). «[Nombre]»: [qué se hace, con la actividad '
              'complementaria]. Conclusión y difusión (sesión 12). «[Nombre]»: [producto ante el público] (DUA, pauta '
              '7.2: un reto real y con público).'},
    {'etiqueta': 'Párrafo final',
     'texto': 'En conjunto, la secuencia recorre el contexto primario o familiar, con [ejemplo]; el secundario o escolar, '
              'con [ejemplo]; y el terciario, institucional y social, con [ejemplo]. Alterna el trabajo individual, por '
              'parejas, en pequeño grupo y en gran grupo, en escenarios como [escenarios], y avanza en la taxonomía de '
              'Bloom, de recordar en la activación a crear en [fase]. Emplea recursos como [1|materiales variados] y '
              '[2|herramienta digital], técnicas cooperativas como [técnicas], y una actividad complementaria, [cuál], '
              'en la que confluyen [qué aporta].'},
]

# =================================================================================================== 4.2.4 (fija)
PLANTILLAS['4.2.4'] = {'titulo': TITULOS['4.2.4'], 'filas': [
    {'texto': 'La LOMLOE, en su artículo 71.2, obliga a asegurar los recursos para que el alumnado que requiere una '
              'atención diferente alcance el máximo desarrollo de sus capacidades, y en su artículo 4.3 dispone que las '
              'medidas se rijan por los principios del Diseño Universal para el Aprendizaje (en adelante, DUA). '
              'Siguiendo su versión 3.0 (CAST, 2024), todo el grupo cuenta con las mismas opciones, ya presentes en la '
              'secuencia: activar los conocimientos previos, con el principio de representación y la pauta 3.1, '
              '«conectar el conocimiento previo con el nuevo aprendizaje»; partir de un reto real, con el principio de '
              'compromiso y la pauta 7.2, «optimizar la relevancia, el valor y la autenticidad»; y ofrecer más apoyo, '
              'más tiempo y actividades multinivel, con la pauta 8.2, «optimizar el desafío y el apoyo».'},
    {'texto': 'Además, para cada estudiante con NEAE se concreta un ejemplo. Para Mario, conforme al principio de '
              'representación y a la pauta 2.2, «respaldar decodificación de textos, notaciones matemáticas y '
              'símbolos», [los textos se escuchan antes con el Lector inmersivo]. Para Lucía, conforme al principio de '
              'acción y expresión y a la pauta 6.3, «organizar la información y los recursos», [cada sesión se presenta '
              'en una agenda visual de pasos numerados, con un temporizador].'},
    {'texto': 'En cuanto a las medidas, el capítulo IV de la Orden de 30 de mayo de 2023 distingue medidas generales, '
              'programas y medidas específicas. Se aplican medidas generales del artículo 27, como el apoyo de un '
              'segundo docente en el aula, la tutoría entre iguales y los agrupamientos heterogéneos, y un programa de '
              'refuerzo del aprendizaje de [área] (artículo 29) para el alumnado con dificultades en [aspecto]. '
              'Asimismo, las medidas específicas del artículo 33, recogidas en el informe de evaluación '
              'psicopedagógica, se concretan en el apoyo dentro del aula del profesorado de PT y de AL y en programas '
              'específicos, de conciencia fonológica y lectura para Mario y de atención y autocontrol para Lucía, cuyo '
              'seguimiento se acuerda con el EOE.'},
]}


def renumera():
    """Numera los huecos de cada apartado por orden de aparición y ajusta las claves de OPCIONES."""
    for clave, datos in PLANTILLAS.items():
        mapa, n = {}, 0
        for fila in datos['filas']:
            for m in re.finditer(r'[\[{](\d+)\|', fila['texto']):
                viejo = int(m.group(1))
                if viejo not in mapa:
                    n += 1
                    mapa[viejo] = n
        for fila in datos['filas']:
            fila['texto'] = re.sub(r'([\[{])(\d+)\|', lambda m: f'{m.group(1)}{mapa[int(m.group(2))]}|', fila['texto'])
        if clave in OPCIONES:
            sobran = set(OPCIONES[clave]) - set(mapa)
            assert not sobran, (clave, sobran)
            faltan = set(mapa) - set(OPCIONES[clave])
            assert not faltan, (clave, faltan)
            OPCIONES[clave] = {mapa[k]: v for k, v in OPCIONES[clave].items()}
        else:
            assert not mapa, clave


renumera()
ORDEN = list(TITULOS)
