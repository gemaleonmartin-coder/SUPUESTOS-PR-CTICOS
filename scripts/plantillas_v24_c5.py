"""Plantillas v24 (versión 24.6): 5. Conclusión.

La conclusión sigue la narrativa de la conclusión de los temas 2, 3, 6, 14 y 15: tres párrafos, el primero con la
síntesis, el segundo con el principio que la respalda y el tercero, «En definitiva», con el valor y una frase célebre.
Del supuesto toma lo que pide la libreta mágica (7.12, la lista de comprobación y la tabla de errores): la respuesta al
enunciado con sus palabras clave, el título, los dos niveles, la inclusión y la evaluación, sin ideas, normas ni autores
nuevos. Por eso la frase del cierre es la de la introducción: cierre en círculo, como el «termina donde empezó» del
tema 15 y el «cierre circular» de la libreta mágica.
Los ejemplos salen del texto de los ocho supuestos (temas 1, 2, 6 y 14 a 18).
"""

RESPUESTAS_GENERAL = [
    'el **aprendizaje-servicio**, desde **dos áreas**, puede partir de los **logros del desarrollo motor** del '
    'alumnado para cuidar la **salud y el bienestar en la comunidad** § Tema 1',
    'una **propuesta didáctica** orientada a **actividades lúdicas**, con su **secuencia didáctica**, puede concretar '
    'el currículo atendiendo a los **diferentes niveles de decisión** § Tema 2; la metodología cooperativa y la '
    'situación de aprendizaje integrada, en la frase siguiente',
    'la escuela puede **no dar la espalda a la inteligencia artificial** y, a la vez, enseñar un **uso adecuado de '
    'internet**, si el alumnado **entrevista con ella a personajes históricos** y contrasta sus respuestas con '
    '**técnicas cooperativas** § Tema 6; el Objetivo de Desarrollo Sostenible 5, en el párrafo 2',
]

RESPUESTAS_LENGUA = [
    'un **Proyecto Educativo** comprometido con la **transformación digital**, la **inclusión** y las **metodologías '
    'de éxito educativo** puede **mejorar la competencia en comunicación lingüística** de todo el alumnado § Tema 14',
    'los **textos cotidianos** permiten desarrollar la **competencia en comunicación lingüística** de manera '
    '**funcional y motivante**, desde el **enfoque comunicativo integral** del área § Tema 15',
    'un **evento lector** en torno a una **efeméride** puede convertir al curso en **patrocinador de la lectura** como '
    '**herramienta de aprovechamiento del tiempo libre** § Tema 16',
    'el **plano comunicativo oral** puede desarrollarse de **forma lúdica y motivante** a la vez que se **pone en valor '
    'la peculiaridad de la modalidad lingüística andaluza** § Tema 17',
    'en una **Comunidad de Aprendizaje**, las **actuaciones educativas de éxito** hacen de la **mejora de la '
    'competencia lectora** una tarea de toda la comunidad § Tema 18',
]

DE_DONDE = {
    'titulo': 'De dónde sale cada pieza: nada es nuevo',
    'cab': ['Párrafo', 'Pieza', 'Dónde ya está escrita'],
    'anchos': [2.5, 6.5, 8.0],
    'negrita_col0': True,
    'filas': [
        ['1', 'La respuesta al enunciado',
         'Las palabras clave del enunciado, las mismas de la introducción (párrafo 3)'],
        ['', 'La coordinación docente', '4.1: lo que acordó el Equipo Técnico de Coordinación Pedagógica'],
        ['', 'El título, el curso y el producto', 'La introducción (párrafo 3) y el 4.2'],
        ['', 'La metodología', '4.2.2'],
        ['', 'Las medidas para todo el grupo', '4.2.4'],
        ['', 'La evaluación formativa referida a criterios', '4.2.5'],
        ['', 'Lo que se lleva el alumnado', 'La libreta mágica («Valor») o la conclusión de tus temas 2, 3, 6 y 15'],
        ['2', 'El principio pedagógico', '4.2.2, párrafo 1, sin repetir el artículo'],
        ['', 'El Objetivo de Desarrollo Sostenible', '4.2, párrafo 2'],
        ['3', 'La respuesta a la pregunta', 'La pregunta retórica de la introducción (párrafo 1)'],
        ['', 'Las tres acciones de cada estudiante', '4.2.3, la secuencia'],
        ['', 'La frase final y su autor', 'La introducción (párrafo 1)'],
    ],
    'combinar': [(0, 6, 0), (7, 8, 0), (9, 11, 0)],
    'juntar': True,
}

