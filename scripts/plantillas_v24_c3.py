"""Plantillas por importancia, versión 24: 4.2.1. Concreción curricular y 4.2.2. Metodología.

4.2.1: poco texto, con tu frase; debajo, los objetivos de etapa y tu tabla de elementos curriculares de la libreta
definitiva, tal cual, más las tres filas que pidieron tus supuestos (Lengua 4, Lengua 6 y Educación Física 1),
comprobadas en el anexo II de la Orden de 30 de mayo de 2023.
4.2.2: la plantilla de la versión 22.5, con las técnicas cooperativas (Alonso et al., 2024) explicadas y los ejemplos
de tus supuestos (temas 1, 2, 6 y 14 a 18) por bloques.
Marcas: [n|hueco] con opciones; [hueco] libre; **negrita**; « § » abre la nota gris (tema o fuente).
"""
from plantillas_v24_c1 import ORDEN_30

# ================================================================================================= 4.2.1
OBJETIVOS = {
    'titulo': 'Los objetivos de etapa (artículo 5 del Decreto 101/2023), literales',
    'cab': ['Letra y tema', 'Texto literal'],
    'anchos': [3.4, 13.6],
    'negrita_col0': True,
    'filas': [
        ['a) Convivencia', 'Conocer y apreciar los valores y las normas de convivencia, aprender a obrar de acuerdo con '
                           'ellas de forma empática, prepararse para el ejercicio activo de la ciudadanía y respetar '
                           'los derechos humanos, así como el pluralismo propio de una sociedad democrática.'],
        ['b) Cualquier propuesta', 'Desarrollar hábitos de trabajo individual y de equipo, de esfuerzo y de '
                                   'responsabilidad en el estudio, así como actitudes de confianza en sí mismo, '
                                   'iniciativa personal, sentido crítico, curiosidad, interés y creatividad en el '
                                   'aprendizaje y espíritu emprendedor.'],
        ['c) Conflictos', 'Adquirir habilidades para la resolución pacífica de conflictos y la prevención de la '
                          'violencia, que le permitan desenvolverse con autonomía en el ámbito escolar y familiar, así '
                          'como en los grupos sociales con los que se relaciona.'],
        ['d) Igualdad e interculturalidad', 'Conocer, comprender y respetar las diferentes culturas, así como las '
                                            'diferencias entre las personas, la igualdad de derechos y oportunidades '
                                            'de hombres y mujeres y la no discriminación de personas por motivos de '
                                            'etnia, orientación o identidad sexual, religión o creencias, discapacidad '
                                            'u otras condiciones, así como reconocer la interculturalidad existente en '
                                            'Andalucía.'],
        ['e) Lengua', 'Conocer y utilizar de manera apropiada la lengua castellana y desarrollar hábitos de lectura.'],
        ['f) Lengua extranjera', 'Adquirir en, al menos, una lengua extranjera la competencia comunicativa básica que '
                                 'le permita expresar y comprender mensajes sencillos y desenvolverse en situaciones '
                                 'cotidianas.'],
        ['g) Matemáticas', 'Desarrollar las competencias matemáticas básicas e iniciarse en la resolución de problemas '
                           'que requieran la realización de operaciones elementales de cálculo, conocimientos '
                           'geométricos y estimaciones, así como ser capaces de aplicarlos a las situaciones de su vida '
                           'cotidiana.'],
        ['h) Conocimiento del Medio', 'Conocer los aspectos fundamentales de las Ciencias de la Naturaleza, las '
                                      'Ciencias Sociales, la Geografía, la Historia y la Cultura, así como reconocer, '
                                      'valorar y proteger la riqueza patrimonial, paisajística, social, '
                                      'medioambiental, histórica y cultural de su Comunidad.'],
        ['i) Tecnología', 'Desarrollar las competencias tecnológicas básicas e iniciarse en su utilización, '
                          'desarrollando un espíritu crítico ante su funcionamiento y los mensajes que recibe y '
                          'elabora.'],
        ['j) Educación Artística', 'Utilizar diferentes representaciones y expresiones artísticas, e iniciarse en la '
                                   'construcción de propuestas visuales y audiovisuales.'],
        ['k) Salud', 'Valorar la higiene y la salud, aceptar el propio cuerpo y el de las demás personas, respetar las '
                     'diferencias propias y ajenas y utilizar la educación física, el deporte y la alimentación como '
                     'medios para favorecer el desarrollo personal y social.'],
        ['l) Animales', 'Conocer y valorar los animales más próximos al ser humano y adoptar modos de comportamiento '
                        'que favorezcan la empatía y su cuidado.'],
        ['m) Emociones', 'Desarrollar capacidades afectivas en todos los ámbitos de su personalidad y en sus '
                         'relaciones con las demás personas, así como una actitud contraria a la violencia, a los '
                         'prejuicios de cualquier tipo y a los estereotipos sexistas.'],
        ['n) Educación vial', 'Desarrollar hábitos cotidianos de movilidad activa, autónoma y saludable, fomentando la '
                              'educación vial y actitudes de respeto que incidan en la prevención de los accidentes de '
                              'tráfico.'],
        ['ñ) Habla andaluza', 'Conocer y apreciar la peculiaridad lingüística andaluza en todas sus variedades.'],
        ['o) Patrimonio andaluz', 'Conocer y respetar el patrimonio cultural de Andalucía, partiendo del conocimiento y '
                                  'de la comprensión de nuestra cultura, reconociendo a Andalucía como comunidad de '
                                  'encuentro de culturas.'],
    ],
}

