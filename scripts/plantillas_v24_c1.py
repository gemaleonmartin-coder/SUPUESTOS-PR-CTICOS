"""Plantillas por importancia, versión 24: normativa, 1. Introducción, 2. Contextualización y 3. Marco.

Solo textos ya comprobados: tus temas definitivos (1, 2, 3, 12, 14 y 17), los supuestos (temas 1, 2, 6 y 14 a 18),
la programación, tu libreta definitiva, la libreta mágica, el manual, las plantillas anteriores y las normas.
Marcas: [n|hueco] con opciones; [hueco] libre; **negrita**; « § » abre la nota gris (tema o fuente).
"""

LOE = ('Ley Orgánica 2/2006, de 3 de mayo, de Educación (LOE), modificada por la Ley Orgánica 3/2020, de 29 de '
       'diciembre (LOMLOE)')
ORDEN_30 = ('Orden de 30 de mayo de 2023, por la que se desarrolla el currículo correspondiente a la etapa de '
            'Educación Primaria en la Comunidad Autónoma de Andalucía, se regulan determinados aspectos de la atención '
            'a la diversidad y a las diferencias individuales, se establece la ordenación de la evaluación del proceso '
            'de aprendizaje del alumnado y se determina el proceso de tránsito entre las diferentes etapas educativas')
RESOLUCION = ('Resolución de 29 de junio de 2026, conjunta de la Dirección General de Innovación y Formación del '
              'Profesorado y de la Dirección General de Participación e Inclusión Educativa, por la que se articula la '
              'integración y unificación de los distintos programas educativos gestionados por ambas direcciones, se '
              'establece el procedimiento de participación en los mismos, así como su organización y funcionamiento '
              'para el curso académico 2026/2027')

# ================================================================================================= 0. NORMATIVA
NORMATIVA = {
    'titulo': '0. Normativa',
    'grupos': [
        ('Estatal', [
            'Ley Orgánica 2/2006, de 3 de mayo, de Educación, modificada por la Ley Orgánica 3/2020, de 29 de '
            'diciembre.',
            'Real Decreto 157/2022, de 1 de marzo, por el que se establecen la ordenación y las enseñanzas mínimas de '
            'la Educación Primaria.',
            'Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de los derechos '
            'digitales.',
        ]),
        ('Autonómica', [
            'Ley 17/2007, de 10 de diciembre, de Educación de Andalucía.',
            'Decreto 483/2026, de 31 de agosto, por el que se adoptan medidas para la mejora del funcionamiento del '
            'sistema educativo y de la gestión de la actividad docente en la enseñanza no universitaria en Andalucía, '
            'que modifica el Decreto 328/2010, de 13 de julio, por el que se aprueba el Reglamento Orgánico de las '
            'escuelas infantiles de segundo ciclo, de los colegios de educación primaria, de los colegios de educación '
            'infantil y primaria, y de los centros públicos específicos de educación especial.',
            'Decreto 101/2023, de 9 de mayo, por el que se establece la ordenación y el currículo de la etapa de '
            'Educación Primaria en la Comunidad Autónoma de Andalucía.',
            'Orden de 31 de agosto de 2026, por la que se establecen medidas para la mejora de la organización, el '
            'funcionamiento y la gestión del sistema educativo en las enseñanzas no universitarias de Andalucía, que '
            'modifica la ' + ORDEN_30 + '.',
            'Orden de 20 de junio de 2011, por la que se adoptan medidas para la promoción de la convivencia en los '
            'centros docentes sostenidos con fondos públicos y se regula el derecho de las familias a participar en el '
            'proceso educativo de sus hijos e hijas.',
            'Orden de 29 de marzo de 2021, por la que se establecen los marcos de la Competencia Digital en el sistema '
            'educativo no universitario de la Comunidad Autónoma de Andalucía.',
            'Instrucciones de 8 de marzo de 2017, de la Dirección General de Participación y Equidad, por las que se '
            'actualiza el protocolo de detección, identificación del alumnado con necesidades específicas de apoyo '
            'educativo y organización de la respuesta educativa.',
            'Instrucciones de 21 de junio de 2023, de la Viceconsejería de Desarrollo Educativo y Formación '
            'Profesional, sobre el tratamiento de la lectura para el despliegue de la competencia en comunicación '
            'lingüística en Educación Primaria y Educación Secundaria Obligatoria.',
            'Instrucciones de 18 de junio de 2024, de la Viceconsejería de Desarrollo Educativo y Formación '
            'Profesional, sobre las medidas para el fomento del razonamiento matemático a través del planteamiento y '
            'resolución de retos y problemas en Educación Infantil, Educación Primaria y Educación Secundaria '
            'Obligatoria.',
            'Instrucciones de 10 de septiembre de 2025, de la Dirección General de Innovación y Formación del '
            'Profesorado, sobre la organización y funcionamiento de las bibliotecas escolares. § Sustituyen a las de '
            '24 de julio de 2013',
            'Instrucción de 9 de septiembre de 2026, de la Viceconsejería de Educación, para la celebración de '
            'efemérides durante el curso 2026-2027 en los centros docentes no universitarios de la Comunidad Autónoma '
            'andaluza.',
            RESOLUCION + '.',
            'Resoluciones de 11 de junio de 2026, de la Dirección General de Ordenación y Evaluación Educativa, por '
            'las que se establecen las convocatorias para la selección de centros participantes del Programa de '
            'Cooperación Territorial de Refuerzo de la Competencia Matemática y del Programa de Cooperación '
            'Territorial de Refuerzo de la Competencia Lectora, curso 2026-2027.',
        ]),
    ],
}

# ================================================================================================= 1. INTRODUCCIÓN
PREGUNTAS_LENGUA = [
    '«Si el lenguaje viste las ideas, ¿qué ocurre cuando ese vestido no le sirve a todo el mundo?» § Tema 14',
    '«Y, como todo vestido, ¿no debería ajustarse a cada ocasión?» § Tema 15',
    '«Y si leer es la mejor manera de aprender a vestir las ideas, ¿cómo conseguir que un niño o una niña elija un '
    'libro en su tiempo libre, frente a las pantallas?» § Tema 16',
    '«Si hablar es tan natural, ¿por qué un niño o una niña llega a creer que su forma de hablar es incorrecta?» '
    '§ Tema 17',
    '«Si aprender es cuestión de relaciones, ¿puede un solo docente mejorar la lectura de todo su grupo?» § Tema 18',
]

PRINCIPIOS_FINES = [
    '**Inclusión.** Artículo 1.b) «La equidad, que garantice la igualdad de oportunidades para el pleno desarrollo '
    'de la personalidad a través de la educación, la inclusión educativa, la igualdad de derechos y oportunidades…».',
    '**Diversidad.** Artículo 1.e) «La flexibilidad para adecuar la educación a la diversidad de aptitudes, '
    'intereses, expectativas y necesidades del alumnado, así como a los cambios que experimentan el alumnado y la '
    'sociedad».',
    '**Familias.** Artículo 1.h bis) «El reconocimiento del papel que corresponde a los padres, madres y tutores '
    'legales como primeros responsables de la educación de sus hijos».',
    '**Convivencia y acoso.** Artículo 1.k) «La educación para la convivencia, el respeto, la prevención de '
    'conflictos y la resolución pacífica de los mismos, así como para la no violencia en todos los ámbitos de la vida '
    'personal, familiar y social, y en especial en el del acoso escolar y ciberacoso…».',
    '**Sostenibilidad.** Artículo 1.r) «La educación para la transición ecológica con criterios de justicia social '
    'como contribución a la sostenibilidad ambiental, social y económica».',
    '**Autonomía y creatividad.** Artículo 2.1.f) «El desarrollo de la capacidad de los alumnos para regular su '
    'propio aprendizaje, confiar en sus aptitudes y conocimientos, así como para desarrollar la creatividad, la '
    'iniciativa personal y el espíritu emprendedor».',
    '**Interculturalidad.** Artículo 2.1.g) «La formación en el respeto y reconocimiento de la pluralidad lingüística '
    'y cultural de España y de la interculturalidad como un elemento enriquecedor de la sociedad».',
    '**Digital.** Artículo 2.1.l) «La capacitación para garantizar la plena inserción del alumnado en la sociedad '
    'digital y el aprendizaje de un uso seguro de los medios digitales…».',
]

OBJETIVOS_LOE = [
    '**Convivencia y ciudadanía.** a) «Conocer y apreciar los valores y las normas de convivencia, aprender a obrar '
    'de acuerdo con ellas de forma empática, prepararse para el ejercicio activo de la ciudadanía y respetar los '
    'derechos humanos, así como el pluralismo propio de una sociedad democrática».',
    '**Trabajo en equipo.** b) «Desarrollar hábitos de trabajo individual y de equipo, de esfuerzo y de '
    'responsabilidad en el estudio, así como actitudes de confianza en sí mismo, sentido crítico, iniciativa '
    'personal, curiosidad, interés y creatividad en el aprendizaje, y espíritu emprendedor».',
    '**Conflictos.** c) «Adquirir habilidades para la resolución pacífica de conflictos y la prevención de la '
    'violencia, que les permitan desenvolverse con autonomía en el ámbito escolar y familiar, así como en los grupos '
    'sociales con los que se relacionan».',
    '**Igualdad e interculturalidad.** d) «Conocer, comprender y respetar las diferentes culturas y las diferencias '
    'entre las personas, la igualdad de derechos y oportunidades de hombres y mujeres y la no discriminación de '
    'personas por motivos de etnia, orientación o identidad sexual, religión o creencias, discapacidad u otras '
    'condiciones».',
    '**Lengua extranjera.** f) «Adquirir en, al menos, una lengua extranjera la competencia comunicativa básica que '
    'les permita expresar y comprender mensajes sencillos y desenvolverse en situaciones cotidianas».',
    '**Salud y deporte.** k) «Valorar la higiene y la salud, aceptar el propio cuerpo y el de los otros, respetar '
    'las diferencias y utilizar la educación física, el deporte y la alimentación como medios para favorecer el '
    'desarrollo personal y social».',
    '**Animales.** l) «Conocer y valorar los animales más próximos al ser humano y adoptar modos de comportamiento '
    'que favorezcan la empatía y su cuidado».',
    '**Emociones y coeducación.** m) «Desarrollar sus capacidades afectivas en todos los ámbitos de la personalidad y '
    'en sus relaciones con los demás, así como una actitud contraria a la violencia, a los prejuicios de cualquier '
    'tipo y a los estereotipos sexistas».',
    '**Educación vial.** n) «Desarrollar hábitos cotidianos de movilidad activa autónoma saludable, fomentando la '
    'educación vial y actitudes de respeto que incidan en la prevención de los accidentes de tráfico».',
]

