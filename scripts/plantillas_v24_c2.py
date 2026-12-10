"""Plantillas por importancia, versión 24: 4.1. Centro y 4.2. Aula (y reúne 4.2.1 a 4.2.4 de c3 y c4).

4.1 recupera entera la plantilla de la versión 22.5, con la frase de los criterios pedagógicos (artículo 21.3.c) tal
cual, y añade los ejemplos de tus supuestos (temas 1, 2, 6 y 14 a 18) y de tu libreta definitiva, por bloques.
4.2 vuelve a la plantilla de la versión 22.5.
Marcas: [n|hueco] con opciones; [hueco] libre; **negrita**; « § » abre la nota gris (tema o fuente).
"""
import plantillas_v24_c3 as C3
import plantillas_v24_c4 as C4

D328 = ('Decreto 328/2010, de 13 de julio, por el que se aprueba el Reglamento Orgánico de las escuelas infantiles de '
        'segundo ciclo, de los colegios de educación primaria, de los colegios de educación infantil y primaria, y de '
        'los centros públicos específicos de educación especial, modificado por el Decreto 483/2026, de 31 de agosto, '
        'por el que se adoptan medidas para la mejora del funcionamiento del sistema educativo y de la gestión de la '
        'actividad docente en la enseñanza no universitaria en Andalucía')

ART_21_3 = ('Artículo 21.3 del Decreto 328/2010, con la redacción del Decreto 483/2026: «3. El proyecto educativo '
            'abordará, al menos, los siguientes aspectos: a) Los objetivos generales destinados a la mejora del '
            'rendimiento escolar y de la calidad educativa del centro. b) Las líneas generales de actuación pedagógica '
            'y la concreción curricular, con el tratamiento transversal de áreas como la educación en valores e '
            'integración de la igualdad de género. c) Los criterios pedagógicos del centro que servirán de base para '
            'determinar: 1.º Los procedimientos y criterios de evaluación y promoción del alumnado. 2.º La '
            'planificación del tiempo escolar y extraescolar. 3.º La asignación de agrupamientos y tutorías. 4.º La '
            'determinación de la oferta de áreas. 5.º La determinación de medidas organizativas de atención a la '
            'diversidad y a las diferencias individuales y los mecanismos de coordinación del tránsito entre etapas '
            'educativas. 6.º La organización de los órganos de coordinación docente y la determinación del horario de '
            'dedicación de sus responsables.»')