# Tu tabla de la libreta definitiva, tal cual (cada línea, un párrafo de la celda), con tres filas añadidas
_CMN, _LCL, _MAT, _EAR, _EF = 'F1EDB0', 'F4C9C3', 'C0E8EB', 'F7DEA5', 'E2EFD9'
_CCL1 = 'CCL1: se expresa de forma oral y escrita e interactúa.'
_CD2 = 'CD2: crea contenidos digitales para expresar ideas.'
_STEM1 = 'STEM1: resuelve problemas con razonamiento matemático.'
_STEM2 = 'STEM2: explica fenómenos del entorno científicamente.'
_STEM5 = 'STEM5: cuida la salud y el medio ambiente.'
_CPSAA2 = 'CPSAA2: consolida hábitos saludables físicos y mentales.'
TABLA_CURRICULAR = {
    'titulo': 'Tu tabla de elementos curriculares de quinto (libreta definitiva), tal cual, con tres filas añadidas',
    'cab': ['Área', 'CE resumida', 'CEv 5.º', 'Saberes básicos más relevantes', 'DO'],
    'anchos': [1.6, 6.0, 6.0, 7.6, 4.5],
    'fondo_cab': '70E1E1',
    'negrita_col0': True,
    'filas': [
        # --- Conocimiento del Medio
        ['CMN',
         '1. Utilizar dispositivos y recursos digitales de forma segura, responsable y eficiente, para buscar '
         'información, comunicarse y trabajar en equipo y para reelaborar y crear contenido digital.',
         '1.1.a Utilizar recursos digitales de forma segura y adecuada, buscando información, trabajando en equipo y '
         'creando contenidos digitales sencillos.',
         'B. Tecnología y digitalización → Digitalización del entorno personal de aprendizaje: recursos digitales, '
         'búsqueda segura de información, privacidad en Internet, comunicación digital, bienestar digital.',
         'CD1: busca información en internet con sentido crítico.\n' + _CD2 + '\nSi es de robótica: CD5 en vez de '
         'CD1.'],
        ['',
         '2. Plantear y dar respuesta a cuestiones científicas sencillas, utilizando técnicas, instrumentos y modelos '
         'científicos, para interpretar y explicar hechos y fenómenos del medio natural, social y cultural.',
         '2.2.a Buscar, seleccionar y comenzar a utilizar mecanismos para contrastar información de fuentes fiables, '
         'utilizándola en investigaciones sobre el medio natural, social y cultural.',
         'A. Cultura científica → Iniciación en la actividad científica: fases de la investigación, instrumentos de '
         'medida, vocabulario científico, curiosidad y ensayo-error.\nA. Cultura científica → La vida en nuestro '
         'planeta: rocas y minerales, formación del relieve.\nC. Sociedades y territorios → Sociedades en el tiempo '
         '(supuestos de historia): fuentes históricas, Edad Media y Moderna, las tres culturas, la mujer en la '
         'historia, patrimonio andaluz.',
         _CCL1 + '\n' + _STEM2],
        ['',
         '4. Conocer y tomar conciencia del propio cuerpo y de las emociones propias y ajenas, desarrollando hábitos '
         'saludables, para conseguir el bienestar físico, emocional y social.',
         '4.2.a Valorar hábitos de vida saludables, partiendo del conocimiento de las funciones vitales y valorando '
         'la alimentación equilibrada, el ejercicio, el descanso y la higiene.',
         'A. Cultura científica → La vida en nuestro planeta: funciones vitales, cambios de la pubertad, alimentación '
         'saludable, salud emocional y social, primeros auxilios.',
         _STEM5 + '\n' + _CPSAA2],
        ['',
         '6. Identificar las causas y consecuencias de la intervención humana en el entorno, para mejorar la '
         'capacidad de afrontar problemas y buscar soluciones, y para poner en práctica estilos de vida sostenibles.',
         '6.2.a Promover una actitud emprendedora en la búsqueda y evaluación de propuestas para afrontar problemas '
         'ecosociales, partiendo del análisis crítico de la intervención humana.',
         'C. Sociedades y territorios → Conciencia ecosocial: cambio climático, responsabilidad ecosocial, desarrollo '
         'sostenible y ODS, consumo responsable, huella ecológica y 3R, ciudad sostenible.',
         _STEM2 + '\n' + _STEM5],
        # --- Lengua
        ['LCL',
         '3. Producir textos orales y multimodales con coherencia y claridad, para expresar ideas y sentimientos, '
         'construir conocimiento y participar con actitud cooperativa en interacciones orales.',
         '3.1.a Producir textos orales y multimodales de manera autónoma, coherente y fluida, utilizando '
         'correctamente recursos verbales y no verbales básicos.',
         'B. Comunicación → Contexto: situación y propósito comunicativo.\nB. Comunicación → Géneros discursivos: '
         'narración, descripción, diálogo, exposición, argumentación.\nB. Comunicación → Procesos: interacción oral, '
         'escucha activa, producción oral, cortesía lingüística.\nC. Educación literaria: lectura expresiva y '
         'dramatización de literatura popular andaluza.',
         _CCL1 + '\n' + _CD2],
        ['',
         '4. Comprender e interpretar textos escritos y multimodales, reconociendo el sentido global, las ideas '
         'principales y la información explícita e implícita, para construir conocimiento. § Añadida: temas 14 y 18',
         '4.1.a Leer de manera silenciosa y en voz alta textos escritos y multimodales sencillos, identificando el '
         'sentido global y la información relevante, realizando inferencias directas de manera acompañada y superando '
         'la interpretación literal para construir conocimiento.',
         'B. Comunicación → Procesos: comprensión lectora antes, durante y después de la lectura, ideas relevantes, '
         'sentido global e inferencias, valoración crítica, lectura compartida y expresiva.\nC. Educación literaria: '
         'interpretación acompañada y compartida de las obras en conversaciones literarias, libros ilustrados.',
         'CCL2: comprende, interpreta y valora textos para construir conocimiento.\nCCL3: busca, selecciona y '
         'contrasta información de varias fuentes.'],
        ['',
         '5. Producir textos escritos y multimodales con corrección básica, secuenciando los contenidos y aplicando '
         'estrategias de planificación, textualización, revisión y edición, para construir conocimiento y dar '
         'respuesta a demandas comunicativas.',
         '5.1.a Producir textos escritos y multimodales coherentes, seleccionando el modelo discursivo adecuado y '
         'movilizando estrategias de planificación, redacción, revisión y edición.',
         'B. Comunicación → Géneros discursivos: tipologías textuales, coherencia, cohesión y adecuación.\nB. '
         'Comunicación → Procesos: planificación, textualización, revisión, ortografía y autocorrección.\nC. '
         'Educación literaria: creación de textos de intención literaria.',
         _CCL1 + '\n' + _CD2],
        ['',
         '6. Buscar, seleccionar y contrastar información de dos o más fuentes, evaluando su fiabilidad y '
         'reconociendo riesgos de manipulación y desinformación, para transformarla en conocimiento y comunicarla de '
         'manera creativa. § Añadida: tema 6',
         '6.1.a Localizar, seleccionar y contrastar información de distintas fuentes, incluidas las digitales, '
         'citándolas, iniciándose en la evaluación de su fiabilidad y recreándolas mediante la adaptación creativa de '
         'modelos dados.',
         'B. Comunicación → Procesos: alfabetización mediática e informacional, búsqueda de información en distintas '
         'fuentes, reconocimiento de autoría, valoración crítica y comunicación creativa de la información, '
         'biblioteca y recursos digitales del aula.',
         'CCL3: busca, selecciona y contrasta información de varias fuentes.\nCD1: busca información en internet con '
         'sentido crítico.'],
        ['',
         '7. Leer de manera autónoma obras diversas, atendiendo a sus gustos e intereses y compartiendo experiencias '
         'de lectura, para iniciar la construcción de la identidad lectora y fomentar el gusto por la lectura.',
         '7.1.a Leer de manera autónoma textos de diversos autores y autoras ajustados a sus gustos, progresando en '
         'la construcción de su identidad lectora para conseguir que sea fuente de placer.',
         'C. Educación literaria: lectura autónoma, literatura popular andaluza, conversaciones literarias, identidad '
         'lectora, biblioteca escolar.\nB. Comunicación → Procesos: comprensión lectora antes, durante y después de '
         'leer.',
         _CCL1 + '\nCCL4: lee obras diversas por placer y según sus gustos.'],
        # --- Matemáticas
        ['MAT',
         '1. Interpretar situaciones de la vida cotidiana, proporcionando una representación matemática mediante '
         'conceptos, herramientas y estrategias, para analizar la información más relevante.',
         '1.1.a Reconocer, interpretar e iniciarse en la comprensión de problemas de la vida cotidiana mediante la '
         'reformulación de la pregunta, comprendiendo y describiendo mensajes verbales, escritos o visuales.',
         'A. Sentido numérico → Cantidad, Razonamiento proporcional y Educación financiera: orden de magnitud, '
         'proporcionalidad, consumo responsable, precios y rebajas.\nD. Sentido algebraico → Modelo matemático: '
         'modelización de situaciones cotidianas.',
         _STEM1 + '\n' + _STEM2],
        ['',
         '2. Resolver situaciones problematizadas, aplicando diferentes técnicas, estrategias y formas de '
         'razonamiento, para explorar distintas maneras de proceder, obtener soluciones y asegurar su validez.',
         '2.2.a Obtener posibles soluciones de un problema, seleccionando entre varias estrategias conocidas, '
         'tanteando, realizando analogías y comenzando a descomponer el problema en partes.',
         'A. Sentido numérico → Sentido de las operaciones: cálculo mental, elección de operaciones.\nB. Sentido de '
         'la medida → Medición: instrumentos y unidades.\nC. Sentido espacial → Figuras geométricas y Localización: '
         'clasificación y propiedades de figuras, planos y mapas de Andalucía.\nD. Sentido algebraico → Modelo '
         'matemático: invención de problemas.',
         _STEM1 + '\n' + _STEM2],
        ['',
         '6. Comunicar y representar conceptos, procedimientos y resultados matemáticos, utilizando el lenguaje oral, '
         'escrito, gráfico y multimodal, para dar significado y permanencia a las ideas matemáticas.',
         '6.2.a Comenzar a comunicar en diferentes formatos las conjeturas y procesos matemáticos, utilizando '
         'lenguaje matemático adecuado, con el propósito de transmitir información matemática.',
         'A. Sentido numérico → Relaciones: sistema de numeración decimal.\nE. Sentido estocástico → Organización y '
         'análisis de datos e Incertidumbre: tablas y gráficos, interpretación crítica, azar y probabilidad.',
         _CCL1 + '\n' + _STEM2],
        ['',
         '8. Desarrollar destrezas sociales, reconociendo y respetando las emociones y la diversidad y participando '
         'en equipos heterogéneos, para construir una identidad positiva como estudiante de matemáticas y crear '
         'relaciones saludables. § «saludables», añadido: en tu tabla faltaba',
         '8.1.a Participar, colaborar y ayudar en el trabajo colectivo, implicándose en retos matemáticos, valorando '
         'la diversidad y estableciendo relaciones saludables basadas en el respeto y la igualdad.',
         'F. Sentido socioafectivo → Creencias, actitudes y emociones propias: autorregulación emocional, el error '
         'como oportunidad, superación de la frustración, esfuerzo y perseverancia, mujeres matemáticas andaluzas.\n'
         'F. Sentido socioafectivo → Trabajo en equipo, inclusión, respeto y diversidad: respeto a las emociones '
         'ajenas, gestión de conflictos, roles cooperativos, proyectos vinculados a los ODS.',
         'CPSAA3: trabaja en grupo con estrategias cooperativas.\nCC2: participa en la comunidad dialogando.'],
        # --- Educación Artística
        ['EAR',
         '3. Expresar y comunicar de manera creativa ideas, sentimientos y emociones, experimentando con las '
         'posibilidades del sonido, la imagen, el cuerpo y los medios digitales, para producir obras propias.',
         '3.1.a. Producir obras propias básicas, utilizando algunas posibilidades expresivas del cuerpo, el sonido, '
         'la imagen y los medios digitales básicos y mostrando confianza en las capacidades propias.',
         'A. Recepción y análisis: recursos expresivos.\nB. Creación e interpretación: proceso creativo, medios y '
         'técnicas.\nC. Artes plásticas, visuales y audiovisuales o D. Música y artes escénicas y performativas: '
         'según la producción del supuesto (dibujo, collage, canción, dramatización).',
         _CCL1 + '\nCCEC3: se expresa creativamente con el arte.'],
        # --- Educación Física (añadida)
        ['EF',
         '1. Adoptar un estilo de vida activo y saludable, practicando regularmente actividades físicas, lúdicas y '
         'deportivas y adoptando comportamientos que potencien la salud física, mental y social, para interiorizar '
         'hábitos de actividad física que contribuyan al bienestar. § Añadida: tema 1',
         '1.1.a Identificar los efectos beneficiosos a nivel físico y mental de la actividad física, lúdica y '
         'deportiva como paso previo para su integración en la vida diaria, analizando situaciones cotidianas.',
         'A. Vida activa y saludable → Salud física: efectos beneficiosos de un estilo de vida activo, alimentación '
         'saludable e hidratación, educación postural, higiene y descanso, responsabilidad en el cuidado del cuerpo.\n'
         'A. Vida activa y saludable → Salud social: efectos de los malos hábitos, aceptación de distintas tipologías '
         'corporales.',
         _STEM5 + '\n' + _CPSAA2],
    ],
    'fondos': [_CMN] * 4 + [_LCL] * 5 + [_MAT] * 4 + [_EAR, _EF],
    'combinar': [(0, 3, 0), (4, 8, 0), (9, 12, 0)],
}