INTRO = {
    'titulo': '1. Introducción y justificación',
    'epigrafe': '1. INTRODUCCIÓN Y JUSTIFICACIÓN',
    'reglas': [
        'Una frase célebre de tus temas y un solo autor del tema, de 2018 en adelante. Nunca dos frases ni dos '
        'autores.',
        'Junto a la frase, un dato si lo hay; después, la pregunta retórica, que retoma la imagen de la frase.',
        'El párrafo de la Ley Orgánica de Educación va aquí, y nunca en el marco normativo.',
        'La fecha y la efeméride, aquí, muy breves, y otra vez en el 4.2.',
        'Las frases y los datos se reciclan de un supuesto a otro: se estudian una vez y sirven para todo el bloque.',
    ],
    'cuerpo': [
        ('plantilla', 'Párrafo 1 · Frase, dato y pregunta',
         '«[1|Frase célebre de tus temas]», escribió [su autor]. [Glosa de la frase en una línea]. Esta idea cobra hoy '
         'especial relevancia, pues [2|dato]. [3|Pregunta retórica que retoma la imagen de la frase] [El problema del '
         'aula, en una frase].'),
        ('bloques', [
            ('general', [
                ('h', 1, 'Frase y su glosa'),
                ('1', '«La infancia tiene maneras de ver, de pensar y de sentir que le son propias; nada hay menos '
                      'sensato que querer sustituirlas por las nuestras», escribió Jean-Jacques Rousseau. Glosa: '
                      '«Rousseau reivindicaba así la infancia como etapa con entidad propia». § Tema 1'),
                ('C', '«Ningún viento es favorable para quien no sabe a qué puerto se dirige», escribió Séneca. Glosa: '
                      '«Del mismo modo que un barco sin destino no aprovecha ningún viento, la escuela necesita '
                      'orientar su labor hacia una meta clara». § Tema 2'),
                ('C', '«Damos forma a nuestras herramientas y, después, ellas nos dan forma a nosotros», escribió '
                      'John Culkin. Glosa: «Hoy esa herramienta es la inteligencia artificial, que ha irrumpido en la '
                      'sociedad y cambia la forma de percibir la realidad». § Tema 6'),
                ('C', '«La educación no es preparación para la vida; la educación es la vida en sí misma», como '
                      'defendía John Dewey. Glosa: «Dewey entendía la educación como un proceso de vida y no como una '
                      'preparación para la vida futura». § Manual educativo'),
                ('D', '«Diferentes caminos conducen a veces al mismo castillo». George R. R. Martin, Juego de tronos '
                      '(1996). § Supuestos de atención a la diversidad (libreta mágica); baja idoneidad académica'),
                ('h', 2, 'Dato'),
                ('1', '«La UNESCO (2024) comprobó que los grandes modelos de lenguaje asocian a las mujeres con el '
                      'hogar y la familia, y a los hombres con los negocios y la carrera profesional». § Tema 6, '
                      'después de la pregunta'),
                ('C', '«La Defensoría de la Infancia y la Adolescencia de Andalucía dedicó un informe especial a la '
                      'atención educativa en los colegios públicos rurales (2022), que subraya sus retos y '
                      'oportunidades». § Escuela rural, sin cifras del informe (libreta mágica)'),
                ('C', 'Según los datos provisionales del Instituto Nacional de Estadística (INE), en 2025 se '
                      'registraron 3808 suicidios en España. En 2024, con 3846 según el dato provisional, el suicidio '
                      'fue la segunda causa de muerte externa, tras las caídas accidentales. Según la Junta '
                      'Internacional de Fiscalización de Estupefacientes (JIFE), España es el primer país del mundo en '
                      'consumo de benzodiacepinas, con unas 110 dosis diarias por cada 1000 habitantes (datos de '
                      '2021). § Educación emocional (manual)'),
                ('h', 3, 'Pregunta retórica'),
                ('1', 'Las de tus supuestos, cada una con su frase:', [
                    '«¿Juega hoy la infancia como jugaban sus abuelos?» § Tema 1',
                    '«¿Puede un juego en el que nadie pierde acercar a esa meta?» § Tema 2',
                    '«Sin embargo, ¿qué realidad devuelve?» § Tema 6, antes del dato de la UNESCO',
                ]),
            ]),
            ('lengua', [
                ('h', 1, 'Frase y su glosa'),
                ('1', '«El lenguaje es el vestido del pensamiento», escribió Samuel Johnson. Glosa: «Como expresó este '
                      'escritor, las ideas solo alcanzan su fuerza cuando encuentran las palabras adecuadas». '
                      '§ Temas 14, 15 y 16'),
                ('C', '«Las personas saben hablar más o menos en el mismo sentido en que las arañas saben tejer sus '
                      'telas», escribió Steven Pinker. Glosa: «Con esta comparación de El instinto del lenguaje, '
                      'Pinker subraya que la especie humana está preparada biológicamente para el lenguaje». § Tema 17'),
                ('C', '«Ningún aprendizaje significativo puede ocurrir sin una relación significativa», escribió James '
                      'P. Comer. Glosa: «Como sostiene este psiquiatra infantil, la relación entre docente y estudiante '
                      'es la base del aprendizaje». § Tema 18; también tutoría, familias y comunidades de aprendizaje'),
                ('D', '«Solo donde hay lenguaje hay mundo». Martin Heidegger, Hölderlin y la esencia de la poesía '
                      '(1936). § Lengua oral (libreta mágica)'),
                ('h', 2, 'Dato'),
                ('1', '«en PIRLS 2021 España obtuvo 521 puntos en comprensión lectora en cuarto de Primaria, por debajo '
                      'de la Unión Europea (528) y de la OCDE (533), y Andalucía, 523». § Temas 14 a 18 y cualquier '
                      'propuesta con lectura'),
                ('C', 'PISA 2025: Andalucía, 441 puntos en lectura, frente a 451 en España (OCDE, 2026). § Programación; '
                      'PISA mide a estudiantes de quince años'),
                ('h', 3, 'Pregunta retórica'),
                ('1', 'Las de tus supuestos, cada una con su frase:', PREGUNTAS_LENGUA),
                ('C', '«¿Es posible aprender ciencias, historia o matemáticas sin comprender lo que se lee?» § Lectura '
                      '(libreta mágica)'),
            ]),
            ('mates', [
                ('h', 2, 'Dato'),
                ('1', 'PISA 2025: Andalucía, 442 puntos en matemáticas, frente a 457 en España (OCDE, 2026). '
                      '§ Programación'),
                ('C', 'PISA 2022: España, 473 puntos en matemáticas, frente a 472 de promedio de la OCDE: no estaba por '
                      'debajo de la media. § Libreta mágica'),
                ('h', 3, 'Pregunta retórica'),
                ('1', '«¿Cómo esperar que el alumnado resuelva problemas si no comprende sus enunciados?» '
                      '§ Resolución de problemas (libreta mágica)'),
                ('C', '«¿Se aprenden las matemáticas sin descubrir para qué sirven en la vida real?» § Libreta mágica'),
                ('C', '«¿Qué ocurriría si, en lugar de memorizar procedimientos, se enseñara a pensar '
                      'matemáticamente?» § Libreta mágica'),
            ]),
            ('como', [
                ('h', 2, 'Dato'),
                ('1', 'PISA 2022: España, 485 puntos en ciencias, igual que el promedio de la OCDE (485). § Libreta '
                      'mágica; PISA mide a estudiantes de quince años'),
                ('h', 3, 'Pregunta retórica'),
                ('1', '«¿Cómo esperar que las nuevas generaciones protejan el planeta si no aprenden a valorarlo?» '
                      '§ Ciencias y medio ambiente (libreta mágica)'),
                ('C', '«¿Por qué se empañan los cristales? ¿Por qué cambia la sombra según la altura del sol?» '
                      '§ Ciencias (libreta mágica)'),
                ('C', '«¿Qué sabe el alumnado del patrimonio que pisa cada día de camino al colegio?» § Patrimonio '
                      'andaluz (libreta mágica)'),
            ]),
            ('artistica', [
                ('h', 1, 'Frase y su glosa'),
                ('1', '«El arte no reproduce lo visible, sino que hace visible», escribió Paul Klee. Glosa: '
                      '«Conectando con la idea de Klee, el área de Educación Artística va más allá de reproducir la '
                      'realidad, enseñando al alumnado a interpretar su entorno y expresar aquello que no se percibe a '
                      'simple vista». § Tema 12'),
                ('C', '«Las artes enseñan a la infancia que los problemas pueden tener más de una solución y que las '
                      'preguntas pueden tener más de una respuesta», como señalaba Elliot Eisner. § Tema 12, '
                      'conclusión'),
            ]),
        ]),
        ('plantilla', 'Párrafo 2 · Autor del tema y Ley Orgánica de Educación (una sola plantilla para todos los '
                      'bloques)',
         'En este sentido, [4|autor del tema (año)] reivindica [idea del autor]. Este planteamiento tiene respaldo '
         'normativo en el ámbito estatal en la ' + LOE + ', que [5|recoge entre sus fines, sus principios o los '
         'objetivos de la etapa] [lo que respalda la idea] (artículo [n.º]).'),
        ('hueco', 4, 'Autor del tema (de 2018 en adelante) y su idea'),
        ('bloques', [
            ('general', [
                ('1', 'Papalia y Martorell (2021): el desarrollo físico, cognitivo y psicosocial avanza de forma '
                      'interrelacionada. § Tema 1'),
                ('1', 'López (2020): el currículo como elemento clave, con un enfoque competencial que prima movilizar '
                      'los conocimientos sobre acumularlos. § Tema 2'),
                ('1', 'Gómez (2026): el profesorado debe cuestionar, comprender e integrar la inteligencia artificial, '
                      'para enseñar a usarla de forma adecuada y crítica. § Tema 6'),
            ]),
            ('lengua', [
                ('1', 'Cassany et al. (2019): el área de Lengua Castellana y Literatura va más allá de leer y escribir, '
                      'pues permite interpretar el mundo y sienta las bases del aprendizaje permanente. § Temas 14, '
                      '15, 16 y 18'),
                ('1', 'Cassany et al. (2019), en la oralidad: «Precisamente porque hablar parece natural, advierten '
                      'Cassany et al. (2019), la escuela suele dar por supuesto que el alumnado ya sabe escuchar y '
                      'hablar». § Tema 17'),
            ]),
            ('mates', [
                ('1', 'Alsina (2019): de lo concreto a lo abstracto; matemáticas para problemas reales, en la línea '
                      'del método común de las Instrucciones de 18 de junio de 2024. § Libreta mágica'),
            ]),
            ('como', [
                ('1', 'Laspra (2018): la alfabetización científica como competencia ciudadana. § Libreta mágica'),
                ('C', 'Vílchez (2021): el trabajo en equipo, la creatividad y la perseverancia en el aprendizaje '
                      'científico. § Libreta mágica'),
            ]),
            ('artistica', [
                ('1', 'Blanco y Cidrás (2022): el dibujo como un lenguaje espontáneo al ser humano, mediante el cual '
                      'el alumnado puede jugar, crear y compartir su mirada sobre el mundo. § Tema 12'),
                ('C', 'Jové (2025): proyectos de indagación que despierten la curiosidad y favorezcan el aprendizaje '
                      'mediante prácticas artísticas contemporáneas. § Tema 12'),
                ('C', 'Nomen (2019): el arte para estimular el pensamiento. § Libreta mágica'),
            ]),
        ]),
        ('hueco', 5, 'Fin, principio u objetivo de la Ley Orgánica de Educación'),
        ('bloques', [
            ('general', [
                ('1', 'Los de tus supuestos:', [
                    '**Desarrollo.** recoge entre sus fines el pleno desarrollo de la personalidad y de las '
                    'capacidades del alumnado (artículo 2.1.a) § Tema 1; en el ámbito autonómico se añade la Ley '
                    '17/2007, de 10 de diciembre, de Educación de Andalucía (LEA), artículo 4.1.a',
                    '**Convivencia.** recoge entre sus fines la prevención de conflictos y su resolución pacífica '
                    '(artículo 2.1.c) § Tema 2',
                    '**Digital e igualdad.** recoge entre sus fines la plena inserción del alumnado en la sociedad '
                    'digital (artículo 2.1.l) y, entre sus principios, la igualdad efectiva entre hombres y mujeres '
                    '(artículo 1.l) § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('1', 'fija como finalidad de la Educación Primaria facilitar, entre otros, los aprendizajes de '
                      'expresión y comprensión oral, la lectura y la escritura (artículo 16.2) § Temas 14, 15, 16 y 17'),
                ('C', 'recoge que la comprensión lectora y la expresión oral y escrita se trabajan en todas las áreas '
                      '(artículo 19.2) § Es el mismo enunciado que el artículo 6.3 del Real Decreto 157/2022'),
                ('C', 'recoge entre las funciones del profesorado «la tutoría de los alumnos, la dirección y la '
                      'orientación de su aprendizaje y el apoyo en su proceso educativo, en colaboración con las '
                      'familias» (artículo 91.1) § Tema 18'),
                ('C', 'recoge entre los objetivos de la etapa «conocer y utilizar de manera apropiada la lengua '
                      'castellana y, si la hubiere, la lengua cooficial de la Comunidad Autónoma y desarrollar hábitos '
                      'de lectura» (artículo 17.e)'),
            ]),
            ('mates', [
                ('1', 'fija como finalidad de la Educación Primaria facilitar, entre otros, los aprendizajes del '
                      'cálculo (artículo 16.2) § Libreta mágica'),
                ('C', 'recoge entre los objetivos de la etapa «desarrollar las competencias matemáticas básicas e '
                      'iniciarse en la resolución de problemas que requieran la realización de operaciones elementales '
                      'de cálculo, conocimientos geométricos y estimaciones, así como ser capaces de aplicarlos a las '
                      'situaciones de su vida cotidiana» (artículo 17.g)'),
            ]),
            ('como', [
                ('1', 'recoge entre los objetivos de la etapa «conocer los aspectos fundamentales de las Ciencias de '
                      'la Naturaleza, las Ciencias Sociales, la Geografía, la Historia y la Cultura» (artículo 17.h)'),
                ('C', 'recoge entre los objetivos de la etapa «desarrollar las competencias tecnológicas básicas e '
                      'iniciarse en su utilización, para el aprendizaje, desarrollando un espíritu crítico ante su '
                      'funcionamiento y los mensajes que reciben y elaboran» (artículo 17.i) § Tecnología y robótica'),
            ]),
            ('artistica', [
                ('1', 'fija como finalidad de la Educación Primaria facilitar, entre otros, los aprendizajes del '
                      'sentido artístico, la creatividad y la afectividad (artículo 16.2) § Tema 12'),
                ('C', 'recoge entre los objetivos de la etapa «utilizar diferentes representaciones y expresiones '
                      'artísticas e iniciarse en la construcción de propuestas visuales y audiovisuales» (artículo '
                      '17.j)'),
            ]),
            ('otras', [
                ('1', 'Principios (artículo 1) y fines (artículo 2.1), literales: «recoge entre sus principios…» o '
                      '«entre los fines del sistema educativo…»:', PRINCIPIOS_FINES),
                ('C', 'Objetivos de la etapa (artículo 17), literales: «recoge entre los objetivos de la etapa…»:',
                 OBJETIVOS_LOE),
                ('D', 'La finalidad de la etapa (artículo 16.2): «La finalidad de la Educación Primaria es facilitar a '
                      'los alumnos y alumnas los aprendizajes de la expresión y comprensión oral, la lectura, la '
                      'escritura, el cálculo, la adquisición de nociones básicas de la cultura, y el hábito de '
                      'convivencia así como los de estudio y trabajo, el sentido artístico, la creatividad y la '
                      'afectividad…».'),
            ]),
        ]),
        ('plantilla', 'Párrafo 3 · La propuesta',
         'Para dar respuesta al supuesto planteado, que solicita [demanda literal resumida], se presenta una '
         'intervención educativa dirigida a un grupo de [curso] de Educación Primaria que, desde [área eje] en conexión '
         'con [otras áreas], se concreta en la situación de aprendizaje «[título]», cuyo producto final es [producto], '
         'que se presentará el [fecha], [efeméride], para [para qué].'),
        ('plantilla', 'Párrafo 4 · Fijo',
         'A tal fin, tras contextualizar la propuesta en su entorno, centro y alumnado y fundamentarla en la normativa '
         'vigente y en autores actuales, se desarrolla la intervención a nivel de centro, mediante la coordinación '
         'docente, y a nivel de aula, mediante la situación de aprendizaje, para cerrar con la conclusión y las '
         'referencias.'),
    ],
}

# ================================================================================================= 2. CONTEXTUALIZACIÓN
PLANES = {
    'cab': ['Tipo', 'Programa', 'Área', 'Dónde sale'],
    'anchos': [3.6, 5.6, 4.0, 3.8],
    'filas': [
        ['A · De oficio: «se determinará de oficio por parte de la propia Consejería»', '★ Educación Inclusiva',
         'Todas las áreas', 'Vale siempre: toda propuesta atiende a la diversidad'],
        ['A', 'Plan de Actuación Digital', 'Todas las áreas (lo digital)', 'Temas 6 y 14; programación'],
        ['A', 'Bibliotecas Escolares', 'Lengua', 'Temas 16 y 18; programación'],
        ['A', 'Bienestar Emocional', 'Bloque general (emociones)', 'Programación'],
        ['A', 'Plan de Igualdad de Género en Educación de Andalucía', 'Bloque general (igualdad)',
         'Tema 6; programación'],
        ['A', 'Escuela Código 4.0', 'Matemáticas y Conocimiento del Medio (robótica)', 'Programación'],
        ['A', 'Educación Inclusiva + y Plan de Apertura de Centros Docentes', 'Todas las áreas; aula matinal y '
         'comedor', 'Programación'],
        ['B · «requerirá la previa solicitud»: del 1 al 30 de septiembre de 2026, con acta del Claustro y del '
         'Consejo Escolar', '★ Hábitos de Vida Saludable', 'Educación Física y Conocimiento del Medio (salud)',
         'Tema 1; programación'],
        ['B', '★ Comunica', 'Lengua', 'Temas 15 y 17; programación'],
        ['B', 'STEM', 'Matemáticas y Conocimiento del Medio', 'Programación'],
        ['B', 'Vivir y Sentir el Patrimonio', 'Conocimiento del Medio y Educación Artística', 'Programación'],
        ['B', 'Aldea', 'Conocimiento del Medio (medio ambiente)', 'Tema 15'],
        ['B', 'Red Andaluza «Escuela Espacio de Paz»', 'Bloque general (convivencia)',
         'Su plazo: del 15 de junio al 30 de septiembre'],
        ['B', 'ConRed, ADA, aulaDjaque, Programas Culturales, Emprendimiento Educativo y Fénix Andalucía', '—', '—'],
        ['C · «sujeta a lo dispuesto en la correspondiente convocatoria»: solo si el enunciado dice que el centro ya '
         'participa', 'Red de Radios Escolares de Andalucía', 'Lengua (siempre con Comunica)', 'Programación'],
        ['C', 'Comunidades de Aprendizaje', 'Bloque general y Lengua', 'Tema 18'],
        ['C', 'Red Andaluza de Ecoescuelas y Proyecto Aulas Verdes Abiertas', 'Conocimiento del Medio', '—'],
        ['C', 'Red de Escuelas Promotoras de Salud de Andalucía, Programa Escolar de Consumo de Fruta, Hortalizas y '
         'Leche y Más Deporte', 'Educación Física y Conocimiento del Medio (salud)', '—'],
        ['C', 'Torneo de Debate', 'Lengua (oratoria)', '—'],
        ['C', 'Investiga y Descubre y PROA Andalucía', '—', '—'],
    ],
}
PLANES['fondo_celda'] = {}
for _j, _f in enumerate(PLANES['filas']):
    _t = _f[0][0]
    PLANES['fondo_celda'][(_j, 0)] = {'A': 'EDEDED', 'B': 'F7F7F7', 'C': 'EDEDED'}[_t]
    if len(_f[0]) == 1:
        _f[0] = ''

FORTALEZAS = {
    'cab': ['Bloque y tema', '[5|Fortaleza o interés]', '[6|Debilidad que le corresponde]'],
    'anchos': [3.0, 5.6, 8.4],
    'filas': [
        ['**General** · Tema 1', 'el grupo domina las habilidades motrices básicas',
         'varios estudiantes presentan dificultades de equilibrio y coordinación, y la mitad no alcanza la actividad '
         'física diaria recomendada'],
        ['Tema 2', 'es un grupo participativo y algo competitivo',
         'en los juegos del recreo surgen discusiones por ganar y, en el trabajo en equipo, a menudo una persona '
         'acapara la tarea; además, sus textos instructivos carecen de orden y precisión'],
        ['Tema 6', '—', 'dan por buena cualquier respuesta de internet, apenas citan mujeres al nombrar personajes '
         'históricos y en los equipos ellas suelen escribir y ellos, manejar los dispositivos'],
        ['Programación', 'es un grupo activo, unido y cooperativo',
         'se dispersa en las sesiones largas y algunos temen equivocarse en público'],
        ['**Lengua** · Tema 14', 'decodifica con fluidez',
         'su comprensión se queda a menudo en lo literal, apenas revisa lo que escribe y usa las tabletas más para '
         'consumir contenidos que para crearlos'],
        ['Tema 15', 'lee con soltura textos narrativos',
         'le cuesta interpretar textos discontinuos, como tablas, etiquetas o folletos, y escribe todos sus textos del '
         'mismo modo, sin adaptarlos al destinatario ni a la finalidad'],
        ['Tema 16', 'lee con agrado en clase',
         'casi nadie lo hace en su tiempo libre, y su lectura en voz alta resulta poco expresiva'],
        ['Tema 17', 'es un grupo hablador en las conversaciones informales',
         'en las exposiciones formales abusa de las muletillas, apenas mira al público y varios estudiantes cambian '
         'de acento porque creen que el suyo «está mal»'],
        ['Tema 18', 'es un grupo cohesionado y participativo',
         'su lectura en voz alta es poco fluida y apenas supera la comprensión literal'],
        ['Programación', 'lee con fluidez y comprende lo literal',
         'le cuestan la comprensión inferencial y crítica y la expresión oral'],
        ['**Matemáticas** · Programación', 'domina el cálculo y los algoritmos básicos y razona bien con lo '
         'manipulativo', 'le cuestan los enunciados de los problemas y las tareas de varios pasos'],
    ],
}
FORTALEZAS['fondos'] = ['F3EFFA'] * 4 + ['FDF1F1'] * 6 + ['EEF4FB']

CONTEXTO = {
    'titulo': '2. Contextualización',
    'epigrafe': '2. CONTEXTUALIZACIÓN',
    'reglas': [
        'Se abre siempre con la misma frase de entrada.',
        'Sin rótulos («Entorno.», «Centro.», «Alumnado.»): «En cuanto al entorno…», «Por lo que respecta al '
        'centro…», «Por último…».',
        'La línea general de actuación pedagógica empieza por un sustantivo («el protagonismo…», «el fomento…»); '
        'el objetivo general, en infinitivo («mejorar…», «fomentar…»).',
        'Con los nombres del Decreto 483/2026: «líneas generales de actuación pedagógica y la concreción curricular» '
        'y «objetivos generales destinados a la mejora del rendimiento escolar y de la calidad educativa del centro».',
        'El alumnado, con Papalia y Martorell (2021): etapa de las operaciones concretas.',
        'Necesidades específicas de apoyo educativo: solo categorías reales y nombres de pila inventados (Mario y '
        'Lucía; en el tema 1, intercambiados). Nunca «tímido» ni la etiqueta sola.',
    ],
    'cuerpo': [
        ('plantilla', 'Entrada fija',
         'Toda propuesta parte de la realidad en la que se aplica, por lo que conviene situarla en su contexto.'),
        ('plantilla', 'Entorno',
         'En cuanto al entorno, el centro se ubica en [tipo de localidad] de [provincia o comarca andaluza], con un '
         'nivel socioeconómico y cultural [nivel] y [grado] de participación de las familias, implicadas a través de '
         'la AMPA, y dispone de [1|recursos del entorno], que se aprovecharán en la propuesta.'),
        ('hueco', 1, 'Recursos del entorno (uno o dos, y que después se usen: salida, persona experta o destinatario '
                     'del producto)'),
        ('bloques', [
            ('todos', [
                ('1', 'La biblioteca municipal, que sirve para casi cualquier tema: préstamo de un lote de libros, '
                      'búsqueda de información, club de lectura o lugar para presentar el producto.'),
                ('C', 'Culturales:', ['casa de la cultura o centro cultural, con salas de exposiciones',
                                      'museo local o centro de interpretación',
                                      'archivo municipal, con fotografías y documentos antiguos',
                                      'teatro o auditorio municipal',
                                      'peña flamenca, escuela de música o banda municipal',
                                      'monumentos y yacimientos del municipio']),
                ('C', 'Naturales:', ['parque periurbano, sendero o vía verde', 'espacio natural protegido de la comarca',
                                     'río, arroyo, fuentes o lavaderos', 'huertos urbanos o granja escuela',
                                     'aula de la naturaleza']),
                ('C', 'Sociales y asociativos:', [
                    'residencia de mayores o centro de día', 'asociación de vecinos y centro cívico',
                    'asociaciones culturales, de mujeres o de personas con discapacidad',
                    'organizaciones solidarias, como Cruz Roja o el banco de alimentos',
                    'Consejo Local de Infancia y Adolescencia, órgano de participación infantil']),
                ('C', 'Instituciones y servicios públicos:', [
                    'ayuntamiento y sus concejalías (Medio Ambiente, Cultura, Juventud)', 'centro de salud',
                    'Policía Local, para la educación vial', 'bomberos, Protección Civil o el INFOCA',
                    'punto limpio, depuradora o empresa municipal de aguas', 'oficina de turismo']),
                ('C', 'Económicos:', ['plaza de abastos o mercado', 'comercios y talleres de oficios tradicionales',
                                      'cooperativa agrícola, almazara o bodega',
                                      'empresas locales que reciben o patrocinan el producto']),
                ('C', 'Deportivos: polideportivo, pistas y piscina municipal.'),
                ('D', 'Medios de comunicación locales, como la radio o el periódico digital del pueblo, para difundir '
                      'el producto.'),
                ('D', 'El entorno como corpus: «El entorno del centro ofrece un corpus de textos sociales (carteles, '
                      'avisos, menús, normas, publicidad) que se convierte en material de la propuesta». § Rafa; para '
                      'supuestos de lectura y escritura'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    '«Muchos abuelos y abuelas recogen a diario a sus nietos y nietas a la salida del colegio». '
                    '§ Tema 1',
                    '«El municipio cuenta con una biblioteca municipal». § Tema 2',
                    '«…implicadas a través de la AMPA, si bien a muchas les cuesta supervisar el uso de internet en '
                    'casa. El pueblo guarda la memoria de las recoveras, mujeres que compraban y revendían huevos y '
                    'aves de corral, a las que recuerda una escultura». § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    '«…implicadas a través de la AMPA, muchas de ellas como voluntariado en el aula». § Tema 14',
                    '«…implicadas a través de la AMPA, que propuso dar una segunda vida a los juguetes y libros que ya '
                    'no se usan en casa». § Tema 15',
                    '«El municipio cuenta con una biblioteca municipal, aliada de la propuesta». § Tema 16',
                    '«Muchos abuelos y abuelas conservan palabras, expresiones y refranes que el alumnado apenas '
                    'conoce». § Tema 17',
                    '«…en un barrio de Sevilla, con un nivel socioeconómico y cultural medio-bajo. Desde que el colegio '
                    'es Comunidad de Aprendizaje, la participación de las familias y del barrio como voluntariado es '
                    'alta. El barrio cuenta con una biblioteca municipal». § Tema 18',
                ]),
            ]),
        ]),
        ('plantilla', 'Centro',
         'Por lo que respecta al centro, se trata de un colegio de educación infantil y primaria de [n.º] líneas cuyo '
         'proyecto educativo recoge, entre sus líneas generales de actuación pedagógica y la concreción curricular, '
         '[2|línea, empezando por un sustantivo] y, entre sus objetivos generales destinados a la mejora del '
         'rendimiento escolar y de la calidad educativa del centro, [3|objetivo, en infinitivo], fijado a raíz de la '
         'última memoria de autoevaluación. Participa en [4|plan o programa].'),
        ('hueco', 2, 'Línea general de actuación pedagógica y la concreción curricular, empezando por un sustantivo'),
        ('bloques', [
            ('todos', [
                ('1', 'Las cinco de la programación:', [
                    'el protagonismo del alumnado en su aprendizaje mediante metodologías activas que potencien la '
                    'colaboración',
                    'la flexibilidad de la respuesta educativa para adaptarla a la diversidad de aptitudes, intereses '
                    'y necesidades del alumnado',
                    'el impulso del pensamiento crítico a través de la búsqueda y el análisis de fuentes para resolver '
                    'problemáticas y comunicar hallazgos',
                    'el fomento de la competencia digital del alumnado mediante el uso crítico y responsable de las '
                    'herramientas y recursos tecnológicos del aula',
                    'un itinerario lector y oral común en los tres ciclos, con preguntas de inferencia en cada lectura '
                    'y una producción oral por trimestre, que va de contar y recitar en el primer ciclo a dramatizar y '
                    'entrevistar en el segundo y a exponer, debatir y hacer radio en el tercero',
                ]),
            ]),
            ('general', [
                ('C', 'la promoción de hábitos de vida saludable y de la actividad física diaria § Tema 1'),
                ('C', 'el desarrollo del aprendizaje cooperativo en todas las áreas § Tema 2'),
                ('C', 'el fomento del uso crítico y responsable de las herramientas tecnológicas § Tema 6'),
            ]),
            ('lengua', [
                ('C', 'la implantación de actuaciones educativas de éxito con la participación de las familias '
                      '§ Tema 14'),
                ('C', 'la enseñanza de la lengua a partir de situaciones comunicativas reales § Tema 15'),
                ('C', 'el desarrollo del hábito lector diario y la mejora de la capacidad comunicativa § Temas 16 y 18'),
                ('C', 'el impulso de la expresión oral y del debate en todas las áreas § Tema 17'),
            ]),
            ('mates', [
                ('C', 'la promoción de la resolución de problemas con material visual y manipulativo § Tu libreta y la '
                      'de Rafa'),
            ]),
            ('como', [
                ('C', 'el compromiso del alumnado con el cuidado del medio ambiente § Tu libreta y la de Rafa'),
                ('C', 'el acercamiento del alumnado al conocimiento de la cultura andaluza § Tu libreta y la de Rafa'),
            ]),
        ]),
        ('hueco', 3, 'Objetivo general destinado a la mejora del rendimiento escolar y de la calidad educativa del '
                     'centro, en infinitivo'),
        ('bloques', [
            ('todos', [
                ('1', 'Los tres de la programación:', [
                    'fomentar la conexión de los contenidos curriculares con problemáticas reales de El Viso del '
                    'Alcor, de modo que cada grupo de las dos líneas desarrolle al menos un proyecto de '
                    'aprendizaje-servicio por trimestre',
                    'desarrollar la competencia socioemocional del alumnado mediante una asamblea semanal de emociones '
                    'en cada grupo y un sociograma en el primer y el segundo trimestre que permita comprobar la mejora '
                    'de la convivencia',
                    'mejorar la comprensión inferencial y la resolución de problemas, que la evaluación de diagnóstico '
                    'de cuarto y la matriz DAFO de cada grupo señalan como debilidades, y comprobar su progreso con una '
                    'prueba común trimestral en las dos líneas',
                ]),
            ]),
            ('general', [
                ('C', 'aumentar la participación de las familias en la vida del centro § Tema 1'),
                ('C', 'elevar la expresión escrita del grupo-clase § Tema 6'),
                ('C', 'lograr un buen clima escolar que favorezca el trabajo y el esfuerzo, en el que el diálogo sea '
                      'frecuente para prevenir y solucionar los posibles conflictos § Tu libreta'),
                ('C', 'conectar los contenidos con contextos reales del entorno para mejorar el rendimiento en las '
                      'áreas instrumentales § Tu libreta'),
            ]),
            ('lengua', [
                ('C', 'mejorar la comprensión lectora más allá del nivel literal § Tema 14'),
                ('C', 'mejorar la comprensión lectora inferencial mediante el tiempo diario de lectura planificada y '
                      'comprobar su progreso con una prueba común trimestral'),
                ('C', 'elevar la expresión escrita del alumnado, fomentando la coherencia y la corrección ortográfica de '
                      'los textos producidos § Tu libreta'),
                ('C', 'reducir las carencias en la expresión lectora a través de un plan lector basado en las '
                      'Instrucciones de 21 de junio de 2023 § Tu libreta'),
            ]),
            ('mates', [
                ('C', 'mejorar la resolución de problemas mediante un modelo común de pasos en todos los ciclos y '
                      'comprobar su progreso con una prueba común trimestral'),
                ('C', 'mejorar la agilidad en el cálculo mental mediante retos breves diarios y comprobar su progreso '
                      'con una prueba común al final de cada trimestre § Programación'),
            ]),
        ]),
        ('hueco', 4, 'Plan o programa, según la ' + RESOLUCION),
        ('tabla', PLANES),
        ('plantilla', 'Alumnado',
         'Por último, el grupo de [curso] lo forman [n.º] estudiantes que, según Papalia y Martorell (2021), se '
         'encuentran en la etapa de las operaciones concretas y empiezan a acercarse a la abstracción. La evaluación '
         'inicial reveló que [5|fortaleza o interés del grupo], si bien [6|debilidad ligada a esa fortaleza]. Según su '
         'informe de evaluación psicopedagógica, presentan necesidades específicas de apoyo educativo (en adelante, '
         'NEAE) [7|los dos perfiles]. Su respuesta educativa se concreta en el apartado 4.2.4.'),
        ('tabla', dict(FORTALEZAS, titulo='Fortalezas y debilidades que se corresponden')),
        ('bloques', [
            ('todos', [
                ('p', 'Otros intereses del grupo, para la fortaleza:', [
                    'curiosidad e interés por el tema del supuesto',
                    'buena expresión oral y ganas de participar en los debates',
                    'gusto por el trabajo manipulativo y en equipo',
                    'interés por la tecnología, los videojuegos y la programación',
                    'sensibilidad ante los problemas ambientales y el cuidado de los animales',
                    'gusto por la música, el baile y el flamenco',
                    'espíritu solidario, que muestra en las campañas del centro',
                    'creatividad plástica y gusto por el dibujo',
                    'afición a las sagas, los cómics y los misterios',
                ]),
                ('p', 'Cohesión según el sociograma:', [
                    'el grupo está cohesionado y cuenta con líderes positivos',
                    'se aprecian dos subgrupos que apenas se relacionan',
                    'un alumno o una alumna apenas recibe elecciones',
                    'el clima es favorable, si bien con interrupciones en los debates',
                    'el alumnado de incorporación reciente aún no tiene vínculos en el grupo',
                    'las elecciones apenas se cruzan entre alumnos y alumnas',
                ]),
            ]),
        ]),
        ('hueco', 7, 'Los perfiles de necesidades específicas de apoyo educativo (categorías reales y nombres '
                     'inventados)'),
        ('bloques', [
            ('todos', [
                ('1', '«Mario, con dificultades de aprendizaje por dislexia, que destaca por su expresividad oral, y '
                      'Lucía, con necesidades educativas especiales por trastorno por déficit de atención e '
                      'hiperactividad (en adelante, TDAH), muy creativa». § Todos tus supuestos menos el del tema 1'),
                ('1', 'En el tema 1, intercambiados: «Mario, con necesidades educativas especiales por trastorno por '
                      'déficit de atención e hiperactividad (en adelante, TDAH), muy creativo, y Lucía, con '
                      'dificultades de aprendizaje por dislexia, que destaca por su expresividad oral».'),
                ('C', 'Otros perfiles que funcionan bien, con su categoría, su necesidad y su fortaleza:', [
                    'una alumna con hipoacusia bilateral moderada (necesidades educativas especiales), que necesita '
                    'apoyos visuales, consignas escritas y la lectura labial, y que destaca por su capacidad de '
                    'observación § Programación',
                    'un alumno con capacidad intelectual límite (dificultades de aprendizaje), que necesita pasos '
                    'cortos y secuenciados, pictogramas y más tiempo, y que destaca por su constancia § Programación',
                    'un alumno con trastorno del espectro autista, que necesita agenda visual, anticipación y un '
                    'espacio de calma, y que destaca por su rigor en las tareas que le interesan',
                    'un alumno con dificultad en el cálculo (discalculia), que necesita material manipulativo y una '
                    'plantilla de resolución, y que destaca por su razonamiento oral',
                    'una alumna con altas capacidades intelectuales, que necesita retos de mayor complejidad y un '
                    'programa de profundización, y que destaca por su curiosidad',
                    'un alumno de incorporación tardía con desconocimiento del español, que necesita apoyo visual y un '
                    'alumno tutor, y que aporta su lengua y su cultura al grupo',
                    'una alumna con discapacidad motora, que necesita accesibilidad en los espacios y en las salidas y '
                    'herramientas como el dictado por voz, y que destaca por su liderazgo',
                    'un alumno con baja visión, que necesita materiales ampliados, un puesto fijo y buena iluminación, '
                    'y que destaca por su escucha',
                    'un alumno con disfemia, que necesita tiempo para expresarse y exponer primero en pequeño grupo, y '
                    'que destaca por la calidad de sus ideas',
                    'alumnado en situación o riesgo de vulnerabilidad socioeducativa, que necesita los materiales en '
                    'el aula y tiempo de tarea en el centro § Manual',
                ]),
                ('D', 'El grupo en tres perfiles: «Según la evaluación inicial, el grupo presenta tres perfiles de '
                      'desempeño en [competencia]: [n.º] estudiantes con un dominio [nivel], [n.º] en proceso y [n.º] '
                      'que requieren apoyo, entre ellos [perfil]». § Rafa'),
            ]),
        ]),
    ],
}