# ================================================================================================= 4.1. CENTRO
CENTRO = {
    'titulo': '4.1. Intervención a nivel de centro: coordinación docente',
    'epigrafe': '4. PROPUESTA DE INTERVENCIÓN y 4.1. A NIVEL DE CENTRO: COORDINACIÓN DOCENTE',
    'reglas': [
        'Se abre con los dos niveles («La intervención se articula en dos niveles…») y la necesidad detectada, con '
        'un dato del centro.',
        'El Decreto 328/2010, con su título entero («escuelas infantiles de segundo ciclo», no «segundo grado») y su '
        'modificación por el Decreto 483/2026. Del artículo 21.3, los nombres oficiales de las letras a, b y c.',
        '«Antes del inicio», no «Antes». Equipo de orientación, Pedagogía Terapéutica y Audición y Lenguaje, sin '
        'siglas.',
        'La frase de los criterios pedagógicos (artículo 21.3.c) va siempre entera: espacios, actividad '
        'complementaria, recurso digital y cultura andaluza.',
        'Familias: solo la frase de la plantilla. Se dice «el alumnado», no «sus hijos e hijas».',
        'Los bloques «Según el supuesto», solo si el enunciado los pide, en su orden de frecuencia.',
        'Se cierra siempre con la memoria de autoevaluación.',
    ],
    'cuerpo': [
        # ------------------------------------------------------------------ párrafo 1
        ('plantilla', 'Siempre · los dos niveles y la necesidad',
         'La intervención se articula en dos niveles: el de centro, de carácter organizativo, y el de aula. A nivel de '
         'centro, la propuesta parte de [la línea general de actuación pedagógica y la concreción curricular o el '
         'objetivo general destinado a la mejora del rendimiento escolar y de la calidad educativa del centro, ya '
         'citado en el contexto], tras detectarse en [memoria de autoevaluación o evaluación inicial] [1|necesidad].'),
        ('hueco', 1, 'Necesidad detectada (con un dato del centro)'),
        ('bloques', [
            ('todos', [('1', 'La que justifica la línea o el objetivo del contexto.')]),
            ('general', [('l', ['el aumento de los conflictos en el recreo',
                                'el uso poco crítico de las pantallas y de las redes',
                                'los desayunos poco saludables', 'la escasa participación de las familias'], True)]),
            ('lengua', [('l', ['el escaso hábito lector fuera del aula',
                               'la pobreza de la expresión escrita y las faltas de ortografía'], True)]),
            ('mates', [('l', ['las dificultades del alumnado para comprender los enunciados de los problemas'])]),
            ('como', [('l', ['el excesivo gasto de agua y de papel en el centro', 'los residuos que genera el recreo',
                             'el desconocimiento del patrimonio y de la historia del pueblo'], True)]),
        ]),
        # ------------------------------------------------------------------ párrafo 2
        ('plantilla', 'Siempre · el decreto y el proyecto educativo',
         'De acuerdo con el ' + D328 + ' (en adelante, Decreto 328/2010), el proyecto educativo recoge los objetivos '
         'generales destinados a la mejora del rendimiento escolar y de la calidad educativa del centro, las líneas '
         'generales de actuación pedagógica y la concreción curricular, y los criterios pedagógicos del centro '
         '(artículo 21.3, letras a, b y c). Conforme a ellos, el equipo técnico de coordinación pedagógica '
         '[2|acuerdo de centro] y el equipo de [ciclo] lo concreta en [3|producto final, calendario, instrumento '
         'común], que se incorpora a la programación didáctica.'),
        ('bloques', [('todos', [('N', ART_21_3)])]),
        ('hueco', 2, 'Acuerdo del equipo técnico de coordinación pedagógica'),
        ('bloques', [
            ('todos', [
                ('1', 'acordó trabajar en todo el centro [centro de interés] en torno a [efeméride], y cada ciclo lo '
                      'adapta a su alumnado. § Tu libreta: el ahorro de agua, en torno al Día del Medio Ambiente'),
                ('C', 'acordó organizar una semana temática del centro (de la ciencia, del libro o de Andalucía), con '
                      'talleres rotatorios por ciclos.'),
                ('C', 'acordó celebrar la efeméride con todo el centro, con una aportación de cada ciclo a un producto '
                      'común, como un mural, una exposición o un programa de radio.'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'acordó celebrar el Día Mundial de la Salud con «Muévete en familia» § Tema 1',
                    'acordó celebrar el Día Escolar de la No-violencia y la Paz con «Jugamos en paz» § Tema 2',
                    'acordó trabajar «Mujeres que hicieron historia» en torno al 8 de marzo § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('C', 'acordó incorporar un itinerario común de lectura.'),
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'acordó celebrar el Día Mundial de la Infancia con «Derecho a entender» § Tema 14',
                    'acordó celebrar el Día del Medio Ambiente con «Dale una segunda vida» § Tema 15',
                    'acordó celebrar el Día Internacional de las Familias con «El Viso lee en familia» § Tema 16',
                    'acordó celebrar el Día de Andalucía con «Así hablamos, así somos» § Tema 17',
                    'acordó una tertulia literaria dialógica semanal en todos los cursos § Tema 18',
                ]),
            ]),
            ('mates', [
                ('C', 'acordó incorporar un itinerario común de resolución de problemas, con un modelo común de '
                      'pasos.'),
                ('D', 'El equipo de ciclo acuerda el itinerario y los tipos de problema; en la situación de '
                      'aprendizaje, los retos avanzan de lo simple a lo complejo: un dato y una operación, varios '
                      'pasos y, al final, un problema inventado por el alumnado. § Tu libreta: Instrucciones de 18 de '
                      'junio de 2024, letra d'),
            ]),
            ('como', [
                ('D', 'En sentido descendente, ciclo a ciclo: en educación infantil aprenden a cerrar el grifo con un '
                      'cuento y una canción; en el primer ciclo forman la patrulla del agua que revisa los grifos del '
                      'patio; en el segundo registran el agua que se gasta en los aseos; y en el tercero, el nuestro, '
                      'diseñamos una campaña de ahorro para las familias. § Tu libreta definitiva'),
            ]),
        ]),
        ('hueco', 3, 'Lo que concreta el equipo de ciclo'),
        ('bloques', [
            ('todos', [
                ('1', 'el producto final común, el reparto de sesiones entre áreas y una rúbrica compartida.'),
                ('C', 'la misma situación en las dos líneas del curso, de modo que ambos grupos presentan juntos el '
                      'producto en la sala de usos múltiples.'),
                ('C', 'un calendario común de sesiones y una lista de cotejo compartida para el producto.'),
                ('D', 'una coordinación horizontal, con el equipo docente del nivel, y vertical, con el equipo técnico '
                      'y el tránsito entre ciclos. § Rafa'),
                ('D', 'Si el enunciado pide los niveles de decisión, un párrafo más: «La propuesta recorre, por tanto, '
                      'los cuatro niveles de concreción curricular: el currículo prescriptivo, estatal y autonómico; '
                      'el proyecto educativo, cuya concreción curricular aprueba el Claustro; la programación '
                      'didáctica del tercer ciclo (artículo 27), en la que el equipo de ciclo integra esta situación '
                      'de aprendizaje con el reparto de sesiones, los roles cooperativos y una rúbrica común; y la '
                      'programación de aula, que la adapta al grupo. La atención a la diversidad no constituye un '
                      'nivel más, sino un principio inclusivo que impregna los cuatro». § Tema 2'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la mañana activa, el reparto de las sesiones, los roles cooperativos y una rúbrica común § Tema 1',
                    'el producto final, el reparto de las sesiones, los roles cooperativos y una rúbrica de un solo '
                    'punto § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos (detrás, siempre «el reparto de las sesiones, los roles '
                      'cooperativos y…»):', [
                    'la biblioteca digital… y una rúbrica común de escritura § Tema 14',
                    'el mercadillo… y una rúbrica común de escritura § Tema 15',
                    'la feria lectora… y una rúbrica común de lectura expresiva § Tema 16',
                    'el juicio simulado… y una rúbrica común de expresión oral § Tema 17',
                    'el audiolibro de Platero y yo, el reparto de las sesiones, el voluntariado de los grupos '
                    'interactivos y una rúbrica común de lectura en voz alta § Tema 18',
                ]),
            ]),
        ]),
        # ------------------------------------------------------------------ párrafo 3
        ('plantilla', 'Siempre · orientación y especialistas',
         'Antes del inicio, la tutoría se reúne con el equipo de orientación para [4|ajustar las medidas de …]; el '
         'profesorado de [Pedagogía Terapéutica o Audición y Lenguaje] interviene dentro del aula en [sesiones], y el '
         'seguimiento se realiza [periodicidad].'),
        ('hueco', 4, 'Reunión con el equipo de orientación: medidas, especialistas y seguimiento'),
        ('bloques', [
            ('todos', [
                ('1', 'revisar si las medidas del Diseño Universal para el Aprendizaje de la situación anterior '
                      'funcionaron con [perfil] y ajustar las de esta, como la agenda visual de cada sesión y los '
                      'roles cooperativos. § Tu libreta definitiva'),
                ('C', 'Las medidas, según el perfil del contexto:', [
                    '**Trastorno por déficit de atención e hiperactividad.** Ubicación cerca de la docente, agenda '
                    'visual, tiempos explícitos con el rol de cronometrador, pausas activas y medidor emocional. '
                    '§ Programación',
                    '**Hipoacusia.** Primera fila y de frente, consignas escritas, subtítulos y apoyos visuales, con '
                    'el sistema de frecuencia modulada en sus audífonos. § Programación',
                    '**Capacidad intelectual límite.** Pictogramas, pasos secuenciados, tutoría entre iguales y más '
                    'tiempo. § Programación',
                    '**Dislexia.** Textos breves o adaptados, tipografía clara, lectura previa y evaluación oral.',
                    '**Discalculia.** Material manipulativo, plantilla de resolución, colores por órdenes de unidades '
                    'y calculadora en las tareas de razonamiento.',
                    '**Trastorno del espectro autista.** Agenda visual, espacio de calma, compañero de referencia y '
                    'anticipación de los cambios.',
                    '**Altas capacidades.** Tareas de investigación de mayor complejidad, elección de retos y papel de '
                    'alumna ayudante.',
                    '**Incorporación tardía.** Apoyo visual, alumno tutor y diccionario multilingüe.',
                ]),
                ('C', 'Cuándo entran los especialistas:', [
                    'Pedagogía Terapéutica, en las sesiones de cálculo o de resolución de problemas',
                    'Audición y Lenguaje, en el ensayo de la exposición oral o en la grabación',
                    'los dos, en las sesiones de mayor carga lectora',
                ]),
                ('C', 'El seguimiento, con indicadores observables:', [
                    'quincenal, en la reunión del equipo docente', 'termina la tarea en el tiempo previsto',
                    'participa con el rol asignado', 'pide ayuda cuando la necesita'], True),
                ('D', 'El alumno con programa de refuerzo del aprendizaje lo trabaja dentro de la propia situación, y '
                      'su familia recibe información de su evolución al menos tres veces a lo largo del curso. § Tu '
                      'libreta definitiva'),
                ('D', 'Los equipos se forman de manera heterogénea a partir del sociograma. § Todos tus supuestos'),
            ]),
            ('general', [
                ('p', 'En tus supuestos, la Pedagogía Terapéutica entra en:', [
                    'la elaboración de la guía § Tema 1', 'el diseño de los juegos § Tema 2',
                    'las sesiones de escritura § Tema 6'], True),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos, la Pedagogía Terapéutica entra en:', [
                    'los grupos interactivos § Temas 14 y 18', 'los talleres de textos § Tema 15',
                    'las sesiones de lectura expresiva § Tema 16', 'los ensayos § Tema 17'], True),
            ]),
            ('mates', [
                ('D', 'la Pedagogía Terapéutica, en las sesiones en que se calcula el gasto de agua, y Audición y '
                      'Lenguaje, en el ensayo de la exposición oral. § Tu libreta definitiva'),
            ]),
        ]),
        # ------------------------------------------------------------------ párrafo 4: la frase que no se toca
        ('plantilla', 'Siempre · los criterios pedagógicos (artículo 21.3.c): la frase entera',
         'Para su desarrollo, se reservan [5|espacios del centro y del entorno] conforme al reglamento de organización '
         'y funcionamiento. Además, los criterios pedagógicos del proyecto educativo, que el artículo 21.3.c) del '
         'Decreto 328/2010 establece como base para planificar, entre otros aspectos, el tiempo escolar y '
         'extraescolar, orientan la actividad complementaria [6|salida o visita], que el equipo de ciclo incluye en '
         'la programación didáctica; el uso de [7|recurso digital] como herramienta común, y la integración de la '
         'cultura andaluza mediante [8|elemento andaluz].'),
        ('hueco', 5, 'Espacios del centro y del entorno (según el cuadrante del reglamento de organización y '
                     'funcionamiento)'),
        ('bloques', [
            ('todos', [
                ('1', 'La biblioteca escolar, con un lote de libros del tema que prepara su responsable, los viernes, '
                      'como en la programación.'),
                ('C', 'Del centro:', [
                    'sala de usos múltiples o salón de actos, para presentar el producto',
                    'huerto escolar, para medir, plantar y registrar',
                    'patio, para la orientación, la yincana o el dictado a la carrera',
                    'radio escolar, para difundir el producto',
                    'carro de portátiles, que reserva la coordinación del Plan de Actuación Digital',
                    'gimnasio o pista, para dramatizaciones y bailes',
                    'pasillos y vestíbulo, para exposiciones y murales',
                    'comedor, para retos de consumo y alimentación',
                    'estación meteorológica escolar, si la hay']),
                ('C', 'Del entorno, los citados en el contexto:', [
                    'biblioteca municipal', 'plaza de abastos', 'parque, sendero o vía verde', 'residencia de mayores',
                    'casa de la cultura o museo local', 'ayuntamiento'], True),
                ('D', 'Espacios virtuales: el aula virtual autorizada por la Consejería y el blog del centro.'),
                ('D', 'la persona coordinadora del Plan de Actuación Digital reserva el carro de 25 portátiles del '
                      'tercer ciclo los martes y jueves de 10:00 a 11:00, y los trabajos se guardan en Moodle Centros, '
                      'plataforma autorizada por la Consejería. § Tu libreta definitiva'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['la biblioteca escolar, que cede el espacio para la ludoteca y guardará '
                                            'los juegos § Tema 2']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['la biblioteca escolar, que cede el espacio para la feria § Tema 16',
                                            'el salón de plenos, que cede el Ayuntamiento para la vista oral '
                                            '§ Tema 17']),
            ]),
            ('como', [('D', 'el huerto, para medir el agua de riego. § Tu libreta definitiva')]),
        ]),
        ('hueco', 6, 'Uso 1 de los criterios pedagógicos: la actividad complementaria (la planificación del tiempo '
                     'escolar y extraescolar)'),
        ('bloques', [
            ('todos', [
                ('1', 'Visita a la biblioteca municipal, con autorización de las familias por iPasen, que el equipo de '
                      'ciclo incluye en la programación didáctica.'),
                ('C', 'La visita al aula de personas expertas del entorno, como una abuela, una madre bombera, un '
                      'agricultor, Protección Civil o Cruz Roja.'),
                ('D', 'Organizada según el reglamento de organización y funcionamiento: autorización de las familias '
                      'por iPasen, una persona acompañante por cada [n.º] estudiantes y transporte adaptado con el '
                      'apoyo del profesional técnico de integración social si hay alumnado con discapacidad motora. '
                      '§ Tu libreta definitiva'),
                ('D', 'En el propio centro: la celebración de la efeméride con todo el centro, una semana cultural o un '
                      'recreo inclusivo y activo en el que el grupo atiende un punto informativo.'),
            ]),
            ('general', [
                ('C', 'Salidas según el tema:', [
                    '**Salud.** Centro de salud, mercado para comprar los ingredientes de un menú saludable o ruta a '
                    'pie',
                    '**Convivencia y servicio.** Residencia de mayores, entidad que lanza el reto o ayuntamiento, para '
                    'entregar una propuesta']),
            ]),
            ('lengua', [
                ('C', '**Lectura.** Biblioteca municipal, con un encuentro con un autor o una autora, librería del '
                      'pueblo o radio local, para grabar un programa.'),
            ]),
            ('mates', [
                ('C', '**Matemáticas y consumo.** Plaza de abastos o supermercado con un presupuesto cerrado, o una '
                      'empresa local.'),
            ]),
            ('como', [
                ('C', 'Salidas según el tema:', [
                    '**Ciencias y medio ambiente.** Depuradora de la comarca, punto limpio, espacio natural o vía verde '
                    'con un guía, granja escuela u observatorio astronómico',
                    '**Patrimonio e historia.** Ruta guiada por el patrimonio del pueblo, museo arqueológico o centro '
                    'de interpretación, archivo municipal o castillo de la comarca']),
            ]),
            ('artistica', [
                ('C', 'Teatro o auditorio municipal, exposición en la casa de la cultura o peña flamenca.'),
            ]),
        ]),
        ('hueco', 7, 'Uso 2 de los criterios pedagógicos: el recurso digital común'),
        ('bloques', [
            ('todos', [
                ('1', 'Google Classroom y Drive, con licencia de la Consejería, para alojar y compartir los trabajos, '
                      'como en la programación.'),
                ('C', 'Moodle Centros, el aula virtual autorizada por la Consejería.'),
                ('C', 'iPasen, para la comunicación con las familias y las autorizaciones.'),
                ('C', 'Una herramienta común de creación, según el producto:', [
                    'Canva, para carteles e infografías', 'Book Creator, para un libro digital',
                    'Genially, para presentaciones interactivas o un breakout', 'Padlet, como muro colaborativo',
                    'Scratch o micro:bit, para programar', 'Audacity, para el pódcast'], True),
                ('D', 'MyClassGame, que no exige registrar al alumnado, como plataforma común de la gamificación, con '
                      'avatares y puntos que no cuentan en la nota. § Programación'),
                ('D', 'La radio escolar o el blog del centro, como canal común para difundir los productos.'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['las herramientas de inteligencia artificial, configuradas en la cuenta '
                                            'docente, sin datos del alumnado § Tema 6']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['Book Creator y el blog del centro § Tema 14',
                                            'la radio escolar, abierta a las cuñas del curso § Temas 15 y 16'], True),
            ]),
        ]),
        ('hueco', 8, 'Uso 3 de los criterios pedagógicos: la cultura andaluza'),
        ('bloques', [
            ('todos', [
                ('1', 'El Día de Andalucía (28 de febrero), con una aportación de cada ciclo.'),
                ('C', 'Efemérides andaluzas:', [
                    'Día del Flamenco (16 de noviembre)', 'Día de la Bandera Andaluza (4 de diciembre)',
                    'Día de la Lectura en Andalucía (16 de diciembre)', 'Día de la Empresa Andaluza (28 de octubre)'],
                 True),
            ]),
            ('general', [
                ('C', 'mujeres andaluzas referentes en la ciencia y en el arte.'),
                ('p', 'En tus supuestos:', ['el banco de mujeres andaluzas de la coordinación de coeducación § Tema 6']),
            ]),
            ('lengua', [
                ('C', 'Lengua y literatura:', [
                    'la modalidad lingüística andaluza, con palabras y expresiones del pueblo',
                    'poetas andaluces, como Machado, Lorca o Juan Ramón Jiménez',
                    'leyendas de Sevilla, de Al-Mutamid a Bécquer']),
            ]),
            ('mates', [
                ('C', 'las simetrías y los teselados de la Alhambra.'),
                ('D', 'trabajar escalas con mapas de Andalucía o buscar simetrías y teselados en los alicatados de la '
                      'Alhambra. § Tu libreta: Instrucciones de 18 de junio de 2024, letra a'),
            ]),
            ('como', [
                ('C', 'Patrimonio y tradición:', [
                    'el patrimonio y las leyendas del pueblo',
                    'los oficios tradicionales, como las recoveras o los tejeros',
                    'la gastronomía andaluza y lo que trajo al-Ándalus a la cocina', 'refranes, coplas y romances']),
                ('D', 'Las instituciones de Andalucía, como la Junta, el Parlamento o el plan INFOCA contra los '
                      'incendios forestales. § Programación, unidad didáctica 4'),
            ]),
            ('artistica', [
                ('C', 'el cante, el baile y el traje de flamenca.'),
                ('C', 'pintores andaluces, como Velázquez o Murillo.'),
            ]),
        ]),
        # ------------------------------------------------------------------ según el supuesto
        ('plantilla', 'Según el supuesto · 1.º (el más frecuente): familias y entorno',
         'Las familias son informadas mediante [9|cauce] y participan en [10|actividad]; con el entorno, se colabora '
         'con [11|entidad] para [función].'),
        ('hueco', 9, 'Cauce para informar a las familias'),
        ('bloques', [
            ('todos', [
                ('1', 'una reunión informativa al inicio, en la que se presenta el reto, e iPasen y la tutoría de tarde '
                      'para informar de los avances.'),
                ('C', 'la tutoría electrónica e iPasen, con una nota breve al cerrar cada fase.'),
                ('C', 'la persona delegada de madres y padres, que traslada la información al grupo de familias.'),
            ]),
        ]),
        ('hueco', 10, 'En qué participan las familias'),
        ('bloques', [
            ('todos', [
                ('1', 'la difusión del producto final.'),
                ('C', 'Otras formas de participar:', [
                    'visitan el aula como personas expertas, como una madre que trabaja en la empresa municipal de '
                    'aguas',
                    'la persona delegada de madres y padres ayuda a difundir la campaña',
                    'la asociación de madres y padres financia la impresión de los carteles',
                    'acompañan al grupo en la salida', 'cocinan una receta saludable o presentan sus juegos en el aula',
                    'aportan objetos y fotografías antiguas para un museo de aula',
                    'responden a un cuestionario breve sobre la propuesta']),
                ('D', 'Una tarea compartida en casa, como registrar durante una semana el consumo de agua o el tiempo '
                      'de pantallas.'),
            ]),
            ('general', [
                ('p', 'En tus supuestos, ajustadas a la frase y con «el alumnado»:', [
                    'las entrevistas, que realizan con el alumnado, y la mañana activa § Tema 1',
                    'el juego en casa con el alumnado y la ludoteca § Tema 2',
                    'el uso de la inteligencia artificial en casa, que acompañan con pautas del centro, y el estreno '
                    'del pódcast § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos, ajustadas a la frase y con «el alumnado»:', [
                    'el voluntariado de los grupos interactivos § Tema 14',
                    'la recogida de objetos en casa, el recuerdo de los pregones de antes con el alumnado y el '
                    'mercadillo § Tema 15',
                    'los cuentos de antes, que cuentan al alumnado, las mochilas viajeras y la feria § Tema 16',
                    'las entrevistas y el jurado popular § Tema 17',
                    'el voluntariado y una tertulia literaria de familiares, en la que leen Platero y yo a la par que '
                    'el alumnado § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 11, 'Con quién se colabora en el entorno, y para qué'),
        ('bloques', [
            ('todos', [
                ('1', 'la concejalía del ayuntamiento relacionada con el tema, que lanza el reto con una carta al '
                      'inicio y recibe el producto al final. § Tu libreta definitiva'),
                ('C', 'Otras colaboraciones:', [
                    'la biblioteca municipal, que presta un lote de libros y acoge la presentación',
                    'la residencia de mayores, que recibe el servicio',
                    'una asociación vecinal o cultural, que comparte sus testimonios',
                    'Cruz Roja, Protección Civil o el centro de salud, que aportan una persona experta',
                    'la radio local, que difunde el producto']),
                ('D', 'El Consejo Local de Infancia y Adolescencia, que eleva la propuesta del grupo al ayuntamiento.'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', ['el centro de salud, entidad aliada del servicio § Tema 1']),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'una asociación de personas con discapacidad intelectual, que aporta su equipo de validación '
                    '§ Tema 14',
                    'la biblioteca municipal, que lanza el reto y presta los lotes de las mochilas viajeras § Tema 16',
                    'el Ayuntamiento, que cede el salón de plenos para la vista oral § Tema 17',
                    'la biblioteca municipal, que lanza el reto y recibirá el audiolibro § Tema 18',
                ]),
            ]),
        ]),
        ('plantilla', 'Según el supuesto · 2.º: planes y programas',
         'La coordinación de [12|plan o programa] [qué aporta a la propuesta].'),
        ('hueco', 12, 'La coordinación de un plan o programa y qué aporta (los programas, con su área, están en la '
                      'tabla del apartado 2)'),
        ('bloques', [
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'La coordinación de Hábitos de Vida Saludable contacta con el centro de salud, entidad aliada del '
                    'servicio. § Tema 1',
                    'La coordinación de «Escuela: Espacio de Paz» incluye la ludoteca en el programa de recreos. '
                    '§ Tema 2',
                    'La coordinación del Plan de Actuación Digital configura las herramientas de inteligencia '
                    'artificial en la cuenta docente, sin datos del alumnado, y la coordinación de coeducación aporta '
                    'un banco de mujeres andaluzas. § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'La coordinación de transformación digital apoya el uso de Book Creator y del blog del centro. '
                    '§ Tema 14',
                    'La coordinación de Aldea aporta pautas de reutilización, y la de Comunica abre la radio escolar a '
                    'las cuñas del curso. § Tema 15',
                    'La coordinación de Comunica abre la radio escolar a las cuñas del curso. § Tema 16',
                    'La coordinación de Comunica aporta pautas de oratoria. § Tema 17',
                ]),
            ]),
        ]),
        ('plantilla', 'Según el supuesto · 3.º: especialistas del equipo docente',
         'El equipo docente, coordinado por la tutoría, acuerda [13|aportación de especialistas de área].'),
        ('hueco', 13, 'Aportación de los especialistas de área'),
        ('bloques', [
            ('todos', [
                ('1', 'con la especialista de Música, que compone con el grupo la canción de la campaña.'),
                ('C', 'Otras aportaciones:', [
                    'Educación Física organiza una ruta a pie o una yincana de orientación',
                    'Inglés traduce con el alumnado los eslóganes o el folleto',
                    'Francés prepara un saludo para el vídeo',
                    'Religión o Atención Educativa trabaja los valores del proyecto',
                    'la persona responsable de la biblioteca prepara el lote de libros',
                    'la coordinación del Plan de Actuación Digital reserva los portátiles']),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['la tutoría se coordina con el maestro de Educación Física § Tema 1']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['la tutoría de segundo acuerda la tutoría entre iguales § Tema 14']),
            ]),
            ('como', [
                ('D', 'el maestro de Educación Física organiza una ruta a pie hasta el depósito de agua del municipio, '
                      'y la maestra de Inglés traduce con el alumnado los eslóganes. § Tu libreta definitiva'),
            ]),
        ]),
        ('plantilla', 'Según el supuesto · 4.º: lo que marca el proyecto educativo',
         'Siguiendo los acuerdos del proyecto educativo, [14|lectura diaria o modelo común de resolución de '
         'problemas].'),
        ('hueco', 14, 'Lo que marca el proyecto educativo'),
        ('bloques', [
            ('general', [
                ('C', 'el plan de orientación y acción tutorial aporta una sesión sobre el tema, como el consumo '
                      'responsable, las emociones o la convivencia digital.'),
                ('C', 'el plan de convivencia aporta las normas consensuadas y la mediación entre iguales.'),
                ('C', 'el plan de igualdad aporta referentes femeninos y un lenguaje no sexista.'),
            ]),
            ('lengua', [
                ('1', 'los treinta minutos diarios de lectura se dedican a textos del tema (noticias, infografías, '
                      'cartas), con antes, durante y después.'),
            ]),
            ('mates', [
                ('1', 'los problemas se resuelven con el modelo común de siete pasos del centro, con un mural en el '
                      'aula.'),
            ]),
        ]),
        ('plantilla', 'Según el supuesto · 5.º: protección de datos',
         'Conforme a la Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de los '
         'derechos digitales, al ser el alumnado menor de catorce años, se recaba por [iPasen] la autorización de las '
         'familias antes de difundir [15|grabaciones o imágenes].'),
        ('hueco', 15, 'Grabaciones o imágenes que se difunden'),
        ('bloques', [
            ('todos', [
                ('1', 'un vídeo grabado por el alumnado. Grabar con fines educativos no requiere consentimiento si solo '
                      'se comparte con el grupo y sus familias en la plataforma del centro; difundirlo en la web o en '
                      'las redes exige la autorización de las familias. § Guía del Consejo de Transparencia y '
                      'Protección de Datos de Andalucía (2024), como en tu libreta'),
                ('C', 'Quien no tenga autorización no queda fuera: participa como cámara, con voz en off o con un '
                      'avatar, o su imagen se difumina en la versión pública.'),
                ('C', 'Se graba con las tabletas del centro, nunca con móviles personales ni por aplicaciones de '
                      'mensajería.'),
                ('C', 'Otros productos que lo requieren: un pódcast con voces del alumnado, fotografías de la '
                      'exposición o el blog de la clase.'),
            ]),
            ('general', [('p', 'En tus supuestos:', ['el pódcast § Tema 6'])]),
            ('lengua', [('p', 'En tus supuestos:', ['la grabación de las voces § Tema 14',
                                                    'la grabación de los ensayos § Tema 17',
                                                    'el audiolibro § Tema 18'], True)]),
        ]),
        ('plantilla', 'Según el supuesto · 6.º: servicios complementarios',
         'La propuesta se extiende a [16|comedor o aula matinal], en coordinación con [responsable del Plan de '
         'Apertura de Centros Docentes].'),
        ('hueco', 16, 'Servicio complementario al que llega la propuesta'),
        ('bloques', [
            ('todos', [
                ('1', 'el comedor, donde el alumnado de quinto actúa como inspector del agua y mide con una jarra '
                      'graduada la que sobra en las mesas, datos que después se usan en Matemáticas. § Tu libreta '
                      'definitiva'),
                ('C', 'el aula matinal, donde se proyectan los vídeos de la campaña y se juega al juego de mesa que ha '
                      'creado el grupo.'),
                ('D', 'Para cerrar: «Así, el aprendizaje sale del aula y se extiende a toda la jornada escolar». § Tu '
                      'libreta definitiva'),
            ]),
            ('general', [
                ('D', 'el comedor, si el centro de interés es la alimentación: el alumnado diseña con la empresa del '
                      'comedor un menú saludable de temporada.'),
            ]),
            ('mates', [
                ('C', 'el comedor, para medir las sobras de comida y calcular el desperdicio. § Como en la unidad '
                      'didáctica 5 de la programación'),
            ]),
            ('como', [
                ('C', 'la actividad extraescolar de robótica, donde se programa un sensor de humedad para el riego del '
                      'huerto.'),
            ]),
        ]),
        ('plantilla', 'Según el supuesto · 7.º: proyecto interdisciplinar',
         'Al tratarse de un proyecto interdisciplinar, se desarrolla también en la hora semanal de autonomía del '
         'centro.'),
        ('bloques', [
            ('todos', [
                ('D', 'Al tratarse de un proyecto interdisciplinar del tercer ciclo, el equipo de ciclo lo presentó al '
                      'Claustro con el visto bueno previo del equipo técnico de coordinación pedagógica, y se '
                      'desarrolla en la hora semanal de autonomía del centro. § Tu libreta definitiva'),
            ]),
        ]),
        # ------------------------------------------------------------------ cierre
        ('plantilla', 'Cierre (siempre)', 'Las conclusiones se trasladarán a la memoria de autoevaluación.'),
        ('bloques', [
            ('todos', [
                ('D', 'Las reuniones de ciclo y de equipo docente se celebran [los lunes por la tarde, de forma '
                      'telemática, salvo las sesiones de evaluación]. Al cierre, el equipo de ciclo valora la '
                      'propuesta con los indicadores acordados y sus conclusiones pasan a la memoria de '
                      'autoevaluación como logros, dificultades y propuestas de mejora, cerrando el ciclo que abrieron '
                      'los objetivos de mejora del rendimiento escolar. § Tu libreta definitiva'),
                ('D', 'Proyecto de gestión: se tendrá en cuenta el presupuesto anual para el desarrollo de determinadas '
                      'actividades que precisen de una pequeña partida económica. § Tu libreta definitiva'),
            ]),
        ]),
    ],
}