COMPETENCIAS_CLAVE = [
    'CCL: competencia en comunicación lingüística', 'CP: competencia plurilingüe',
    'STEM: competencia matemática y competencia en ciencia, tecnología e ingeniería', 'CD: competencia digital',
    'CPSAA: competencia personal, social y de aprender a aprender', 'CC: competencia ciudadana',
    'CE: competencia emprendedora', 'CCEC: competencia en conciencia y expresión culturales',
]

CONCRECION = {
    'titulo': '4.2.1. Concreción curricular',
    'epigrafe': '4.2.1. CONCRECIÓN CURRICULAR',
    'reglas': [
        'Poco texto: un objetivo de etapa; la competencia del área eje, con su criterio, su saber y dos descriptores; '
        'y una sola competencia de la segunda área.',
        'El objetivo de etapa, desarrollado con tus palabras y con su letra: ni entero ni en siglas.',
        'La Orden de 30 de mayo de 2023, con su título entero la primera vez; si ya salió en el marco normativo, '
        'basta el nombre corto.',
        'El criterio, parafraseado; el bloque de saberes, descrito y sin código.',
        'Todo sale de tu tabla. Solo se ha añadido lo que necesitó algún supuesto: Lengua 4, Lengua 6 y Educación '
        'Física 1.',
    ],
    'cuerpo': [
        ('plantilla', 'Siempre · párrafo 1: objetivo de etapa y competencia del área eje',
         'La situación de aprendizaje contribuye al objetivo de etapa [1|desarrollado, con su letra], recogido en el '
         'artículo 5 del Decreto 101/2023. Conforme al anexo II de la ' + ORDEN_30 + ' (en adelante, Orden de 30 de '
         'mayo de 2023), se centra en [área eje] con la competencia específica [2|n.º], referida a [idea central], '
         'que se valorará mediante el criterio de evaluación [código], [parafraseado]. Moviliza saberes básicos del '
         'bloque [descrito, sin código]; en particular, [saber]. Esta competencia se vincula con los descriptores '
         'operativos [código 1] y [código 2] y contribuye así a la competencia [competencia clave].'),
        ('hueco', 1, 'Objetivo de etapa, desarrollado y con su letra (los quince, literales, en la tabla de abajo)'),
        ('bloques', [
            ('todos', [
                ('C', 'Para cualquier propuesta: b), desarrollar hábitos de trabajo individual y de equipo, de esfuerzo '
                      'y de responsabilidad en el estudio.'),
                ('D', 'Los dos propios de Andalucía, para el patrimonio, el flamenco o la oralidad: ñ), conocer y '
                      'apreciar la peculiaridad lingüística andaluza en todas sus variedades, y o), conocer y respetar '
                      'el patrimonio cultural de Andalucía.'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos, en infinitivo para la frase nueva:', [
                    'k), valorar la salud y utilizar la educación física, el deporte y la alimentación como medios '
                    'para favorecer el desarrollo personal y social § Tema 1',
                    'c), adquirir habilidades para la resolución pacífica de conflictos que permitan desenvolverse '
                    'con autonomía en el ámbito escolar § Tema 2',
                    'i), iniciarse en el uso de las tecnologías para aprender, con espíritu crítico ante su '
                    'funcionamiento y ante los mensajes que recibe y elabora § Tema 6',
                ]),
                ('C', 'Según el tema, en la tabla: a) convivencia, d) igualdad e interculturalidad, m) emociones o '
                      'n) educación vial.'),
            ]),
            ('lengua', [
                ('1', 'e), conocer y utilizar de manera apropiada la lengua castellana y desarrollar hábitos de '
                      'lectura. § Temas 14, 15, 16 y 18; en el 17, sin «hábitos de lectura»'),
                ('C', 'Si el tema es el habla andaluza: ñ), conocer y apreciar la peculiaridad lingüística andaluza en '
                      'todas sus variedades.'),
            ]),
            ('mates', [
                ('1', 'g), desarrollar las competencias matemáticas básicas e iniciarse en la resolución de problemas '
                      'de su vida cotidiana.'),
            ]),
            ('como', [
                ('1', 'h), conocer los aspectos fundamentales de las ciencias, la geografía y la historia, y valorar y '
                      'proteger la riqueza patrimonial y medioambiental de su comunidad.'),
                ('C', 'o), conocer y respetar el patrimonio cultural de Andalucía.'),
            ]),
            ('artistica', [
                ('1', 'j), utilizar diferentes representaciones y expresiones artísticas e iniciarse en la '
                      'construcción de propuestas visuales y audiovisuales.'),
            ]),
        ]),
        ('hueco', 2, 'Competencia específica del área eje, con su criterio de quinto, su saber y dos descriptores (de '
                     'tu tabla)'),
        ('bloques', [
            ('todos', [
                ('1', 'La del área eje en tu tabla de abajo: el criterio, parafraseado; el bloque de saberes, descrito '
                      'y sin código; y los dos descriptores, con la competencia clave a la que pertenecen.'),
                ('p', 'La competencia clave, por las letras del descriptor (artículo 9 del Real Decreto 157/2022):',
                 COMPETENCIAS_CLAVE),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'Educación Física 1, adoptar un estilo de vida activo y saludable; criterio 1.1.a; bloque de vida '
                    'activa y saludable; STEM5 § Tema 1',
                    'Lengua 5, producir textos escritos y multimodales; criterio 5.1.a, como el reglamento del juego; '
                    'bloque de comunicación; CCL1 § Tema 2',
                    'Lengua 6, buscar, seleccionar y contrastar información evaluando su fiabilidad; criterio 6.1.a; '
                    'alfabetización mediática e informacional; CCL3 § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'Lengua 4, comprender e interpretar textos escritos y multimodales; criterio 4.1.a; estrategias '
                    'de comprensión lectora; CCL2 § Temas 14 y 18',
                    'Lengua 5, producir textos escritos y multimodales; criterio 5.1.a, como el anuncio, el cartel o '
                    'la invitación; géneros discursivos; CCL1 § Tema 15',
                    'Lengua 7, leer de manera autónoma para disfrutar de la lectura; criterio 7.1.a; identidad '
                    'lectora y biblioteca; CCL4 § Tema 16',
                    'Lengua 3, producir textos orales y participar en interacciones orales; criterio 3.1.a; '
                    'producción oral, prosodia y comunicación no verbal; CCL1 § Tema 17',
                ]),
            ]),
        ]),
        ('plantilla', 'Siempre · párrafo 2: la segunda área',
         'Asimismo, desde [3|segunda área] se desarrolla la competencia específica [n.º], que persigue [idea '
         'resumida]. Estos elementos se movilizan en la secuencia que se describe más adelante.'),
        ('hueco', 3, 'Segunda área: solo su competencia específica más importante, resumida en una línea'),
        ('bloques', [
            ('todos', [
                ('1', 'Lengua o Matemáticas, que casi siempre están: «Asimismo, desde Lengua Castellana y Literatura '
                      'se desarrolla la competencia específica 5, que persigue producir textos escritos y multimodales '
                      'coherentes».'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', [
                    'Conocimiento del Medio 4: conocer el propio cuerpo y desarrollar hábitos saludables fundamentados '
                    'en el conocimiento científico § Tema 1',
                    'Matemáticas 8: el trabajo en equipos heterogéneos con roles asignados § Tema 2',
                    'Conocimiento del Medio 8: reconocer y valorar la diversidad y la igualdad de género § Tema 6; no '
                    'está en tu tabla',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', [
                    'Educación Artística 3: expresar y comunicar de manera creativa ideas, sentimientos y emociones '
                    '§ Temas 14, 16 y 18',
                    'Lengua 4: comprender e interpretar textos escritos y multimodales § Tema 15',
                    'Lengua 1: reconocer la diversidad lingüística y rechazar los prejuicios lingüísticos § Tema 17; '
                    'no está en tu tabla',
                ]),
            ]),
            ('mates', [
                ('C', '«…desde Matemáticas se desarrolla la competencia específica 2, que persigue resolver situaciones '
                      'problematizadas con distintas estrategias y comprobar las soluciones».'),
                ('D', 'Matemáticas 8, la socioafectiva, para supuestos de emociones o de trabajo en equipo: «…la '
                      'competencia específica 8, que persigue desarrollar destrezas sociales participando en equipos '
                      'heterogéneos». § Tu tabla de elementos'),
            ]),
            ('como', [
                ('C', '«…desde Conocimiento del Medio Natural, Social y Cultural se desarrolla la competencia '
                      'específica 6, que persigue identificar las causas y consecuencias de la intervención humana '
                      'para actuar de forma sostenible».'),
            ]),
            ('artistica', [
                ('C', 'Si el producto es artístico: «…desde Educación Artística se desarrolla la competencia específica '
                      '3, que persigue expresar ideas y emociones con el sonido, la imagen, el cuerpo y los medios '
                      'digitales».'),
            ]),
        ]),
        ('tabla', OBJETIVOS),
        ('horizontal', True),
        ('tabla', TABLA_CURRICULAR),
        ('texto', 'Colores de tu tabla: amarillo, Conocimiento del Medio; rosa, Lengua; azul, Matemáticas; naranja, '
                  'Educación Artística; y verde, Educación Física, la única área nueva. Las tres filas añadidas (Lengua '
                  '4, Lengua 6 y Educación Física 1) se han comprobado en el anexo II de la Orden de 30 de mayo de '
                  '2023; como tus competencias, van resumidas, y sus criterios, literales.'),
        ('horizontal', False),
    ],
}