CONCLUSION = {
    'titulo': '5. Conclusión',
    'epigrafe': '5. CONCLUSIÓN',
    'reglas': [
        'Tres párrafos, como la conclusión de tus temas: la respuesta al supuesto con la síntesis; el principio que la '
        'respalda; y, con «En definitiva», el valor y el cierre en círculo con la frase de la introducción.',
        'Nada nuevo: ni ideas, ni normas, ni autores. Cada pieza ya está escrita en otro apartado (tabla del final).',
        'Obligatorio: las palabras clave del enunciado (si enumera tareas, todas), el título de la situación de '
        'aprendizaje, los dos niveles, la inclusión y la evaluación. § Libreta mágica',
        'Impersonal y sin repetir el índice: se resume lo que se hace, no los epígrafes. § Libreta mágica',
        'Extensión: la de la conclusión de tus temas o un poco más, entre 230 y 270 palabras. § Tus temas: de 175 '
        'palabras (tema 6) a 273 (tema 15)',
    ],
    'cuerpo': [
        ('plantilla', 'Párrafo 1 · Respuesta al supuesto y síntesis',
         'La intervención presentada muestra que [1|la respuesta al enunciado, con sus palabras clave]. Para ello, la '
         'propuesta combina, a nivel de centro, la coordinación docente en torno a [2|lo que acordó el Equipo Técnico '
         'de Coordinación Pedagógica en el 4.1] y, a nivel de aula, la situación de aprendizaje «[título]», en la que '
         'el alumnado de [curso] [lo que hace y su producto] mediante [la metodología del 4.2.2], con medidas que '
         'garantizan la participación de todo el grupo y una evaluación formativa referida a criterios. Así, el '
         'alumnado [3|lo que se lleva].'),
        ('hueco', 1, 'La respuesta al enunciado, con sus palabras clave'),
        ('bloques', [
            ('todos', [
                ('1', 'Las palabras clave del enunciado, literales, en una frase que responda a lo que pide. Si enumera '
                      'tareas, todas. § El arranque es el de tus temas 2 y 14, «El análisis desarrollado muestra '
                      'que…», con «la intervención presentada», como la llama la libreta mágica'),
                ('C', 'Otro arranque: «El recorrido realizado permite afirmar que…». § Tema 3'),
                ('C', 'Otro arranque: «La propuesta presentada ha mostrado que…». § Tema 6: «El presente tema ha '
                      'mostrado que…»'),
                ('C', '«La intervención presentada da respuesta a [la demanda del enunciado, con sus palabras '
                      'clave]». § Libreta mágica, plantilla de redacción, sin «En definitiva», que aquí abre el '
                      'párrafo 3'),
            ]),
            ('general', [
                ('p', 'Propuesta con tus supuestos, con las palabras clave en negrita:', RESPUESTAS_GENERAL),
                ('p', 'Si el enunciado nombra alumnado concreto, como en el tema 1, se añade tras «todo el grupo»: «…, '
                      'también del alumno con necesidades educativas especiales y de la alumna con dificultades '
                      'específicas del aprendizaje».'),
            ]),
            ('lengua', [
                ('p', 'Propuesta con tus supuestos, con las palabras clave en negrita:', RESPUESTAS_LENGUA),
            ]),
        ]),
        ('hueco', 2, 'La coordinación docente, la del 4.1'),
        ('bloques', [
            ('todos', [
                ('1', 'Lo que acordó el Equipo Técnico de Coordinación Pedagógica en tu 4.1, sin repetir el decreto. '
                      '§ Libreta mágica: «una actuación coordinada a nivel de centro»'),
                ('C', '…, con [las familias, la entidad o el plan del 4.1], si el enunciado los nombra. § Tu 4.1: el '
                      'centro de salud (tema 1), la asociación de personas con discapacidad intelectual (tema 14), la '
                      'biblioteca municipal (temas 16 y 18) o el Ayuntamiento (tema 17)'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', [
                    '«Muévete en familia» § Tema 1, Día Mundial de la Salud',
                    '«Jugamos en paz» § Tema 2, Día Escolar de la No-violencia y la Paz',
                    '«Mujeres que hicieron historia» § Tema 6, en torno al 8 de marzo',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', [
                    '«Derecho a entender» § Tema 14, Día Mundial de la Infancia',
                    '«Dale una segunda vida» § Tema 15, Día del Medio Ambiente',
                    '«El Viso lee en familia» § Tema 16, Día Internacional de las Familias',
                    '«Así hablamos, así somos» § Tema 17, Día de Andalucía',
                    'una tertulia literaria dialógica semanal en todos los cursos § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 3, 'Lo que se lleva el alumnado'),
        ('bloques', [
            ('todos', [
                ('1', 'se prepara para afrontar los retos del siglo XXI y participar activamente en su entorno. '
                      '§ Libreta mágica, «Valor»; tema 3: «preparando al alumnado para integrarse en la sociedad y '
                      'afrontar los retos del siglo XXI»'),
                ('C', 'avanza hacia el Perfil de salida y la escuela, hacia su meta de formar una ciudadanía competente, '
                      'crítica y comprometida. § Tema 2. El Perfil de salida es el anexo I del Real Decreto 157/2022; '
                      'en tu supuesto del tema 2, esa meta ya está en la introducción'),
                ('C', 'podrá participar en una sociedad cambiante y afrontar retos y profesiones que quizá aún ni '
                      'siquiera existen. § Tema 6'),
            ]),
            ('lengua', [
                ('1', 'gana una competencia de la que dependen el éxito en todas las áreas, la participación crítica en '
                      'la sociedad y la igualdad de oportunidades. § Tema 15: «De ambas dependen el éxito en todas '
                      'las áreas, la participación crítica en la sociedad y la igualdad de oportunidades»'),
            ]),
        ]),
        ('plantilla', 'Párrafo 2 · El principio que la respalda',
         'Esta respuesta no es solo una opción didáctica, sino un principio pedagógico de la etapa: [4|el principio del '
         '4.2.2 más ligado al enunciado]. Con ello, [lo que trabaja la propuesta, o «su enseñanza»] se convierte en una '
         'responsabilidad compartida por todo el centro, en coherencia con el Objetivo de Desarrollo Sostenible [5|el '
         'del 4.2].'),
        ('hueco', 4, 'El principio pedagógico del 4.2.2, sin repetir el artículo'),
        ('bloques', [
            ('todos', [
                ('1', 'Uno de los tres de la plantilla del 4.2.2, el que más se relacione con el enunciado:', [
                    '**Inclusión.** el Diseño Universal para el Aprendizaje, con objeto de garantizar una efectiva '
                    'educación inclusiva',
                    '**Andalucía.** el conocimiento del patrimonio cultural y natural de Andalucía',
                    '**Digital.** la integración de las tecnologías de la información y la comunicación desde todas '
                    'las áreas',
                ]),
                ('C', 'Otro arranque del párrafo: «Su importancia se refleja en uno de los principios pedagógicos de la '
                      'etapa, [el principio]». § Tema 3'),
                ('C', 'Otro arranque del párrafo: «Esa trascendencia encuentra eco en los principios pedagógicos de la '
                      'etapa, de forma muy especial en [el principio]». § Tema 15'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', [
                    'la realización de proyectos significativos para el alumnado, con el servicio a los abuelos '
                    '§ Tema 1, letra i)',
                    'la resolución pacífica de conflictos y los modelos de convivencia basados en la diversidad y el '
                    'respeto § Tema 2, letra h)',
                    'la integración de las tecnologías de la información y la comunicación desde todas las áreas, con '
                    'la inteligencia artificial § Tema 6, letra c)',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', [
                    'la lectura, el primero de todos, con un tiempo diario no inferior a treinta minutos § Temas 14, '
                    '15, 16 y 18, letra a)',
                    'el desarrollo de las destrezas orales básicas, «potenciando aspectos clave como el debate y la '
                    'oratoria» § Tema 17, letra a)',
                    'el desarrollo sostenible y el medio ambiente, con la reutilización de objetos § Tema 15, letra d)',
                ]),
            ]),
        ]),
        ('hueco', 5, 'El Objetivo de Desarrollo Sostenible, el del 4.2'),
        ('bloques', [
            ('todos', [
                ('1', 'El mismo del 4.2, con su número y su nombre: «…en coherencia con el Objetivo de Desarrollo '
                      'Sostenible 16, Paz, justicia e instituciones sólidas».'),
                ('p', 'Si quieres añadir la proyección, que la libreta mágica da como recomendable, al final del '
                      'párrafo: «Además, la experiencia podrá incorporarse a la programación del ciclo y extenderse a '
                      'otros cursos». Suma unas quince palabras.'),
            ]),
            ('general', [
                ('p', 'En tus supuestos: 3, Salud y bienestar (tema 1); 16, Paz, justicia e instituciones sólidas '
                      '(tema 2); y 5, Igualdad de género (tema 6).'),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos: 4, Educación de calidad (temas 14, 16 y 18); 12, Producción y consumo '
                      'responsables (tema 15); y 10, Reducción de las desigualdades (tema 17).'),
            ]),
        ]),
        ('plantilla', 'Párrafo 3 · En definitiva: el valor y el cierre en círculo',
         'En definitiva, [6|la respuesta a la pregunta retórica de la introducción]. Cada estudiante que [7|tres '
         'acciones de tu secuencia] [lo que gana]. Por eso, la escuela ha de [lo que debe garantizar o cuidar], '
         'convencida, como [8|el autor de la frase de la introducción], de que «[su frase]».'),
        ('hueco', 6, 'La respuesta a la pregunta retórica de la introducción'),
        ('bloques', [
            ('todos', [
                ('1', 'La respuesta a tu pregunta, en una frase, con la misma imagen.'),
                ('C', 'En lugar de «En definitiva»: «Esta propuesta termina donde empezó, en la certeza de que [la '
                      'respuesta]». § Tema 15: «Este recorrido termina donde empezó, en la certeza de que…»'),
                ('C', '«[Tres verbos de la propuesta] son, en definitiva, tres verbos de un mismo compromiso: [cuál]». '
                      '§ Tema 2: «Concretar, programar y coordinar son, en definitiva, tres verbos de un mismo '
                      'compromiso»'),
                ('C', '«En definitiva, [lo que trabaja la propuesta] no es una labor individual, sino un compromiso '
                      'compartido que [lo que da al alumnado]». § Tema 3'),
            ]),
            ('general', [
                ('p', 'Propuesta con tus supuestos:', [
                    'la infancia de hoy puede volver a jugar como jugaban sus abuelos y, además, hacerlo junto a ellos '
                    '§ Tema 1: «¿Juega hoy la infancia como jugaban sus abuelos?»',
                    'un juego en el que nadie pierde sí acerca a esa meta, porque enseña que se gana o se pierde '
                    'juntos § Tema 2: «¿Puede un juego en el que nadie pierde acercar a esa meta?»',
                    'la inteligencia artificial devuelve una realidad en la que apenas aparecen las mujeres, pero el '
                    'alumnado ha aprendido a detectar ese sesgo y a rescatarlas § Tema 6: «Sin embargo, ¿qué realidad '
                    'devuelve?»',
                ]),
            ]),
            ('lengua', [
                ('p', 'Propuesta con tus supuestos (las preguntas están en la introducción):', [
                    'cuando el vestido del lenguaje no le sirve a todo el mundo, la escuela puede ajustarlo § Tema 14',
                    'el lenguaje, como todo vestido, se ajusta a cada ocasión, y el alumnado ha aprendido a ajustarlo '
                    'en cada texto del mercadillo § Tema 15',
                    'un niño o una niña elige un libro en su tiempo libre cuando la lectura se comparte y se celebra en '
                    'familia § Tema 16',
                    'hablar andaluz no es hablar mal, como ha reconocido el jurado de familias al absolver al habla '
                    'andaluza § Tema 17',
                    'un solo docente no puede mejorar la lectura de todo su grupo, pero sí una comunidad que lee unida '
                    '§ Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 7, 'Tres acciones de tu secuencia y lo que gana cada estudiante'),
        ('bloques', [
            ('todos', [
                ('1', 'Tres cosas que hace cada estudiante en tu secuencia y lo que gana con ellas. § Tema 14: «Cada '
                      'estudiante que defiende una idea, escribe para ser leído o descubre otras vidas en un libro '
                      'ensancha su mundo y hace más equitativa, consciente y libre la sociedad»'),
                ('C', '«[Enseñar lo que trabaja la propuesta] es entregar esa llave a cada estudiante, porque quien '
                      '[acción] empieza a abrir puertas que nadie podrá cerrarle». § Tema 15'),
            ]),
            ('general', [
                ('p', 'Propuesta con tus supuestos (las acciones son de tu secuencia):', [
                    'Cada estudiante que entrevista a sus abuelos, adapta un juego a los mayores o lo dirige como '
                    'monitor en el patio descubre que moverse es también una forma de cuidar a los demás. § Tema 1',
                    'Cada estudiante que redacta una regla, la ensaya en pareja o la explica a las familias aprende a '
                    'resolver los conflictos en paz. § Tema 2',
                    'Cada estudiante que pregunta a la inteligencia artificial, decide si su respuesta es un dato o un '
                    'bulo o pone voz a una mujer olvidada aprende a contrastar antes de creer. § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Propuesta con tus supuestos (las acciones son de tu secuencia):', [
                    'Cada estudiante que adapta una leyenda, la lee a un niño o una niña de segundo o le pone voz '
                    'ensancha su mundo y el de los demás. § Tema 14',
                    'Cada estudiante que caza los textos de su calle, escribe la etiqueta de un objeto o lanza un '
                    'pregón descubre que la lengua sirve para la vida. § Tema 15',
                    'Cada estudiante que escoge un libro, lo recomienda como una receta o comparte en casa la mochila '
                    'viajera convierte la lectura en una forma de disfrutar el tiempo libre. § Tema 16',
                    'Cada estudiante que recoge las palabras de sus abuelos, prepara sus argumentos o presenta su '
                    'alegato en el salón de plenos gana confianza para hablar en público sin renunciar a su acento. '
                    '§ Tema 17',
                    'Cada estudiante que comparte su párrafo en la tertulia, aprende en un grupo interactivo o graba '
                    'un capítulo del audiolibro descubre que leer es también encontrarse con los demás. § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 8, 'El cierre: la frase de la introducción, con su autor'),
        ('bloques', [
            ('todos', [
                ('1', '…, convencida, como [autor], de que «[su frase, con minúscula]». § Tema 15: «convencida, como '
                      'Malala Yousafzai, de que…»; la frase, la misma de tu introducción'),
                ('C', '…, porque, como escribió [autor], «[su frase]». § Temas 2 y 3: «Como advirtió Henry Adams…», '
                      '«como advirtió Haim Ginott…»'),
                ('C', '«Como [actividad o metáfora de la primera sesión], [actividad central] resume [idea]». '
                      '§ Libreta mágica, «Cierre circular»'),
                ('C', 'Una frase propia breve. § Libreta mágica: «Solo citas verificadas o frase propia»'),
                ('p', 'Una frase nueva, como las de tus temas (Rodari, Malala Yousafzai, Ginott), iría contra la regla '
                      '«sin autores nuevos». Por eso vuelve la de la introducción, y no hay que memorizar otra. '
                      '§ Libreta mágica; la libreta del año pasado cerraba también la exposición rescatando una cita'),
            ]),
            ('general', [
                ('p', 'Propuesta con tus supuestos (la frase, la de tu introducción):', [
                    'partir de las posibilidades reales de cada estudiante, convencida, como Jean-Jacques Rousseau, de '
                    'que «la infancia tiene maneras de ver, de pensar y de sentir que le son propias; nada hay menos '
                    'sensato que querer sustituirlas por las nuestras» § Tema 1',
                    'fijar su rumbo en la convivencia, convencida, como Séneca, de que «ningún viento es favorable para '
                    'quien no sabe a qué puerto se dirige» § Tema 2',
                    'enseñar a usar la inteligencia artificial con espíritu crítico, convencida, como John Culkin, de '
                    'que «damos forma a nuestras herramientas y, después, ellas nos dan forma a nosotros» § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Propuesta con tus supuestos (la frase, la de tu introducción):', [
                    'garantizar el derecho de todos los niños y niñas a entender lo que leen, convencida, como Samuel '
                    'Johnson, de que «el lenguaje es el vestido del pensamiento» § Tema 14',
                    'enseñar a escoger las palabras de cada ocasión, convencida, como Samuel Johnson, de que «el '
                    'lenguaje es el vestido del pensamiento» § Tema 15',
                    'cuidar el deseo de leer dentro y fuera del aula, convencida, como Samuel Johnson, de que «el '
                    'lenguaje es el vestido del pensamiento» § Tema 16',
                    'dar valor a cada forma de hablar, convencida, como Steven Pinker, de que «las personas saben '
                    'hablar más o menos en el mismo sentido en que las arañas saben tejer sus telas» § Tema 17',
                    'abrir sus puertas a toda la comunidad, convencida, como James P. Comer, de que «ningún '
                    'aprendizaje significativo puede ocurrir sin una relación significativa» § Tema 18',
                ]),
            ]),
            ('artistica', [
                ('1', '…, convencida, como Paul Klee, de que «el arte no reproduce lo visible, sino que hace visible». '
                      '§ Tema 12, si es la frase de tu introducción'),
            ]),
        ]),
        ('sub', 'Así queda entera: propuesta con tus supuestos 2 y 14, de unas 265 palabras'),
        ('bloques', [
            ('general', [
                ('h', None, 'Tema 2 · «Aquí nadie pierde»'),
                ('p', 'La intervención presentada muestra que una propuesta didáctica orientada a actividades lúdicas, '
                      'con su secuencia didáctica, puede concretar el currículo atendiendo a los diferentes niveles de '
                      'decisión. Para ello, la propuesta combina, a nivel de centro, la coordinación docente en torno '
                      'a «Jugamos en paz» y, a nivel de aula, la situación de aprendizaje integrada «Aquí nadie pierde: '
                      'una ludoteca cooperativa para la paz», en la que el alumnado de quinto diseña juegos de mesa '
                      'para una ludoteca abierta a todo el centro mediante la metodología cooperativa, con medidas que '
                      'garantizan la participación de todo el grupo y una evaluación formativa referida a criterios. '
                      'Así, el alumnado avanza hacia el Perfil de salida y la escuela, hacia su meta de formar una '
                      'ciudadanía competente, crítica y comprometida.'),
                ('p', 'Esta respuesta no es solo una opción didáctica, sino un principio pedagógico de la etapa: la '
                      'resolución pacífica de conflictos y los modelos de convivencia basados en la diversidad y el '
                      'respeto. Con ello, la convivencia se convierte en una responsabilidad compartida por todo el '
                      'centro, en coherencia con el Objetivo de Desarrollo Sostenible 16, Paz, justicia e instituciones '
                      'sólidas.'),
                ('p', 'En definitiva, un juego en el que nadie pierde sí acerca a esa meta, porque enseña que se gana o '
                      'se pierde juntos. Cada estudiante que redacta una regla, la ensaya en pareja o la explica a las '
                      'familias aprende a resolver los conflictos en paz. Por eso, la escuela ha de fijar su rumbo en '
                      'la convivencia, convencida, como Séneca, de que «ningún viento es favorable para quien no sabe a '
                      'qué puerto se dirige».'),
            ]),
            ('lengua', [
                ('h', None, 'Tema 14 · «Bécquer para todos»'),
                ('p', 'La intervención presentada muestra que un Proyecto Educativo comprometido con la transformación '
                      'digital, la inclusión y las metodologías de éxito educativo puede mejorar la competencia en '
                      'comunicación lingüística de todo el alumnado. Para ello, la propuesta combina, a nivel de '
                      'centro, la coordinación docente en torno a «Derecho a entender» y, a nivel de aula, la situación '
                      'de aprendizaje «Bécquer para todos: leyendas en lectura fácil», en la que el alumnado de quinto '
                      'adapta cuatro leyendas de Bécquer para una biblioteca digital accesible mediante grupos '
                      'interactivos, con medidas que garantizan la participación de todo el grupo y una evaluación '
                      'formativa referida a criterios. Así, el alumnado gana una competencia de la que dependen el '
                      'éxito en todas las áreas, la participación crítica en la sociedad y la igualdad de '
                      'oportunidades.'),
                ('p', 'Esta respuesta no es solo una opción didáctica, sino un principio pedagógico de la etapa: la '
                      'lectura, el primero de todos, con un tiempo diario no inferior a treinta minutos. Con ello, su '
                      'enseñanza se convierte en una responsabilidad compartida por todo el centro, en coherencia con '
                      'el Objetivo de Desarrollo Sostenible 4, Educación de calidad.'),
                ('p', 'En definitiva, cuando el vestido del lenguaje no le sirve a todo el mundo, la escuela puede '
                      'ajustarlo. Cada estudiante que adapta una leyenda, la lee a un niño o una niña de segundo o le '
                      'pone voz ensancha su mundo y el de los demás. Por eso, la escuela ha de garantizar el derecho de '
                      'todos los niños y niñas a entender lo que leen, convencida, como Samuel Johnson, de que «el '
                      'lenguaje es el vestido del pensamiento».'),
            ]),
        ]),
        ('tabla', DE_DONDE),
        ('texto', 'Por qué así: la estructura es la de la conclusión de tus temas; lo obligatorio y lo que no se hace, '
                  'de la libreta mágica; y el cierre en círculo, del «Este recorrido termina donde empezó» del tema 15 '
                  'y del «cierre circular» de la libreta mágica. En el párrafo 2 no se repite «artículo 6 del Decreto '
                  '101/2023», porque tu regla del 4.2.2 dice «El artículo 6, solo aquí».'),
        ('texto', 'Tiempo: la libreta mágica reservaba a la conclusión 90 palabras y 4 minutos; al mismo ritmo, unas 265 '
                  'palabras son unos 12 minutos, que hay que sacar del resto de los 135 minutos.'),
    ],
}

APARTADOS = [CONCLUSION]