# ================================================================================================= 4.2. AULA
EFEMERIDES = {
    'titulo': 'Las efemérides más interesantes (tu libreta definitiva)',
    'cab': ['Fecha', 'Efeméride', 'Por qué merece la pena estudiarla'],
    'anchos': [3.0, 6.4, 7.6],
    'negrita_col0': True,
    'filas': [
        ['10 de octubre', 'Día Mundial de la Salud Mental',
         'Bienestar emocional, inclusión, convivencia y educación para la salud.'],
        ['20 de noviembre', 'Día Mundial de la Infancia', 'Derechos de la infancia, inclusión, participación y '
                                                          'protección.'],
        ['25 de noviembre', 'Día Internacional de la Eliminación de la Violencia contra la Mujer',
         'Coeducación, igualdad, prevención de la violencia y convivencia.'],
        ['16 de diciembre', 'Día de la Lectura en Andalucía',
         'Lectura, competencia lingüística, biblioteca, literatura y cultura andaluza.'],
        ['30 de enero', 'Día Escolar de la No-violencia y la Paz § Así, con guion, en la instrucción',
         'Convivencia, resolución de conflictos, educación emocional y valores.'],
        ['11 de febrero', 'Día Internacional de la Mujer y la Niña en la Ciencia',
         'STEM, igualdad, pensamiento científico y referentes femeninos.'],
        ['28 de febrero', 'Día de Andalucía', 'Patrimonio, cultura andaluza, identidad y conocimiento del entorno.'],
        ['8 de marzo', 'Día Internacional de la Mujer', 'Igualdad, coeducación, estereotipos y educación en valores.'],
        ['23 de abril', 'Día Internacional del Libro',
         'Lectura, escritura, literatura, biblioteca y competencia comunicativa.'],
        ['2 de mayo', 'Día Internacional contra el Acoso y el Ciberacoso',
         'Convivencia, competencia digital, ciudadanía digital y prevención del acoso.'],
        ['5 de junio', 'Día del Medio Ambiente § Así en la instrucción',
         'Sostenibilidad, cambio climático, consumo responsable y educación ambiental.'],
    ],
}