# ================================================================================================= 4.2.2
ARTICULO_6 = {
    'titulo': 'Si el supuesto pide otro principio: el artículo 6 por bloques (tu libreta definitiva)',
    'cab': ['Bloque', 'Principio pedagógico (tu libreta)', 'Así lo escribiste en tus supuestos'],
    'anchos': [3.0, 7.6, 6.4],
    'negrita_col0': True,
    'filas': [
        ['LCL', 'a) La lectura constituye un factor fundamental para el desarrollo de las competencias clave '
                'permitiendo que el alumnado desarrolle destrezas orales básicas, el debate y la oratoria.',
         'la lectura, a la que dedica su primer principio pedagógico (letra a), con un tiempo diario no inferior a '
         'treinta minutos, aquí dedicado a las leyendas § Tema 14; igual en los temas 15, 16 y 18\n«potenciando '
         'aspectos clave como el debate y la oratoria» (letra a), con el juicio simulado § Tema 17'],
        ['TIC', 'c) Desde las distintas áreas se favorecerá la integración y la utilización de las tecnologías de la '
                'información y la comunicación.',
         'con la inteligencia artificial § Tema 6\ncon los libros digitales § Tema 14'],
        ['CMN', 'd) Se trabajarán elementos curriculares relacionados con el desarrollo sostenible y el medio '
                'ambiente, el funcionamiento del medio físico y natural y el impacto de la actividad humana sobre el, '
                'para fomentar la contribución activa en la defensa, conservación y mejora de nuestro entorno '
                'medioambiental',
         'el desarrollo sostenible y el medio ambiente (letra d), con la reutilización de objetos § Tema 15'],
        ['DIVERSIDAD', 'e) Se potenciará el Diseño Universal para el Aprendizaje (DUA) con objeto de garantizar una '
                       'efectiva educación inclusiva.', '—'],
        ['INTELIGENCIA EMOCIONAL', 'f) Fomento del uso de herramientas de inteligencia emocional, así como '
                                   'estrategias de gestión de emociones, la empatía y resolución de conflictos.', '—'],
        ['ANDALUZA/ ART', 'g) El patrimonio cultural y natural de nuestra comunidad, su historia, sus paisajes, su '
                          'folclore, las distintas variedades de la modalidad lingüística andaluza, la diversidad de '
                          'sus manifestaciones artísticas',
         'en seis de tus ocho supuestos: los ejemplos, en el hueco 2'],
        ['CONVIVENCIA', 'h) Se favorecerá la resolución pacífica de conflictos y modelos de convivencia basados en la '
                        'diversidad, tolerancia y el respeto.',
         'con los juegos cooperativos § Tema 2'],
        ['PROYECTOS § Añadida', 'i) «…se dedicará un tiempo del horario lectivo a la realización de proyectos '
                                'significativos para el alumnado, así como a la resolución colaborativa de problemas, '
                                'reforzando la autoestima, la autonomía, el emprendimiento, la reflexión y la '
                                'responsabilidad del alumnado». § Literal del decreto',
         'la realización de proyectos significativos (letra i), con el servicio a los abuelos § Tema 1\nlos '
         'proyectos significativos y la «resolución colaborativa de problemas» (letra i), con el diseño de cada juego '
         '§ Tema 2'],
        ['MAT', 'j) Se desarrollarán actividades para profundizar en las habilidades y métodos de recopilación, de '
                'sistematización y de presentación de la información, para aplicar procesos de análisis, de '
                'observación y de experimentación, mejorando habilidades de cálculo y desarrollando la capacidad de '
                'resolución de problemas, fortaleciendo el razonamiento matemático.', '—'],
    ],
}