# ================================================================================================= 3. MARCO
RETOS = [
    '**Medio ambiente y maltrato animal.** «Desarrollar una actitud responsable a partir de la toma de conciencia de '
    'la degradación del medioambiente y del maltrato animal basada en el conocimiento de las causas que los provocan, '
    'agravan o mejoran, desde una visión sistémica, tanto local como global».',
    '**Consumo responsable.** «Identificar los diferentes aspectos relacionados con el consumo responsable, valorando '
    'sus repercusiones sobre el bien individual y el común, juzgando críticamente las necesidades y los excesos y '
    'ejerciendo un control social frente a la vulneración de sus derechos».',
    '**Salud.** «Desarrollar estilos de vida saludable a partir de la comprensión del funcionamiento del organismo y '
    'la reflexión crítica sobre los factores internos y externos que inciden en ella, asumiendo la responsabilidad '
    'personal y social en el cuidado propio y en el cuidado de las demás personas, así como en la promoción de la '
    'salud pública».',
    '**Inclusión.** «Desarrollar un espíritu crítico, empático y proactivo para detectar situaciones de inequidad y '
    'exclusión a partir de la comprensión de las causas complejas que las originan».',
    '**Convivencia.** «Entender los conflictos como elementos connaturales a la vida en sociedad que deben '
    'resolverse de manera pacífica».',
    '**Digital.** «Analizar de manera crítica y aprovechar las oportunidades de todo tipo que ofrece la sociedad '
    'actual, en particular las de la cultura en la era digital, evaluando sus beneficios y riesgos y haciendo un uso '
    'ético y responsable que contribuya a la mejora de la calidad de vida personal y colectiva».',
    '**Creatividad.** «Aceptar la incertidumbre como una oportunidad para articular respuestas más creativas, '
    'aprendiendo a manejar la ansiedad que puede llevar aparejada».',
    '**Diversidad cultural.** «Cooperar y convivir en sociedades abiertas y cambiantes, valorando la diversidad '
    'personal y cultural como fuente de riqueza e interesándose por otras lenguas y culturas».',
    '**Comunidad.** «Sentirse parte de un proyecto colectivo, tanto en el ámbito local como en el global, '
    'desarrollando empatía y generosidad».',
    '**Aprender a aprender.** «Desarrollar las habilidades que le permitan seguir aprendiendo a lo largo de la vida, '
    'desde la confianza en el conocimiento como motor del desarrollo y la valoración crítica de los riesgos y '
    'beneficios de este último».',
]