AULA = {
    'titulo': '4.2. Intervención a nivel de aula: situación de aprendizaje',
    'epigrafe': '4.2. A NIVEL DE AULA: SITUACIÓN DE APRENDIZAJE «[TÍTULO]»',
    'reglas': [
        'Título entre comillas, curso, área eje y áreas en conexión.',
        'Trimestre, sesiones y semanas, y la efeméride con el nombre de la instrucción, tal cual.',
        'El reto, con las palabras del enunciado; el producto final y su destinatario real.',
        'El Objetivo de Desarrollo Sostenible, con número y nombre, y la línea o el objetivo del contexto.',
    ],
    'cuerpo': [
        ('plantilla', 'Siempre · párrafo 1: los datos de la situación',
         'A nivel de aula, la propuesta se concreta en la situación de aprendizaje «[título]», dirigida al grupo de '
         '[curso] de Educación Primaria y planteada desde [área eje], en conexión con [áreas]. Se desarrolla durante '
         'el [trimestre], a lo largo de [1|n.º] sesiones distribuidas en [n.º] semanas, coincidiendo con '
         '[2|efeméride]. Parte del reto de [reto con palabras del enunciado] y culmina en [producto final], que se '
         'presentará a [destinatario].'),
        ('hueco', 1, 'Número de sesiones'),
        ('bloques', [
            ('todos', [
                ('1', '12 sesiones en 3 o 4 semanas, lo más habitual.'),
                ('C', 'Entre 8 y 15 sesiones, según el producto.'),
                ('C', '14 sesiones de 60 minutos distribuidas en tres semanas. § Tu libreta definitiva'),
                ('D', 'Con la norma: «El artículo 8 y el anexo I de la Orden de 30 de mayo de 2023 organizan el horario '
                      'lectivo semanal en veinticinco sesiones, recreo incluido, respetando el horario mínimo de cada '
                      'área, por lo que la propuesta constará de [14] sesiones de [60] minutos, distribuidas en [tres] '
                      'semanas». § Tu libreta definitiva'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['doce sesiones en cuatro semanas § Temas 1 y 6',
                                            'doce sesiones en tres semanas § Tema 2'], True),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['doce sesiones en cuatro semanas § Temas 14 a 18']),
            ]),
        ]),
        ('hueco', 2, 'Efeméride (instrucción de efemérides del curso 2026-2027; los nombres, tal cual)'),
        ('bloques', [
            ('todos', [
                ('1', 'Las más útiles, según el tema:', [
                    '**Patrimonio.** Día de Andalucía (28 de febrero)',
                    '**Convivencia.** Día Escolar de la No-violencia y la Paz (30 de enero)',
                    '**Lectura.** Día Internacional del Libro (23 de abril)',
                    '**Sostenibilidad.** Día del Medio Ambiente (5 de junio)']),
                ('C', 'Primer trimestre:', [
                    'Día Mundial de la Salud Mental (10 de octubre)', 'Día de la Hispanidad (12 de octubre)',
                    'Día de la Empresa Andaluza (28 de octubre)', 'Día del Flamenco (16 de noviembre)',
                    'Día Mundial de la Infancia (20 de noviembre)', 'Día Internacional de la Música (22 de noviembre)',
                    'Día Internacional de la Eliminación de la Violencia contra la Mujer (25 de noviembre)',
                    'Día de la Bandera Andaluza (4 de diciembre)', 'Día de la Constitución Española (6 de diciembre)',
                    'Día de la Lectura en Andalucía (16 de diciembre)']),
                ('C', 'Segundo trimestre:', [
                    'Día Escolar de la No-violencia y la Paz (30 de enero)',
                    'Día Internacional de la Mujer y la Niña en la Ciencia (11 de febrero)',
                    'Día de Andalucía (28 de febrero)', 'Día Internacional de la Mujer (8 de marzo)']),
                ('C', 'Tercer trimestre:', [
                    'Día Mundial de la Salud (7 de abril)', 'Día Internacional del Libro (23 de abril)',
                    'Día Internacional contra el Acoso y el Ciberacoso (2 de mayo)', 'Día de Europa (9 de mayo)',
                    'Día Internacional de las Familias (15 de mayo)', 'Día del Medio Ambiente (5 de junio)',
                    'Día de la Memoria Histórica y Democrática (14 de junio)']),
                ('D', 'Una fecha internacional que no está en la instrucción, citada como tal y no como efeméride del '
                      'centro: el Día Internacional del Juego (11 de junio), de Naciones Unidas. § Rafa'),
                ('p', 'Si cae en fin de semana, como en tus supuestos: «hasta el 30 de enero, Día Escolar de la '
                      'No-violencia y la Paz, que el centro celebra el viernes 29, al caer en sábado». § Tema 2'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['Día Mundial de la Salud (7 de abril) § Tema 1',
                                            'Día Escolar de la No-violencia y la Paz (30 de enero) § Tema 2',
                                            'Día Internacional de la Mujer (8 de marzo) § Tema 6']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['Día Mundial de la Infancia (20 de noviembre) § Tema 14',
                                            'Día del Medio Ambiente (5 de junio) § Tema 15',
                                            'Día Internacional de las Familias (15 de mayo) § Tema 16',
                                            'Día de Andalucía (28 de febrero) § Tema 17',
                                            'Día Internacional del Libro (23 de abril) § Tema 18']),
            ]),
        ]),
        ('tabla', EFEMERIDES),
        ('plantilla', 'Siempre · párrafo 2: Objetivo de Desarrollo Sostenible y contexto',
         'La situación conecta con los intereses del alumnado y con el Objetivo de Desarrollo Sostenible (ODS) '
         '[3|número y nombre], y da continuidad a [la línea general de actuación pedagógica y la concreción '
         'curricular o el objetivo general destinado a la mejora del rendimiento escolar y de la calidad educativa '
         'del centro, citado en el contexto].'),
        ('hueco', 3, 'Objetivo de Desarrollo Sostenible (número y nombre)'),
        ('bloques', [
            ('todos', [
                ('1', 'El del tema:', [
                    '**Salud.** 3 Salud y bienestar', '**Igualdad.** 5 Igualdad de género',
                    '**Agua.** 6 Agua limpia y saneamiento',
                    '**Pueblo y patrimonio.** 11 Ciudades y comunidades sostenibles',
                    '**Consumo.** 12 Producción y consumo responsables', '**Clima.** 13 Acción por el clima',
                    '**Convivencia.** 16 Paz, justicia e instituciones sólidas'], True),
                ('C', 'Otros:', [
                    '1 Fin de la pobreza', '2 Hambre cero', '7 Energía asequible y no contaminante',
                    '10 Reducción de las desigualdades', '14 Vida submarina', '15 Vida de ecosistemas terrestres',
                    '17 Alianzas para lograr los objetivos, si colabora una entidad del entorno'], True),
                ('C', '4 Educación de calidad, que encaja con cualquier propuesta educativa.'),
                ('D', 'Junto al ODS, un reto del siglo XXI del anexo I del Real Decreto 157/2022, literal (están en el '
                      'apartado 3). § Tu libreta definitiva'),
                ('D', 'Para cerrar el párrafo: «El artículo 3.1 de la Orden de 30 de mayo de 2023 establece que las '
                      'situaciones de aprendizaje integren elementos de distintas áreas y atiendan a la diversidad, '
                      'las necesidades y los intereses del alumnado, sentido que guía esta propuesta». § Tu libreta '
                      'definitiva'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['3 Salud y bienestar § Tema 1',
                                            '16 Paz, justicia e instituciones sólidas § Tema 2',
                                            '5 Igualdad de género § Tema 6']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', ['4 Educación de calidad § Temas 14, 16 y 18',
                                            '12 Producción y consumo responsables § Tema 15',
                                            '10 Reducción de las desigualdades § Tema 17']),
            ]),
        ]),
    ],
}

APARTADOS = [CENTRO, AULA] + C3.APARTADOS + C4.APARTADOS