ORIENTACIONES = {
    'titulo': 'Orientaciones metodológicas de cada área',
    'cab': ['Lengua Castellana y Literatura', 'Matemáticas', 'Conocimiento del Medio Natural, Social y Cultural',
            'Educación Artística'],
    'anchos': [4.25, 4.25, 4.25, 4.25],
    'filas': [
        ['★ Cuatro destrezas integradas', 'Alfabetización matemática', 'Actitudes responsables y democráticas',
         'Desarrollo integral y creativo'],
        ['Uso eficaz y ético de la palabra', '★ Carácter instrumental', 'Proyecto vital con éxito',
         '★ Raíces andaluzas y flamenco'],
        ['Progreso gradual e individual', 'Estructurar la realidad', 'Transformar el mundo sosteniblemente',
         'Arte sostenible'],
        ['Aprecio de la diversidad lingüística', 'Espacio, medida e incertidumbre', 'Perspectiva sistémica del entorno',
         '★ Recepción y producción'],
        ['Reflexionar, comprender y producir textos', 'Razonar y argumentar', 'Fuentes fiables, ciudadanía global',
         'Sentido crítico cultural'],
        ['★ Alfabetización mediática e informacional', 'Datos y pensamiento computacional',
         '★ Indagación y pensamiento crítico', 'Diálogo intercultural'],
        ['★ Lectura literaria compartida', 'Comprender el entorno', '★ Indagación interdisciplinar', 'El arte comunica'],
        ['Reflexión sobre la lengua', 'Formular, resolver, interpretar', 'Comprender y conservar el entorno',
         'Evitar estereotipos'],
        ['Paz a través del lenguaje', 'Decisiones fundamentadas', '★ Investigar como científicos',
         '★ Conservar el patrimonio andaluz'],
        ['★ Construcción, no transmisión', '★ Problemas como método', 'Método científico y descubrimiento',
         'Descubrir, investigar, expresar'],
        ['★ Situaciones comunicativas reales', 'Problemas de la vida diaria', 'Cuerpo, salud y energía',
         '★ Contextos cercanos y significativos'],
        ['Interacción y colaboración', 'Seis sentidos matemáticos', 'Cultura del esfuerzo', 'Transformar la sociedad'],
        ['Tratamiento integrado de las lenguas', 'Gestión de las emociones', 'Proyectos de diseño cooperativos', ''],
        ['', '★ El error como aprendizaje', 'Herramientas digitales seguras', ''],
        ['', 'Referentes, hombres y mujeres', '★ Alumnado protagonista', ''],
        ['', '★ Experiencial y manipulativa', 'De las tecnologías de la información a las del aprendizaje', ''],
        ['', '★ Juego y magia educativa', '★ Retos locales y globales', ''],
        ['', '', 'Pensamiento histórico', ''],
        ['', '', 'Hábitos sostenibles y Objetivos de Desarrollo Sostenible', ''],
        ['', '', '★ Andalucía en primer plano', ''],
    ],
    'fondo_cab': 'E7E6E6',
}