ANEXO_III = [
    '**Contexto.** «las situaciones de aprendizaje deben estar bien contextualizadas y ser respetuosas con las '
    'experiencias del alumnado y sus diferentes formas de comprender la realidad».',
    '**Secuencia.** «deben estar compuestas por tareas de creciente complejidad, en función de su nivel '
    'psicoevolutivo, cuya resolución conlleve la construcción de nuevos aprendizajes».',
    '**Aprender a aprender.** «Así planteadas, las situaciones de aprendizaje constituyen un componente que, alineado '
    'con los principios del Diseño Universal para el Aprendizaje, permite aprender a aprender y sentar las bases para '
    'el aprendizaje durante toda la vida…».',
    '**Oralidad y recursos.** «Su puesta en práctica debe implicar la producción y la interacción oral e incluir el '
    'uso de recursos auténticos en distintos soportes y formatos, tanto analógicos como digitales».',
    '**Bien común.** «Las situaciones de aprendizaje deben fomentar aspectos relacionados con el interés común, la '
    'sostenibilidad o la convivencia democrática».',
]

LECTURA = [
    '**El tiempo diario.** Los centros «deberán garantizar la incorporación de un tiempo diario de lectura '
    'planificada no inferior a 30 minutos para trabajar la comprensión (literal, inferencial y crítica) y la fluidez '
    'lectora en todos los cursos de la etapa». § Se traduce en: las lecturas de la secuencia ocupan esos treinta '
    'minutos, con preguntas de los tres niveles',
    '**Los tres momentos.** «La organización del tiempo de la lectura planificada deberá incluir tres momentos de '
    'desarrollo: antes, durante y después». § Se traduce en: cada texto de la secuencia se trabaja en los tres '
    'momentos',
    '**Antes.** «Las actividades de prelectura deberán estar diseñadas para motivar el interés y para activar el '
    'mundo de referencias y conocimientos que previamente posee el alumnado». § Por ejemplo, «Veo, pienso, me '
    'pregunto» con la portada o el titular e hipótesis sobre el contenido',
    '**Durante.** «Las actividades durante la lectura ayudan a establecer inferencias de distinto tipo, a la revisión '
    'y comprobación de lo que se ha leído, a la toma de conciencia sobre la entonación empleada, a una relectura '
    'formativa en distintas dimensiones textuales y a un proceso de autoaprendizaje». § Por ejemplo, lectura en voz '
    'alta por turnos, subrayado de palabras clave y preguntas de inferencia',
    '**Después.** «Las actividades tras la prelectura y la lectura deben dirigirse a la recapitulación, puesta en '
    'práctica de lo leído, el debate de ideas, el uso del conocimiento adquirido en distintos contextos de '
    'aprendizaje». § Por ejemplo, un organizador gráfico, una tertulia y una evidencia para el portafolio de lecturas',
    '**El carácter social de la lectura.** Las actividades «aprovecharán el carácter social de la lectura para '
    'promover la figura del mediador de lecturas, el intercambio de experiencias, tertulias, clubes, debates '
    'dirigidos, así como la presentación oral y escrita de trabajos personales del alumnado o de grupo». § Oralidad, '
    'tertulias o lectura entre iguales',
    '**Los cinco ejes.** «1ª. Conciencia fonológica. 2ª. Conocimiento alfabético. 3ª. Fluidez. 4ª. Vocabulario: '
    'ampliación y organización. 5ª. Comprensión». § En quinto pesan la fluidez, el vocabulario y la comprensión',
    '**Por qué leer.** «La lectura constituye una actividad clave en la educación y en el aprendizaje permanente de '
    'los individuos ya que supone uno de los principales instrumentos de aprendizaje…». § Preámbulo; también fuera '
    'de Lengua',
]

PROBLEMAS = [
    '**El tiempo semanal (quinta, 5).** «cada semana se establecerá un tiempo definido en el horario. El mismo, en '
    'aplicación de los principios pedagógicos regulados en los Decretos por los que se establecen la ordenación y el '
    'currículo de ambas etapas, deberá distribuirse en tres días distintos con una duración de, al menos, 30 minutos '
    'cada uno». § Se traduce en: tres sesiones semanales de retos',
    '**El método común (tercera, e).** «La resolución de situaciones problemáticas deberá contar con un método común, '
    'acordado en el centro, con las estrategias adecuadas según las características de la etapa y la edad del '
    'alumnado, sin perjuicio de estimular en el alumnado la búsqueda de estrategias propias de resolución de '
    'problemas».',
    '**El itinerario (tercera, d).** «Los centros deberán diseñar para cada etapa educativa un itinerario de problemas '
    'organizados, de manera que se avance en creciente grado de dificultad y exigencia».',
    '**Las otras áreas (tercera, a).** «Las actividades para el desarrollo de la competencia matemática, deberán tener '
    'un carácter eminentemente instrumental y vinculado a otras áreas del conocimiento, como las ciencias naturales, '
    'las ciencias sociales, el arte, la música, o la tecnología».',
    '**La lectura de enunciados (cuarta, b).** «es imprescindible dedicar el tiempo que sea necesario para leer '
    'adecuadamente los enunciados con un ritmo y una entonación facilitadora, aclarando conceptos, nuevos léxicos, '
    'utilizando sinónimos, fragmentando las partes del enunciado, diferenciando las preguntas del mismo y '
    'sustituyéndolas por otras si fuera necesario…».',
    '**Los textos matemáticos (cuarta, c).** «es conveniente trabajar textos matemáticos de distinta naturaleza '
    '(tablas de datos y gráficas, etiquetas, tickets de compras, presupuestos, facturas, recetas de cocina, croquis, '
    'mapas y escalas, cronogramas, líneas históricas de tiempo, otros textos discontinuos, etc.)».',
    '**El cálculo mental (cuarta, f).** «El objetivo del cálculo mental radica en la necesidad de automatizar '
    'operaciones aritméticas con la intención de liberar recursos cognitivos necesarios para destinarlos a la '
    'comprensión y al adecuado planteamiento de problemas, retos o tareas más complejas», y puede integrarse '
    '«asignando un tiempo fijo, al menos dos o tres veces por semana a modo de rutina».',
    '**La evaluación (tercera, k).** «debe valorarse el progreso del alumnado en la búsqueda de soluciones, en el '
    'desarrollo de estrategias de razonamiento, es decir en los procesos seguidos, y no solo en los resultados».',
]