METODOLOGIA = {
    'titulo': '4.2.2. Metodología',
    'epigrafe': '4.2.2. METODOLOGÍA',
    'reglas': [
        'El artículo 6, solo aquí: tres principios, cada uno con su ejemplo en la propuesta. Después, el 7.2.',
        'La metodología principal, con su autor: Batlle (2020), Vergara (2021), Prieto-Andreu et al. (2022), Alonso '
        'et al. (2024) o Basilotta y García (2023).',
        'Dentro del aprendizaje cooperativo, las técnicas cooperativas (Alonso et al., 2024), cada una explicada: '
        '«…, en la que…».',
        'Se cierra con la orientación metodológica que el anexo II da a la competencia del área eje.',
    ],
    'cuerpo': [
        ('plantilla', 'Siempre · párrafo 1: principios pedagógicos (artículo 6)',
         'La propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023, en especial el '
         'Diseño Universal para el Aprendizaje ([1|ejemplo]), el conocimiento del patrimonio cultural y natural de '
         'Andalucía ([2|ejemplo]) y la integración de las tecnologías de la información y la comunicación '
         '([3|ejemplo]).'),
        ('hueco', 1, 'Ejemplo del Diseño Universal para el Aprendizaje: cómo se lleva a la propuesta'),
        ('bloques', [
            ('todos', [
                ('N', 'e) «Se potenciará el Diseño Universal para el Aprendizaje (DUA) con objeto de garantizar una '
                      'efectiva educación inclusiva, permitiendo el acceso al currículo a todo el alumnado. Para ello, '
                      'en la práctica docente se desarrollarán dinámicas de trabajo que ayuden a descubrir el talento y '
                      'el potencial del mismo, y se integrarán diferentes formas de presentación del currículo, '
                      'metodologías variadas y recursos que respondan a los distintos estilos y ritmos de aprendizaje '
                      'del alumnado». § Decreto 101/2023, artículo 6'),
                ('1', 'Los tres elementos fijos para todo el grupo, como en la programación: el KPSI o el Q-sort al '
                      'comenzar, la base de orientación del producto durante la situación (herramienta de evaluación y '
                      'de DUA, para saber desde el principio qué se espera y cómo regularse) y una minientrevista a '
                      'cada equipo antes del producto final.'),
                ('C', 'Compromiso:', [
                    'actividades multinivel: un mismo reto con tres niveles de dificultad que suman puntos, y cada '
                    'estudiante elige cómo llegar al mínimo',
                    'elegir entre retos, roles, compañero o formato del producto, con un menú de tareas',
                    'un problema real del pueblo y un destinatario real del producto § Consideración 7.2 del DUA 3.0',
                    'equipos heterogéneos con roles rotativos y tutoría entre iguales § Consideración 8.3',
                    'metas visibles en el tablón y misiones secundarias de ampliación',
                    'el medidor emocional y el metamomento antes de empezar a trabajar',
                    'fomentar la alegría y el juego § Consideración 7.3, nueva en el DUA 3.0']),
                ('C', 'Representación:', [
                    'la misma información en texto, imagen, audio y vídeo subtitulado',
                    'clarificar el vocabulario antes de leer, con un glosario visual o un mapa mental a cuatro bandas',
                    'consignas con pictogramas de ARASAAC y textos en lectura fácil § Consideración 2.2',
                    'activar los conocimientos previos con un objeto sorpresa o la tabla «¿Qué sé? ¿Qué quiero saber? '
                    '¿Qué he aprendido?» § Consideración 3.1',
                    'material manipulativo para apoyar la notación matemática, como regletas o bloques multibase',
                    'modelos del producto terminado a la vista y criterios de éxito visibles',
                    'el tamaño del texto, el contraste, la velocidad del audio y los subtítulos, ajustables']),
                ('C', 'Acción y expresión:', [
                    'elegir cómo presentar el producto: exposición, póster, vídeo, cómic, maqueta o pódcast '
                    '§ Consideración 5.1',
                    'respuestas orales, escritas o dibujadas en las tareas diarias',
                    'planificar y organizar el contenido con la agenda visual, listas de pasos y plantillas '
                    '§ Consideración 6.3',
                    'organizadores gráficos para planificar antes de escribir',
                    'dar más apoyo y más tiempo, y retirarlo poco a poco, sin una tarea aparte',
                    'plantillas para resolver problemas',
                    'herramientas de acceso, como el dictado por voz, el teclado adaptado o los pulsadores '
                    '§ Consideración 4.2']),
                ('D', 'Preguntar a tres antes que al docente, recogido en la base de orientación, para la '
                      'autorregulación. § Sanmartí, en el manual'),
                ('D', 'Estaciones de aprendizaje: varios rincones con tareas distintas sobre el mismo objetivo (de '
                      'lectura, manipulativa y digital), con la docente en la estación de quien más lo necesita.'),
                ('D', 'La Feria del Conocimiento: el alumnado elige puesto según su interés, visual, auditivo, '
                      'manipulativo, interactivo o artístico. § Manual'),
                ('D', 'Inteligencia artificial que usa la docente, sin datos del alumnado: Napkin convierte un texto en '
                      'un esquema y Video Highlight transcribe y resume los vídeos, útil para el alumnado con '
                      'discapacidad auditiva. § Manual'),
            ]),
        ]),
        ('hueco', 2, 'Ejemplo de Andalucía'),
        ('bloques', [
            ('todos', [
                ('N', 'g) «El patrimonio cultural y natural de nuestra comunidad, su historia, sus paisajes, su '
                      'folclore, las distintas variedades de la modalidad lingüística andaluza, la diversidad de sus '
                      'manifestaciones artísticas como el flamenco, la música, la literatura o la pintura, entre ellas, '
                      'tanto tradicionales como actuales, así como las contribuciones de su ciudadanía a la '
                      'construcción del acervo cultural andaluz, formarán parte del desarrollo del currículo». '
                      '§ Decreto 101/2023, artículo 6'),
                ('1', 'El patrimonio y las leyendas del pueblo, trabajados en el propio entorno, con una salida.'),
                ('C', 'Las efemérides andaluzas: Día de Andalucía, Día de la Bandera Andaluza, Día del Flamenco o Día '
                      'de la Lectura en Andalucía.'),
            ]),
            ('general', [
                ('C', 'Un ejemplo de cada parte de la letra g):', [
                    '**Folclore.** Refranes, coplas, romances de ciego y juegos populares de las personas mayores',
                    '**Contribuciones de su ciudadanía.** Los oficios tradicionales o las personas del pueblo que han '
                    'dejado huella']),
                ('D', 'Mujeres andaluzas referentes en la ciencia, en las matemáticas y en el arte, para supuestos de '
                      'igualdad.'),
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'el patrimonio cultural de Andalucía y su folclore (letra g), con los juegos populares § Tema 1',
                    'el patrimonio cultural y la historia de Andalucía (letra g), con las recoveras § Tema 6']),
            ]),
            ('lengua', [
                ('C', 'Un ejemplo de cada parte de la letra g):', [
                    '**Modalidad lingüística.** Un diccionario del habla del pueblo, con palabras y expresiones '
                    'recogidas en entrevistas',
                    '**Literatura.** Poemas de Machado y Lorca o leyendas de Sevilla contadas en audiocuentos']),
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'el patrimonio cultural de Andalucía y su literatura (letra g), con los cuentos populares '
                    'andaluces § Tema 16',
                    'las variedades de la modalidad lingüística andaluza como parte del patrimonio (letra g), con el '
                    'habla del entorno § Tema 17',
                    'el patrimonio cultural de Andalucía (letra g), con la obra del moguereño Juan Ramón Jiménez, '
                    'premio Nobel de Literatura § Tema 18']),
            ]),
            ('mates', [
                ('D', 'Andalucía en las matemáticas: escalas con mapas de Andalucía, simetrías y teselados de la '
                      'Alhambra o problemas con datos reales del pueblo.'),
            ]),
            ('como', [
                ('C', 'Un ejemplo de cada parte de la letra g):', [
                    '**Patrimonio cultural.** Una ruta guiada por los monumentos del pueblo, con un código QR en cada '
                    'parada',
                    '**Patrimonio natural y paisajes.** Un parque natural de la comarca o la vía verde, con una guía '
                    'ilustrada de su flora y su fauna',
                    '**Historia.** Lo que trajo al-Ándalus a la cocina o la vida de las mujeres del pueblo hace cien '
                    'años']),
            ]),
            ('artistica', [
                ('C', 'Un ejemplo de cada parte de la letra g):', [
                    '**Flamenco y música.** Un cancionero de cantes de trabajo y un recital el Día del Flamenco',
                    '**Pintura.** Los bodegones de Velázquez o el mural de una artista del pueblo']),
            ]),
        ]),
        ('hueco', 3, 'Ejemplo de lo digital'),
        ('bloques', [
            ('todos', [
                ('N', 'c) «Desde las distintas áreas se favorecerá la integración y la utilización de las tecnologías '
                      'de la información y la comunicación». § Decreto 101/2023, artículo 6'),
                ('1', 'Canva o Book Creator para elaborar el producto final.'),
                ('C', 'Según la fase de la secuencia:', [
                    '**Activación.** Kahoot!, Mentimeter, con una nube de palabras, o Plickers, sin dispositivos del '
                    'alumnado',
                    '**Exploración.** Búsqueda guiada en fuentes fiables, Google Earth o mapas por satélite y códigos '
                    'QR',
                    '**Estructuración.** Genially, Wordwall, Educaplay o Liveworksheets, con autocorrección',
                    '**Aplicación.** Canva, Book Creator, Scratch, micro:bit o Audacity para el pódcast',
                    '**Difusión.** El blog del centro, la radio escolar o el aula virtual',
                    '**Evaluación.** Formularios para el KPSI, Plickers o Kahoot!']),
                ('C', 'El uso seguro y responsable de la red, con un decálogo de uso de internet elaborado por el '
                      'grupo.'),
                ('D', 'Alfabetización mediática: detectar bulos e imágenes falsas creadas por la docente con '
                      'inteligencia artificial y comprobar su fiabilidad. § Manual; la docente crea y enseña las '
                      'imágenes'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la integración de las tecnologías de la información y la comunicación desde todas las áreas '
                    '(letra c), con la inteligencia artificial § Tema 6']),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la integración de las tecnologías de la información y la comunicación (letra c), con los libros '
                    'digitales § Tema 14']),
            ]),
            ('mates', [
                ('D', 'Pensamiento computacional: un simulador programado en Scratch, como el de incendios de la unidad '
                      'didáctica 4 de la programación, o robots educativos.'),
            ]),
        ]),
        ('tabla', ARTICULO_6),
        # ------------------------------------------------------------------ párrafo 2
        ('plantilla', 'Siempre · párrafo 2: artículo 7.2, metodología principal y técnicas cooperativas',
         'Conforme a su artículo 7.2, la metodología es activa, motivadora y participativa y parte de los intereses '
         'del alumnado. Se articula mediante [4|metodología principal], que según [autor (año)] [rasgo esencial] y que '
         'aquí se concreta en [despliegue]. Se combinan el trabajo individual ([5|ejemplo]), el cooperativo, en '
         'equipos heterogéneos con roles rotativos y técnicas cooperativas (Alonso et al., 2024) como [6|técnica 1], '
         'en la que [cómo funciona], y [técnica 2], en la que [cómo funciona], y el aprendizaje entre iguales '
         '([7|ejemplo]).'),
        ('hueco', 4, 'Metodología principal: qué es, su autor y cómo se concreta'),
        ('bloques', [
            ('todos', [
                ('1', '**Aprendizaje-servicio.** Integra en un mismo proyecto el aprendizaje curricular y un servicio a '
                      'la comunidad, de modo que el alumnado aprende actuando sobre necesidades reales de su entorno '
                      'para mejorarlo; Batlle (2020) lo resume como un «compromiso social en acción». Se concreta en el '
                      'servicio, que es el producto final, con cuatro fases: preparación, planificación, ejecución y '
                      'evaluación-reconocimiento (Santos-Pastor et al., 2021). § Ejemplos: una campaña de ahorro de '
                      'agua para las familias, una ruta guiada por el patrimonio o audiocuentos para el alumnado ciego'),
                ('D', 'Con las siete etapas de Batlle (2020): esbozo de la idea, alianzas con el entorno, '
                      'planificación, preparación con el grupo, ejecución, cierre y evaluación multifocal. § Tu '
                      'libreta definitiva'),
                ('C', '**Aprendizaje basado en retos.** Parte de una idea general, la concreta en una pregunta esencial '
                      'y en un reto que el alumnado asume como propio, y avanza en tres fases en las que el alumnado se '
                      'implica, investiga y actúa (Universidad Politécnica de Madrid, 2020). § Ejemplo: idea general, '
                      'el agua; pregunta esencial, ¿por qué no se bebe el agua del pueblo?; reto, pedir que se proteja'),
                ('C', '**Aprendizaje basado en proyectos.** El alumnado, como protagonista, aprende a través de un '
                      'proyecto que culmina en una acción final comprometida con la realidad (Vergara, 2021), en torno '
                      'a una pregunta guía desafiante, abierta y realista. § Ejemplo: «¿Cómo convertir el pueblo en un '
                      'centro de interés turístico?», con una guía como producto'),
                ('C', '**Aprendizaje cooperativo.** Equipos heterogéneos estables con interdependencia positiva, '
                      'responsabilidad individual, roles rotativos y técnicas sencillas (Alonso et al., 2024). § Sus '
                      'técnicas, en el hueco 6; la evaluación de cada criterio, siempre individual'),
                ('C', '**Gamificación.** No es un método en sí, sino el envoltorio narrativo y lúdico de la '
                      'metodología, que toma elementos del juego (narrativa, avatares, puntos, rangos e insignias) para '
                      'despertar la motivación y el compromiso, y mejora la motivación y el rendimiento (Prieto-Andreu '
                      'et al., 2022). Los puntos nunca cuentan en la nota. § Se distingue del aprendizaje basado en '
                      'juegos, que usa un juego concreto para aprender, como un Kahoot!'),
                ('C', '**Aula invertida.** El alumnado accede a los contenidos antes de la clase y el aula se dedica a '
                      'resolver problemas y colaborar, con efectos positivos en el rendimiento (Rodríguez-Jiménez et '
                      'al., 2021). § Solo en el tercer ciclo, con acceso garantizado, o si el enunciado la impone'),
                ('C', 'Como apoyo de cualquiera de ellas, las rutinas de pensamiento del Proyecto Cero, que Furman '
                      '(2021) recomienda como estructuras sencillas que, usadas una y otra vez, se convierten en '
                      'hábitos de pensamiento. § Como en la programación'),
                ('D', '**Pensamiento de diseño.** Cinco fases: empatizar con el problema, definirlo, idear soluciones, '
                      'prototipar y evaluar cómo funcionan. § Manual (Ana); sin autor de 2020 en adelante'),
                ('D', '**Escape room o breakout.** El alumnado resuelve retos encadenados, cada uno con una pista para '
                      '«escapar», siempre con una narrativa y una reflexión final. § Manual; como producto intermedio o '
                      'final'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    '«La metodología principal es el aprendizaje-servicio, que integra en un mismo proyecto el '
                    'aprendizaje curricular y un servicio a la comunidad (Batlle, 2020). Aquí, la necesidad es el '
                    'sedentarismo de los abuelos y del propio alumnado; el servicio, una mañana activa y una guía de '
                    'juegos; y la entidad aliada, el centro de salud». § Tema 1',
                    '«La metodología principal es el aprendizaje cooperativo. El alumnado trabaja en equipos de base '
                    'heterogéneos de cuatro, con roles rotativos de coordinación, secretaría, portavoz y material, de '
                    'modo que el éxito del equipo depende de la aportación de cada miembro». § Tema 2',
                    'El aprendizaje cooperativo, con roles rotativos de entrevista, verificación, guion y locución, y '
                    '«como explican Basilotta y García (2023), las metodologías activas se potencian con las '
                    'tecnologías digitales». § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    '«La metodología principal son los grupos interactivos, una de las actuaciones educativas de éxito '
                    'de las Comunidades de Aprendizaje: el aula se organiza en cuatro grupos heterogéneos de cinco que '
                    'rotan cada veinte minutos por cuatro actividades, dinamizadas por personas voluntarias de las '
                    'familias». § Tema 14',
                    '«La metodología principal es el aprendizaje basado en proyectos, que culmina en una acción final '
                    'comprometida con la realidad (Vergara, 2021), aquí el mercadillo». § Tema 15',
                    'El aprendizaje-servicio (Batlle, 2020): «el servicio es patrocinar la lectura en el tiempo libre '
                    'de las familias, y la entidad aliada, la biblioteca municipal». § Tema 16',
                    '«El eje es el juego de rol del juicio simulado, envuelto en una gamificación con citación, '
                    'expediente, pruebas y veredicto que, según Prieto-Andreu et al. (2022), mejora la motivación y el '
                    'rendimiento». § Tema 17',
                    'La tertulia literaria dialógica («cada estudiante lee en casa el capítulo acordado, subraya el '
                    'párrafo que más le ha llamado la atención y lo comparte en el aula en un diálogo igualitario») y '
                    'los grupos interactivos. § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 5, 'Ejemplo de trabajo individual'),
        ('bloques', [
            ('todos', [
                ('1', 'el ticket de salida, con un par de preguntas sobre lo aprendido que el alumnado entrega antes de '
                      'salir, para decidir si hay que reformular la explicación. § Disparadores: «hoy aprendí…», «me '
                      'sorprendió que…», «una cosa que no tengo claro es…»; o resumir la clase en 140 caracteres o '
                      'rodear tres emojis'),
                ('C', 'Más técnicas individuales del manual:', [
                    'el KPSI o el Q-sort al comenzar, que se vuelve a analizar al final',
                    'la escalera de la metacognición: ¿qué he aprendido?, ¿cómo lo he aprendido?, ¿qué problemas he '
                    'encontrado?, ¿para qué me ha servido? y ¿en qué otra situación puedo aplicarlo?',
                    'el diario de aprendizaje o el grimorio, en el que cada estudiante anota lo aprendido y cómo se ha '
                    'sentido',
                    'la escala de autovaloración, al cerrar cada tarea',
                    'la base de orientación, para autorregularse con los pasos y los criterios del producto',
                    'el CLC (cerebro, libro, compañero), que empieza con lo que cada uno recuerda',
                    'el semáforo: verde, lo que entiende; amarillo, lo que le genera dudas; rojo, lo que no sabe',
                    'la rutina 3, 2, 1: tres preguntas, dos ideas y una imagen',
                    'el titular, que sintetiza lo aprendido como en un periódico',
                    'la lectura de libre elección, con una reseña de cada libro',
                    'un reto de escritura al llegar, con tres líneas sobre el tema',
                    'la hoja de saberlo todo, antes de una prueba']),
                ('D', 'Estrella, martillo, bombilla y tijera: reconocer una acción buena de un compañero, lo que ha '
                      'gustado, algo aprendido y lo que no ha gustado. § Manual'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['cada estudiante entrevista a un abuelo o una abuela § Tema 1',
                                            'cada estudiante redacta una parte del reglamento § Tema 2',
                                            'cada estudiante redacta sus preguntas § Tema 6']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['cada estudiante redacta una parte de la adaptación § Tema 14',
                                            'cada estudiante escribe el anuncio de su objeto § Tema 15',
                                            'cada estudiante escribe su receta lectora § Tema 16',
                                            'cada estudiante prepara su intervención § Tema 17',
                                            'la lectura previa en casa § Tema 18']),
            ]),
        ]),
        ('hueco', 6, 'Aprendizaje cooperativo y sus técnicas cooperativas (Alonso et al., 2024): dos, cada una '
                     'explicada'),
        ('bloques', [
            ('todos', [
                ('p', 'Qué es: equipos heterogéneos estables con interdependencia positiva, responsabilidad '
                      'individual, roles rotativos y técnicas sencillas, como el 1-2-4, el folio giratorio o los '
                      'lápices al centro (Alonso et al., 2024). § Como en la programación'),
                ('1', 'El 1-2-4, individual, en parejas y en el equipo de cuatro hasta una respuesta común, y el folio '
                      'giratorio, en el que el folio pasa por el equipo y cada uno añade su aportación con su color, lo '
                      'que muestra quién ha participado.'),
                ('C', 'Más técnicas y en qué consisten:', [
                    '**Lápices al centro.** Se debate con los lápices en el centro y, después, cada uno escribe la '
                    'respuesta acordada',
                    '**Cabezas numeradas juntas.** El equipo se asegura de que todos saben responder y el azar decide '
                    'quién responde',
                    '**Rompecabezas o grupo de expertos.** Cada miembro prepara una parte con los expertos de otros '
                    'equipos y la explica al suyo',
                    '**Rally Robin.** Las parejas comparten por turnos, como el 1-2-4 sin la última fase',
                    '**Mapa mental a cuatro bandas.** Cada miembro desarrolla una rama y la explica a los demás',
                    '**Gemelos pensantes.** La pareja comparte tarea, información y objetivo y trabaja hombro con '
                    'hombro',
                    '**Abanica y escoge.** Cuatro papeles rotatorios: quien muestra las tarjetas, quien escoge y lee, '
                    'quien responde y quien comprueba',
                    '**El saco de dudas.** Cada uno escribe sus dudas en un pósit y otro equipo las resuelve',
                    '**Equipos de oyentes.** Un equipo expone y los demás preguntan, sacan ideas útiles, '
                    'retroalimentan o ponen ejemplos',
                    '**Sombrero de cuatro picos.** Ante un tema polémico, cada uno defiende un papel: a favor, en '
                    'contra, escéptico o neutro']),
                ('D', 'Con autor de tu libreta: «el alumnado trabaja en equipos basados en la interdependencia '
                      'positiva, la responsabilidad individual y la interacción promotora, lo que lo convierte en una '
                      'estrategia de inclusión (Torrego y Monge, 2018)». § Tu libreta definitiva'),
                ('D', 'Para cohesionar al grupo al inicio o al cierre: la red de lana, en la que el ovillo pasa mientras '
                      'se dice algo positivo de quien lo recibe. § Rafa'),
                ('D', 'Para evaluar el trabajo cooperativo: el GIG (grupo, individual, grupo) o un torneo de preguntas '
                      'creado por los equipos. § Manual; la calificación, siempre por criterios'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos, con «en la que…»:', [
                    'el 1-2-4, en el que cada estudiante piensa su respuesta, la contrasta en pareja y el equipo '
                    'acuerda la mejor § Tema 1',
                    'el folio giratorio, en el que cada miembro redacta una parte de la ficha y pasa el folio al '
                    'siguiente § Tema 1',
                    'el folio giratorio, en el que cada miembro redacta una parte del reglamento y pasa el folio al '
                    'siguiente § Tema 2',
                    'los lápices al centro, en el que el equipo dialoga con los lápices en el centro de la mesa y solo '
                    'escribe tras llegar a un acuerdo § Tema 2',
                    'el folio giratorio, en el que cada miembro escribe una pregunta y pasa el folio al siguiente '
                    '§ Tema 6',
                    'el grupo de expertos, en el que quienes verifican en cada equipo se reúnen para contrastar los '
                    'datos y después lo enseñan al suyo § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('C', 'Técnicas para Lengua:', [
                    '**Lectura compartida.** Uno lee un párrafo y el de su derecha, con ayuda del resto, lo resume',
                    '**Escritura cooperativa.** Redacción en equipo con lista de requisitos y revisión cruzada por '
                    'parejas',
                    '**Dictado a la carrera.** Por parejas, uno corre a leer el texto colocado lejos, en el patio, y '
                    'lo dicta al otro',
                    '**Boli giratorio.** Cada uno, con un color, continúa la descripción del anterior, y al final '
                    'revisan la ortografía',
                    '**Grammar casino.** Los equipos apuestan puntos sobre frases verdaderas o falsas']),
                ('p', 'Así lo escribiste en tus supuestos, con «en la que…»:', [
                    'el folio giratorio, en el que cada miembro revisa una parte del texto y pasa el folio al '
                    'siguiente § Tema 14',
                    'el folio giratorio, en el que cada borrador pasa por los demás miembros y cada uno aporta una '
                    'mejora § Tema 15',
                    'el folio giratorio, en el que cada miembro añade algo a la mochila viajera y pasa la lista al '
                    'siguiente § Tema 16',
                    'la lectura compartida, en la que la pareja lee en voz alta por turnos y se ayuda a mejorar la '
                    'entonación § Temas 16 y 18',
                    'el folio giratorio, en el que cada miembro añade palabras al glosario y pasa el folio al '
                    'siguiente § Tema 17',
                ]),
            ]),
            ('mates', [
                ('C', 'Técnicas para Matemáticas:', [
                    '**Rally coach.** Por parejas, uno resuelve y el otro entrena, y se alternan',
                    '**Parafraseo por parejas.** Uno explica el problema con sus palabras y el otro comprueba y '
                    'completa',
                    '**Construir un problema.** Cada miembro redacta un enunciado y el equipo elige y mejora el '
                    'mejor']),
            ]),
        ]),
        ('hueco', 7, 'Ejemplo de aprendizaje entre iguales'),
        ('bloques', [
            ('todos', [
                ('1', 'la tutoría entre iguales, en la que un alumno o una alumna ayuda a otro con un rol definido.'),
                ('C', 'Más ejemplos:', [
                    'la lectura entre iguales, con los gemelos lectores, en pareja y con papeles de tutor y tutorado',
                    'padrinos lectores: el alumnado de quinto lee cuentos al del primer ciclo',
                    '«dos aciertos y una mejora», para revisar el trabajo del compañero',
                    '«te regalo, te pido prestado», con la rúbrica de un solo punto: regalo una mejora y tomo prestado '
                    'algo bueno del compañero',
                    'la escalera de la retroalimentación: aclarar, valorar, expresar inquietudes y hacer sugerencias',
                    'preguntar a tres antes que al docente',
                    '«me examino y examino»: cada estudiante corrige la prueba de un compañero con propuestas de '
                    'mejora, no con nota',
                    'la alumna con altas capacidades como tutora de un compañero',
                    '«dilo tú»: repetir con sus palabras lo que acaba de leer o escuchar el compañero']),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['los ensayos en pareja como monitores § Tema 1',
                                            'la revisión en pareja de las reglas § Tema 2',
                                            'quien verifica enseña a su equipo lo aprendido § Tema 6']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['la tutoría con el alumnado de segundo § Tema 14',
                                            'la revisión en pareja de los borradores § Tema 15',
                                            'las lecturas en pareja § Tema 16',
                                            'los ensayos en pareja con retroalimentación § Tema 17',
                                            'quien termina antes ayuda a quien lo necesita § Tema 18']),
            ]),
        ]),
        # ------------------------------------------------------------------ párrafo 3
        ('plantilla', 'Siempre · párrafo 3: la orientación metodológica del anexo II',
         'Por último, conforme a la orientación metodológica que el anexo II de la Orden de 30 de mayo de 2023 da a '
         'la competencia específica [n.º] de [área], [8|idea clave de la orientación], como [ejemplo en la '
         'propuesta].'),
        ('hueco', 8, 'Idea clave de la orientación (anexo II de la Orden de 30 de mayo de 2023)'),
        ('bloques', [
            ('todos', [
                ('1', 'Una idea ★ del área eje en la tabla de orientaciones de abajo.'),
                ('C', 'Otra idea de la misma área, en la misma tabla.'),
                ('C', 'Con el ejemplo de la programación (figura 14):', [
                    '**Conocimiento del Medio.** Indagando problemas reales del entorno, como por qué no se bebe el '
                    'agua del pueblo',
                    '**Lengua.** Produciendo textos orales y multimodales para destinatarios reales, como un reportaje '
                    'sobre los oficios del pueblo',
                    '**Matemáticas.** Manipulando y jugando, como en un mercado con dinero de mentira',
                    '**Educación Artística.** Creando obras de land art en una ruta por el entorno']),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos (Educación Física 1):', [
                    'se ofrece «una variada gama de propuestas físico-deportivas», desde prácticas aeróbicas como las '
                    'combas hasta «dinámicas grupales reflexivas» y «la realización de proyectos» § Tema 1']),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos, por competencias:', [
                    '**Lengua 3.** «contextos diversificados y significativos donde el alumnado pueda tomar la '
                    'palabra», y modelos con «pautas para ordenar el texto oral y adecuar el registro y el '
                    'comportamiento no verbal», como la plantilla de alegato y la pauta de observación § Tema 17',
                    '**Lengua 4.** Su objetivo es «sentar las bases para formar lectores competentes, autónomos y '
                    'críticos»; hacia el final de la etapa el alumnado lee «con distintos propósitos de lectura, '
                    'trascendiendo algunos significados superficiales» § Temas 14 y 18',
                    '**Lengua 5.** Los textos se elaboran «en el contexto de las relaciones interpersonales en el aula, '
                    'o con la intención de organizar o compartir información», y escribir implica «planificar a partir '
                    'de modelos o pautas, revisar de manera individual o compartida y editar» § Temas 2 y 15',
                    '**Lengua 6.** Como «tener acceso a la información no garantiza por sí mismo el conocimiento», la '
                    'búsqueda se acompaña de «la reflexión guiada que permita evaluar su fiabilidad, seguridad y '
                    'pertinencia, distinguiendo entre hechos y opiniones» § Tema 6',
                    '**Lengua 7.** Se dedica «un tiempo periódico y constante a la lectura individual» y se configuran '
                    '«comunidades lectoras con referentes compartidos», con la biblioteca escolar como «punto de '
                    'encuentro fundamental» § Tema 16',
                ]),
            ]),
            ('mates', [
                ('p', 'Así lo escribiste en tus supuestos (segunda área):', [
                    '**Matemáticas 8.** Propone la participación «en equipos heterogéneos, con roles asignados» '
                    '§ Tema 2']),
            ]),
            ('como', [
                ('p', 'Así lo escribiste en tus supuestos (segunda área):', [
                    '**Conocimiento del Medio 8.** Busca «prevenir prejuicios y actitudes discriminatorias» § Tema 6']),
            ]),
        ]),
        ('tabla', ORIENTACIONES),
    ],
}

APARTADOS = [CONCRECION, METODOLOGIA]