SIETE_PASOS = [
    '«1º. Planteamiento de una situación problemática cercana o conocida que requiera el uso de las Matemáticas. '
    'Diálogo sobre la misma, aportación de informaciones complementarias. Relación con otras situaciones conocidas, ya '
    'resueltas o en proceso de resolución».',
    '«2º. La comprensión de la situación es siempre el primer paso hacia su resolución. La representación o '
    'visualización del problema ayuda a su interpretación, así como a la identificación y organización de los datos y '
    'el establecimiento de relaciones entre ellos. […] Identificación de las preguntas a resolver así como su '
    'intención para llegar a una comprensión de las mismas».',
    '«3º. Identificación de estrategias para resolver el problema y para el desarrollo del razonamiento. El uso de '
    'diferentes estrategias permite descubrir una diversidad de opciones para obtener posibles soluciones: analogía, '
    'ensayo-error, resolución inversa, tanteo, descomposición en pasos o problemas más sencillos. […] Toma de '
    'decisiones sobre las operaciones necesarias y el orden de las mismas para la resolución del problema».',
    '«4º. Aplicación de estrategias y ejecución de los cálculos y operaciones. Búsqueda de las posibles conexiones '
    'entre la información y las operaciones necesarias para la resolución».',
    '«5º. Es de gran importancia la adecuada y sistemática utilización de diferentes colores […] si las unidades se '
    'colorean en azul, las decenas en rojo, las centenas en verde y las unidades de millar en negro, siempre se deberá '
    'utilizar esos mismos colores a lo largo de toda la etapa […] Igualmente será de utilidad metodológica el uso de '
    'distintos colores para subrayar los datos de los enunciados, las palabras claves que determinen las operaciones '
    'a realizar y la estrategia a seguir, así como la pregunta o preguntas a resolver».',
    '«6º. Resolución: comprobar la corrección matemática de la solución y la validez de los resultados obtenidos. La '
    'representación puede contribuir a valorar la coherencia y sentido de los resultados».',
    '«7º. Reflexión conjunta sobre el proceso seguido. Comunicación oral y/o escrita de dicho proceso y del resultado '
    'obtenido». § Se traduce en: un mural de los siete pasos y una sesión de retos con rutina fija',
]

MARCO = {
    'titulo': '3. Marco teórico y normativo',
    'epigrafe': '3. MARCO TEÓRICO Y NORMATIVO',
    'reglas': [
        'Primero el plano epistemológico, con dos autores, y después el normativo, siempre con tres normas: el Real '
        'Decreto 157/2022, el Decreto 101/2023 y una tercera que cambia según el supuesto.',
        'Sin autores de atención a la diversidad.',
        'Del Decreto 101/2023, nunca los principios pedagógicos del artículo 6: van en la metodología.',
        'Del artículo 5 del Decreto 101/2023, solo una letra distinta de la del objetivo del 4.2.1.',
        'La Ley Orgánica de Educación no se repite aquí: ya va en la introducción.',
    ],
    'cuerpo': [
        ('plantilla', 'Párrafo 1 · Plano epistemológico',
         'La respuesta a la necesidad descrita se fundamenta en un doble plano. Desde el punto de vista '
         'epistemológico, [1|autor 1 (año)] sostiene que [idea sobre el tema], mientras que [autor 2 (año)] destaca '
         '[idea sobre el enfoque], lo que justifica [decisión didáctica], adecuada a un alumnado que, a esta edad, '
         '[rasgo evolutivo].'),
        ('hueco', 1, 'Autores de tus temas, por bloques, con su idea'),
        ('bloques', [
            ('todos', [
                ('1', 'Moya y Luengo (2023): sitúan en las situaciones de aprendizaje el punto donde se integran todos '
                      'los elementos del currículo. § Tema 2; autor 1 de todos tus supuestos'),
            ]),
            ('general', [
                ('u', 'Tema 1'),
                ('l', [
                    'Papalia y Martorell (2021): el desarrollo físico, cognitivo y psicosocial avanza de forma '
                    'interrelacionada.',
                    'Roman (2025): la plasticidad cerebral hace de estos años un periodo privilegiado para aprender.',
                    'Garrote y Avilés (2022): distinguen las habilidades motrices básicas (de seis a nueve años) y las '
                    'específicas (desde los diez años), su combinación y refinamiento en la iniciación deportiva.',
                    'Hernández et al. (2024): las competencias emocionales y sociales son tan decisivas como las '
                    'académicas para formar ciudadanos capaces de convivir, cooperar y afrontar los retos del siglo '
                    'XXI.',
                    'Guillén (2026): el ejercicio mejora la atención y el control ejecutivo, de ahí el valor de los '
                    'descansos activos.',
                    'Sánchez y Ariza (2026): defienden la conexión del aula con la vida: cuando un reto moviliza varias '
                    'áreas, el alumnado comprende para qué sirve lo que estudia. § Autor 2 de tus supuestos de los '
                    'temas 1, 2 y 6; también tema 12',
                ]),
                ('u', 'Tema 2'),
                ('l', [
                    'López (2020): el currículo como elemento clave, con un enfoque competencial que prima movilizar '
                    'los conocimientos sobre acumularlos.',
                    'Fullan (2020): construir relaciones, compartir conocimiento y crear coherencia son componentes del '
                    'liderazgo del cambio que dependen de un profesorado coordinado.',
                ]),
                ('u', 'Tema 3'),
                ('l', [
                    'Ramírez (2019): la acción tutorial, responsabilidad de todo el profesorado, planificada en torno al '
                    'alumnado, las familias y el equipo docente.',
                    'Cobos (2022): la orientación, un proceso continuo, integrado en el currículo y preventivo, pues '
                    'actuar antes de que una dificultad se consolide es más eficaz que corregirla.',
                    'Álvarez-González et al. (2023): la colaboración con las familias exige comunicación bidireccional '
                    'y participación real, no solo información.',
                    'Álvarez y Bisquerra (2025): propuestas de personalización tutorial, de la tutoría individualizada '
                    'a la tutoría entre iguales.',
                ]),
                ('u', 'Tema 6'),
                ('l', [
                    'Gómez (2026): el profesorado debe cuestionar, comprender e integrar la inteligencia artificial, '
                    'para enseñar a usarla de forma adecuada y crítica.',
                ]),
            ]),
            ('lengua', [
                ('u', 'Tema 14'),
                ('l', [
                    'Cassany et al. (2019): el área de Lengua Castellana y Literatura va más allá de leer y escribir, '
                    'pues permite interpretar el mundo y sienta las bases del aprendizaje permanente. § También temas '
                    '15, 16, 17 y 18',
                    'Fabregat et al. (2023): conciben el lenguaje como herramienta de pensamiento y de construcción del '
                    'conocimiento. § Autor 2 de tus supuestos de los temas 14 a 18',
                    'Rose y Martin (2018): aprender en cada área exige dominar sus géneros discursivos, cuyo vocabulario '
                    'y razonamientos deben enseñarse de forma explícita.',
                ]),
                ('u', 'Tema 17'),
                ('l', [
                    'Cassany et al. (2019): la escuela suele dar por supuesto que el alumnado ya sabe escuchar y '
                    'hablar; y subrayan la estrecha interdependencia de escuchar, hablar, leer y escribir.',
                    'Sánchez y Valero (2023): distinguen en el aula dos usos orales, la oralidad formal, propia de '
                    'exposiciones y debates, y la exploratoria, cercana a la conversación.',
                    'Aparici e Igualada (2018): el desarrollo del lenguaje continúa en cuatro niveles: fonológico, '
                    'léxico-semántico, morfosintáctico y pragmático.',
                    'Martín Vegas (2018): distingue una etapa prelingüística, otra lingüística y la del lenguaje '
                    'consolidado, que coincide con la educación primaria.',
                    'Fallarino et al. (2025): la oralidad no siempre se enseña de forma sistemática: el profesorado '
                    'reconoce falta de formación y dificultad para evaluar, y el alumnado, miedo escénico.',
                ]),
            ]),
            ('mates', [
                ('l', ['Alsina (2019): de lo concreto a lo abstracto; matemáticas para problemas reales. § Libreta '
                       'mágica']),
            ]),
            ('como', [
                ('l', ['Laspra (2018): la alfabetización científica como competencia ciudadana. § Libreta mágica',
                       'Vílchez (2021): el trabajo en equipo, la creatividad y la perseverancia en el aprendizaje '
                       'científico. § Libreta mágica']),
            ]),
            ('artistica', [
                ('u', 'Tema 12'),
                ('l', [
                    'Blanco y Cidrás (2022): una enseñanza artística que supere la reproducción de modelos y permita '
                    'experimentar con diferentes materiales y técnicas, favoreciendo el pensamiento divergente y la '
                    'construcción de una identidad propia.',
                    'Jové (2025): proyectos de indagación que despierten la curiosidad y favorezcan el aprendizaje '
                    'mediante prácticas artísticas contemporáneas.',
                    'Neubauer (2023): cada competencia específica expresa en su estructura qué se aprende, cómo y para '
                    'qué, y sus criterios lo concretan en una acción, unos saberes y un contexto. § También tema 14',
                    'Nomen (2019): el arte para estimular el pensamiento. § Libreta mágica',
                ]),
            ]),
        ]),
        ('plantilla', 'Párrafo 2 · Plano normativo: tres normas',
         'Desde el punto de vista normativo, el Real Decreto 157/2022, de 1 de marzo, por el que se establecen la '
         'ordenación y las enseñanzas mínimas de la Educación Primaria (en adelante, Real Decreto 157/2022), establece '
         'en su [2|artículo 10.2] que, para la adquisición y el desarrollo de las competencias clave y de las '
         'competencias específicas, el equipo docente planificará situaciones de aprendizaje. En coherencia, el '
         'Decreto 101/2023, de 9 de mayo, por el que se establece la ordenación y el currículo de la etapa de '
         'Educación Primaria en la Comunidad Autónoma de Andalucía (en adelante, Decreto 101/2023), garantiza en su '
         '[3|artículo 7.3] el funcionamiento coordinado de los equipos docentes al plantear las situaciones de '
         'aprendizaje, con un enfoque interdisciplinar, integrador y holístico, que esta propuesta concreta en '
         '[conexión entre áreas o acuerdo del equipo docente]. Asimismo, [4|tercera norma] [qué establece], que aquí '
         'se traduce en [decisión de la propuesta].'),
        ('hueco', 2, 'Primera norma, siempre: el Real Decreto 157/2022'),
        ('bloques', [
            ('todos', [
                ('C', '**Artículo 10.2**, que vale para todo (el de la plantilla). Literal: «Para la adquisición y '
                      'desarrollo, tanto de las competencias clave como de las competencias específicas, el equipo '
                      'docente planificará situaciones de aprendizaje en los términos que dispongan las '
                      'administraciones educativas».'),
                ('C', '**Anexo I, los retos del siglo XXI**: «…el Real Decreto 157/2022 vincula en su anexo I las '
                      'competencias clave con los principales retos y desafíos globales del siglo XXI, entre ellos '
                      '[el reto, literal]». Según la temática:', RETOS),
                ('D', '**Anexo III, las situaciones de aprendizaje**: «…establece en su anexo III que las situaciones '
                      'de aprendizaje representan una herramienta eficaz para integrar los elementos curriculares de '
                      'las distintas áreas mediante tareas y actividades significativas y relevantes para resolver '
                      'problemas de manera creativa y cooperativa, reforzando la autoestima, la autonomía, la reflexión '
                      'y la responsabilidad». Otras frases del anexo III, según la temática:', ANEXO_III),
            ]),
        ]),
        ('hueco', 3, 'Segunda norma, siempre: el Decreto 101/2023, por temáticas'),
        ('bloques', [
            ('todos', [
                ('C', '**Artículo 7.3**, que vale para todo (el de la plantilla). Literal: «En el planteamiento de las '
                      'distintas situaciones de aprendizaje, se garantizará el funcionamiento coordinado de los equipos '
                      'docentes, con objeto de proporcionar un enfoque interdisciplinar, integrador y holístico al '
                      'proceso educativo». Cómo lo concretaste en tus supuestos:', [
                          '«con Lengua Castellana y Literatura, Matemáticas y Educación Artística como áreas '
                          'transversales, en la entrevista, la gráfica y la guía» § Tema 1',
                          '«que aquí integra Lengua y Matemáticas, con Conocimiento del Medio y Educación Artística '
                          'como áreas transversales, en la temática andaluza de los juegos y el diseño de los '
                          'tableros» § Tema 2',
                          '«con Matemáticas y Educación Artística como áreas transversales, en la gráfica y el '
                          'pódcast» § Tema 6',
                          '«con Conocimiento del Medio y Matemáticas como áreas transversales, en el plano de la '
                          'Sevilla de Bécquer y la media de palabras por frase» § Tema 14',
                          '«con Conocimiento del Medio, Matemáticas y Educación Artística como áreas transversales, en '
                          'la reutilización, los vales del trueque y los carteles» § Tema 15',
                          '«con Conocimiento del Medio y Matemáticas como áreas transversales, en la obra de Juan Ramón '
                          'Jiménez y la gráfica de la velocidad lectora» § Tema 18',
                      ]),
                ('C', '**Artículo 7.1, qué es una situación de aprendizaje**: «Las situaciones de aprendizaje implican '
                      'la realización de un conjunto de actividades articuladas que los docentes llevarán a cabo para '
                      'lograr que el alumnado desarrolle las competencias específicas en un contexto determinado».'),
            ]),
            ('general', [
                ('C', '**Globalidad, para unir áreas.** Artículo 4.b: «La acción educativa en esta etapa procurará la '
                      'integración de las distintas experiencias y aprendizajes del alumnado desde una perspectiva '
                      'global y se adaptará a sus ritmos de trabajo». § Tu libreta: para justificar la conexión entre '
                      'áreas'),
                ('C', '**Aprendizaje significativo.** Artículo 4.e: «Se pondrá especial atención en la potenciación del '
                      'aprendizaje de carácter significativo que contribuya al desarrollo de las competencias clave, '
                      'promoviendo la autonomía y la reflexión».'),
                ('C', '**Evaluación.** Artículo 11.1: «la evaluación del alumnado será global, continua y formativa»; y '
                      'artículo 11.5: las medidas «deberán adoptarse en cualquier momento del curso, tan pronto como '
                      'se detecten las dificultades».'),
                ('C', '**Tutoría y orientación.** Artículo 19.1: «La tutoría y la orientación forman parte de la '
                      'función docente»; y 19.2: «la tutoría personal del alumnado y la orientación educativa y '
                      'psicopedagógica constituirán un elemento fundamental en la ordenación de la etapa». § Tema 3'),
                ('C', '**Familias.** Artículo 21: las familias «deberán participar y apoyar la evolución del proceso '
                      'educativo del mismo, colaborando en las medidas de atención a la diversidad y a las diferencias '
                      'individuales que adopten los centros para facilitar su progreso».'),
                ('C', '**Entorno.** Artículo 20.2: los centros concretan el currículo «y lo adaptarán a las '
                      'necesidades de su alumnado y a las características específicas del entorno social y cultural en '
                      'el que se encuentra»; y 20.5: «creando comunidades educativas abiertas, motores de la '
                      'transformación social y comunitaria».'),
            ]),
            ('lengua', [
                ('C', '**Lectura.** Artículo 5, letra e: «Conocer y utilizar de manera apropiada la lengua castellana y '
                      'desarrollar hábitos de lectura».'),
                ('C', '**Literatura popular andaluza.** Artículo 5, letra o: «conocer y respetar el patrimonio cultural '
                      'de Andalucía», del que forman parte los cuentos populares que recogió el alcalareño Antonio '
                      'Rodríguez Almodóvar. § Tema 16; también temas 6 y 17'),
                ('C', '**Habla andaluza.** Artículo 5, letra ñ: «conocer y apreciar la peculiaridad lingüística andaluza '
                      'en todas sus variedades». § Tema 17'),
            ]),
            ('mates', [
                ('C', '**Problemas y cálculo.** Artículo 5, letra g: «Desarrollar las competencias matemáticas básicas e '
                      'iniciarse en la resolución de problemas que requieran la realización de operaciones elementales '
                      'de cálculo, conocimientos geométricos y estimaciones, así como ser capaces de aplicarlos a las '
                      'situaciones de su vida cotidiana».'),
            ]),
            ('como', [
                ('C', '**Medio y patrimonio.** Artículo 5, letra h: «Conocer los aspectos fundamentales de las Ciencias '
                      'de la Naturaleza, las Ciencias Sociales, la Geografía, la Historia y la Cultura, así como '
                      'reconocer, valorar y proteger la riqueza patrimonial, paisajística, social, medioambiental, '
                      'histórica y cultural de su Comunidad».'),
                ('C', '**Tecnología.** Artículo 5, letra i: «Desarrollar las competencias tecnológicas básicas e '
                      'iniciarse en su utilización, desarrollando un espíritu crítico ante su funcionamiento y los '
                      'mensajes que recibe y elabora».'),
                ('C', '**Animales.** Artículo 5, letra l: «Conocer y valorar los animales más próximos al ser humano y '
                      'adoptar modos de comportamiento que favorezcan la empatía y su cuidado».'),
                ('C', '**Sostenibilidad.** Artículo 20.5: «con el fin de promover una cultura de la sostenibilidad '
                      'ambiental y de la cooperación social para proteger nuestra biodiversidad, la Consejería '
                      'competente en materia de educación favorecerá…» la adaptación a las consecuencias del cambio '
                      'climático.'),
            ]),
            ('artistica', [
                ('C', '**Expresión artística.** Artículo 5, letra j: «Utilizar diferentes representaciones y '
                      'expresiones artísticas, e iniciarse en la construcción de propuestas visuales y audiovisuales».'),
            ]),
            ('otras', [
                ('C', '**Igualdad e interculturalidad.** Artículo 5, letra d: «Conocer, comprender y respetar las '
                      'diferentes culturas, así como las diferencias entre las personas, la igualdad de derechos y '
                      'oportunidades de hombres y mujeres y la no discriminación de personas por motivos de etnia, '
                      'orientación o identidad sexual, religión o creencias, discapacidad u otras condiciones, así '
                      'como reconocer la interculturalidad existente en Andalucía».'),
                ('C', '**Coeducación y emociones.** Artículo 5, letra m: «Desarrollar capacidades afectivas en todos los '
                      'ámbitos de su personalidad y en sus relaciones con las demás personas, así como una actitud '
                      'contraria a la violencia, a los prejuicios de cualquier tipo y a los estereotipos sexistas».'),
                ('C', '**Convivencia.** Artículo 5, letra a: «Conocer y apreciar los valores y las normas de '
                      'convivencia, aprender a obrar de acuerdo con ellas de forma empática…»; o letra c: «Adquirir '
                      'habilidades para la resolución pacífica de conflictos y la prevención de la violencia…».'),
                ('C', '**Salud.** Artículo 5, letra k: «Valorar la higiene y la salud, aceptar el propio cuerpo y el de '
                      'las demás personas, respetar las diferencias propias y ajenas y utilizar la educación física, el '
                      'deporte y la alimentación como medios para favorecer el desarrollo personal y social».'),
                ('C', '**Educación vial.** Artículo 5, letra n: «Desarrollar hábitos cotidianos de movilidad activa, '
                      'autónoma y saludable, fomentando la educación vial y actitudes de respeto que incidan en la '
                      'prevención de los accidentes de tráfico».'),
                ('C', '**Inclusión.** Artículo 4.c: «se pondrá especial énfasis en garantizar la inclusión educativa, '
                      'la atención personalizada al alumnado y a sus necesidades de aprendizaje, la participación y la '
                      'convivencia, la prevención de dificultades de aprendizaje…»; y artículo 17.1: «Se entiende por '
                      'atención a la diversidad y a las diferencias individuales el conjunto de actuaciones y medidas '
                      'educativas que garantizan la mejor respuesta a las necesidades y diferencias de todo el '
                      'alumnado en un entorno inclusivo…».'),
            ]),
        ]),
        ('hueco', 4, 'Tercera norma: si me hablan de…, hablo de esto'),
        ('bloques', [
            ('general', [
                ('C', '**Del desarrollo y de unir áreas: la ' + ORDEN_30 + ' (en adelante, Orden de 30 de mayo de '
                      '2023).** «Como el alumnado es una unidad biopsicosocial, no una suma de compartimentos '
                      'estancos, el artículo 3 de la Orden de 30 de mayo de 2023 promueve situaciones de aprendizaje '
                      'que integren las distintas áreas y atiendan a sus intereses y necesidades». § Tema 1'),
                ('C', '**Del currículo: la misma orden.** «el anexo II de la Orden de 30 de mayo de 2023 vincula, en '
                      'cada área, las competencias específicas con los saberes básicos y los criterios de evaluación». '
                      '§ Tema 2'),
                ('C', '**De convivencia o de familias: la Orden de 20 de junio de 2011**, por la que se adoptan medidas '
                      'para la promoción de la convivencia en los centros docentes sostenidos con fondos públicos y se '
                      'regula el derecho de las familias a participar en el proceso educativo de sus hijos e hijas:', [
                          'el plan de convivencia (artículos 3 a 14)',
                          'los delegados de madres y padres (artículos 9 y 10)',
                          'la reunión de la tutoría con las familias antes de que finalice noviembre (artículo 15) '
                          '§ Tema 3',
                          'la tutoría electrónica (artículo 16)',
                          'los compromisos educativos y de convivencia (artículos 18 a 20)',
                          'el protocolo de acoso escolar (anexo I)',
                      ]),
                ('C', '**De lo digital: la Orden de 29 de marzo de 2021**, por la que se establecen los marcos de la '
                      'Competencia Digital en el sistema educativo no universitario de la Comunidad Autónoma de '
                      'Andalucía: «distingue la competencia digital del centro, del profesorado y del alumnado y las '
                      'familias (artículos 3 a 5)». § Tema 6'),
                ('D', '**De las necesidades específicas de apoyo educativo: las Instrucciones de 8 de marzo de 2017**, '
                      'de la Dirección General de Participación y Equidad, por las que se actualiza el protocolo de '
                      'detección, identificación del alumnado con necesidades específicas de apoyo educativo y '
                      'organización de la respuesta educativa, que fijan sus categorías en el censo de Séneca. '
                      '§ Programación'),
                ('D', '**De los planes y programas: la ' + RESOLUCION + '**, que los clasifica en tres tipos según su '
                      'procedimiento de participación. § Programación'),
            ]),
            ('lengua', [
                ('1', '**De lectura: las Instrucciones de 21 de junio de 2023**, de la Viceconsejería de Desarrollo '
                      'Educativo y Formación Profesional, sobre el tratamiento de la lectura para el despliegue de la '
                      'competencia en comunicación lingüística en Educación Primaria y Educación Secundaria '
                      'Obligatoria, «conciben la lectura como fenómeno transversal a toda área, pues el alumnado pasa '
                      'de aprender a leer a aprender leyendo». § Temas 14, 15, 16 y 18. Lo que se puede tomar, '
                      'literal:', LECTURA),
                ('C', '**De la biblioteca: las Instrucciones de 10 de septiembre de 2025**, de la Dirección General de '
                      'Innovación y Formación del Profesorado, sobre la organización y funcionamiento de las '
                      'bibliotecas escolares: la biblioteca como recurso para la mediación lectora, la alfabetización '
                      'mediática e informacional y la inclusión. Como en la programación, con el programa Bibliotecas '
                      'Escolares y el Plan de Fomento de la Lectura 2026-2030, que propone leer mejor, y no solo más, '
                      'contando con las familias (Ministerio de Cultura, 2026).'),
            ]),
            ('mates', [
                ('1', '**De problemas: las Instrucciones de 18 de junio de 2024**, de la Viceconsejería de Desarrollo '
                      'Educativo y Formación Profesional, sobre las medidas para el fomento del razonamiento matemático '
                      'a través del planteamiento y resolución de retos y problemas en Educación Infantil, Educación '
                      'Primaria y Educación Secundaria Obligatoria. Lo que se puede tomar, literal:', PROBLEMAS),
                ('C', '**Los siete pasos heurísticos de educación primaria (cuarta, 4.4)**, literales:', SIETE_PASOS),
            ]),
            ('artistica', [
                ('1', '**Del área: el anexo II de la Orden de 30 de mayo de 2023**, que «fija como finalidad que el '
                      'alumnado conozca y disfrute las manifestaciones culturales y artísticas de su entorno y '
                      'desarrolle su identidad, su gusto estético y su sentido crítico». § Tema 12'),
            ]),
        ]),
    ],
}

APARTADOS = [INTRO, CONTEXTO, MARCO]
