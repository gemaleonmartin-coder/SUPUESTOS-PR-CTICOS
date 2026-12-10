"""Plantillas por importancia, versión 24: 4.2.3. Secuencia didáctica y 4.2.4. Atención a la diversidad.

4.2.3: se abre con el párrafo de materiales de la versión 22.5, al que suben la cultura andaluza y las familias;
después, las cinco fases tal como las tenías, con la evidencia (criterio, ejercicio e instrumento) y el DUA para todo
el grupo (3.1 en la motivación; 8.2 y 7.2 a lo largo del desarrollo); y el párrafo final, con los procesos cognitivos de
tu programación en lugar de Bloom. Tablas: el DUA fase a fase, las evidencias e instrumentos fijos de tu programación y
los nueve procesos cognitivos con su ejemplo.
4.2.4: la introducción con la LOMLOE y CAST (2024), solo los dos ejemplos del DUA (Mario y Lucía), el capítulo IV y la
tabla de los tipos de NEAE con la pauta que mejor les sirve.
Marcas: [n|hueco] con opciones; [hueco] libre; **negrita**; « § » abre la nota gris (tema o fuente).
"""

# Colores de los principios del DUA (tablas): acción y expresión, representación y compromiso
_AYE, _REP, _COM = 'DDEBF7', 'EAE1F2', 'E2EFD9'

# ================================================================================================= 4.2.3
DUA_FASES = {
    'titulo': 'El DUA fase a fase: el de tu programación y el de tus supuestos',
    'cab': ['Fase', 'Tu programación (las doce UDP)', 'Consideración del DUA 3.0 que encaja', 'En tus supuestos'],
    'anchos': [3.9, 3.6, 5.4, 4.1],
    'negrita_col0': True,
    'filas': [
        ['Motivación', 'P2, pauta 3: activar lo que saben',
         '3.1 «Conectar el conocimiento previo con el nuevo aprendizaje» § Representación',
         'La 3.1, en la motivación y activación de los ocho'],
        ['Activación', 'P3, pauta 6: base de orientación',
         '6.2 «Planificar y anticipar desafíos» § Acción y expresión; si es la agenda visual, la 6.3', '—'],
        ['Exploración', 'P3, pauta 5: mayor apoyo',
         '5.3 «Desarrollar fluidez con apoyo gradual para la práctica y el desempeño» § Acción y expresión', '—'],
        ['Estructuración', 'P1, pauta 8: actividad multinivel', '8.2 «Optimizar el desafío y el apoyo» § Compromiso',
         'La 8.2, con la plantilla en tres niveles de ayuda, en los ocho'],
        ['Aplicación', 'P3, pauta 4: mayor tiempo',
         '4.1 «Variar y respetar los métodos de respuesta, navegación y movimiento» § Acción y expresión; incluye el '
         'ritmo y el tiempo', '—'],
        ['Conclusión y difusión', 'P1, pauta 9: mural y escalera',
         '9.3 «Promover la reflexión individual y colectiva» § Compromiso',
         'La 7.2, «un reto real y con público», en los ocho'],
    ],
    'fondos': [_REP, _AYE, _AYE, _COM, _AYE, _COM],
}

MOMENTOS = {
    'titulo': 'Evidencias e instrumentos fijos, para todo: los tres momentos de tu programación (figura 25)',
    'cab': ['Al comenzar', 'Durante', 'Al final'],
    'anchos': [5.67, 5.67, 5.66],
    'filas': [
        ['¿Hacia dónde voy? ¿Qué sé ya?', '¿Dónde estoy? ¿Cómo puedo mejorar?', '¿Qué he aprendido? ¿Cómo lo muestro?'],
        ['KPSI de los objetivos y Kahoot de ideas y emociones.\nQ-sort, cuando importan las ideas y las actitudes.\n'
         'Lista de errores típicos previstos.\nCriterios de éxito compartidos, con ejemplos y base de orientación.',
         'Primeras evidencias de cada criterio, para retroalimentar.\nEscalera de la retroalimentación y «te regalo, te '
         'pido prestado».\nRúbrica de un solo punto y minientrevista antes del producto.\nSemáforo y ticket de salida; '
         'tiempo para mejorar.',
         'El mismo KPSI, para comparar.\nEvidencia final de cada criterio, con su instrumento.\nEscalera de la '
         'metacognición y «Antes pensaba, ahora pienso».\nEscala de autovaloración y grimorio como portfolio.'],
    ],
    'fondos': ['EDEDED', None],
}

TECNICAS = {
    'titulo': 'Técnicas, instrumentos y agentes de evaluación (tu programación, figura 27)',
    'cab': ['Técnica', 'Instrumentos', 'Agente', 'Ejemplo en tus UDP'],
    'anchos': [3.8, 5.0, 2.6, 5.6],
    'negrita_col0': True,
    'filas': [
        ['Observación sistemática', 'Lista de cotejo, escala de valoración y diario de clase', 'Docente',
         'Lista de cotejo de las reglas del simulador antes de programarlas (UDP 4)'],
        ['Análisis de producciones', 'Rúbrica analítica de Séneca y rúbrica de un solo punto', 'Docente e iguales',
         'Rúbrica de un solo punto del romance antes de difundirlo (UDP 6)'],
        ['Preguntas e intercambios orales y escritos', 'KPSI, Q-sort, ticket de salida y semáforo',
         'Docente y alumnado', 'Q-sort sobre el trabajo de las mujeres (UDP 8)'],
        ['Autoevaluación', 'Escala de autovaloración, escalera de la metacognición y grimorio como portfolio',
         'Alumnado', 'Hechizos del grimorio al cerrar cada misión (UDP 1 a 12)'],
        ['Coevaluación', 'Rúbrica de un solo punto con «te regalo, te pido prestado» y lista de cotejo', 'Iguales',
         'Coevaluación de la lectura expresiva de la leyenda (UDP 1)'],
    ],
}

PROCESOS = {
    'titulo': 'Los nueve procesos cognitivos de tu programación, con un ejemplo de cada uno',
    'cab': ['Proceso cognitivo', 'En tu programación', 'En tus supuestos § La clasificación es mía'],
    'anchos': [3.4, 7.0, 6.6],
    'negrita_col0': True,
    'filas': [
        ['Deliberativo (D)', '«Deliberar entre taparlo, llevarlo al museo, exponerlo o replicarlo» (UDP 6, ejercicio '
                             '4.3)',
         'al elegir las pruebas de la defensa § Tema 17'],
        ['Analítico (Ai)', '«Analizar las partes del reportaje de modelo» (UDP 2, ejercicio 2.1)',
         'al analizar las reglas de varios juegos y descubrir las partes del texto instructivo § Tema 2'],
        ['Lógico (L)', '«Comparar y justificar estrategias para pasar a 20» (UDP 5, ejercicio 4.4)',
         'al calcular la probabilidad con la regla de Laplace y comparar la predicción con lo ocurrido § Tema 2'],
        ['Crítico (Cri)', '«Separar en el caso de La Tablada datos y opiniones» (UDP 6, ejercicio 2.1)',
         'al decidir si cada respuesta de la IA es un dato o un bulo § Tema 6'],
        ['Creativo (Cre)', '«Escribir el romance que responde a la queja» (UDP 6, ejercicio 5.3)',
         'al diseñar la marca patrocinadora, con logotipo y eslogan § Tema 16'],
        ['Analógico (Ao)', '«Hojear un recetario andaluz como modelo» (UDP 5, ejercicio 1.4)',
         'al escribir cada género a partir de un modelo § Tema 15'],
        ['Sistémico (S)', '«Establecer conexiones entre las huertas, El Viso y Sevilla» (UDP 8, ejercicio 2.2)',
         'al unir en el guion la mujer y su época, la entrevista verificada y los sesgos encontrados § Tema 6'],
        ['Práctico (P)', '«Medir con pasos distancias y la sombra de un pino» (UDP 1, ejercicio 2.3)',
         'al adaptar un juego a los mayores y probarlo en la pista § Tema 1'],
        ['Reflexivo (R)', '«Escribir en el grimorio, como hechizos, las habilidades adquiridas» (UDP 1, ejercicio 6.7)',
         'al reflexionar con la rutina «Antes pensaba… ahora pienso» § Tus ocho supuestos'],
    ],
}

SECUENCIA = {
    'titulo': '4.2.3. Secuencia didáctica',
    'epigrafe': '4.2.3. SECUENCIA DIDÁCTICA',
    'reglas': [
        'Se abre con los materiales, la cultura andaluza y las familias. Las sesiones, la efeméride y el reto ya están '
        'en el 4.2: no se repiten.',
        'Cinco fases con nombre. En la fase que evalúa, la evidencia: el criterio, el ejercicio y el instrumento, '
        'siempre los de tu programación.',
        'El DUA para todo el grupo va aquí, no en el 4.2.4: la 3.1, fija en la motivación y la primera vez con el '
        'nombre completo («pauta 3.1 del Diseño Universal para el Aprendizaje, en adelante DUA»); la 8.2 y la 7.2, a lo '
        'largo del desarrollo, «(DUA, pauta 8.2)».',
        'Párrafo final: los tres contextos, los agrupamientos y los escenarios, tres procesos cognitivos con su '
        'ejercicio, las técnicas cooperativas y la actividad complementaria.',
        'Máximo 2.600 palabras desde la introducción hasta aquí (se cuenta hasta «4.2.4. Atención a la diversidad»).',
    ],
    'cuerpo': [
        # ------------------------------------------------------------------ párrafo 1
        ('plantilla', 'Siempre · párrafo 1: materiales, cultura andaluza y familias',
         'En las actividades se emplean materiales variados ([1|manipulativos, impresos, del entorno]) y recursos '
         'tecnológicos con finalidad didáctica, como [2|herramienta] para [función], y la información se presenta en '
         'distintos formatos ([visual, oral, manipulativo]) para atender a los diferentes ritmos y estilos. Además, la '
         'secuencia integra la cultura andaluza a través de [3|elemento andaluz] y cuenta con las familias, que '
         'participan desde casa con la actividad «[4|nombre]», en la que [qué hace cada estudiante].'),
        ('hueco', 1, 'Materiales variados'),
        ('bloques', [
            ('todos', [
                ('1', 'Manipulativos de matemáticas: regletas, bloques multibase, ábaco, geoplanos y material de medida, '
                      'como el metro, la báscula o las jarras graduadas.'),
                ('C', 'Más materiales, por tipos:', [
                    '**Didácticos comunes.** El grimorio o cuaderno de la misión, el mural del tema, el KPSI o el '
                    'Q-sort, las bases de orientación y las tarjetas de roles',
                    '**Impresos.** Prensa local, infografías, cartas reales, folletos, recetarios, mapas, romances y '
                    'libros de la biblioteca de aula',
                    '**Para pensar.** Plantillas de resolución de problemas, el mural de los siete pasos, organizadores '
                    'gráficos y las llaves de los pensadores',
                    '**Para jugar.** Juegos de mesa, Story Cubes, cartas e insignias, dados y tableros creados por el '
                    'grupo',
                    '**Para experimentar.** Lupas, una clave dicotómica, botellas con grava, arena y arcilla, col '
                    'lombarda, lana y papel de plata',
                    '**Del entorno.** Objetos y fotografías antiguas de las familias, productos de la plaza de abastos y '
                    'materiales reciclados',
                    '**Plásticos.** Cartulinas, témperas, arcilla y materiales para maquetas',
                    '**Para la escape room.** Candados, criptex, tinta invisible con linterna ultravioleta, '
                    'walkie-talkies, mensajes cifrados y códigos QR',
                    '**Para el aula.** Los vasos de colores, el medidor emocional, el rincón de la calma, las cajas de '
                    'aprendizaje y, alguna vez, el libro de texto, para que resulte realista']),
                ('D', 'Personales: familias, personas mayores y entidades del pueblo que entran en el aula como personas '
                      'expertas o reciben el servicio. § Programación, figura 19'),
                ('D', 'De acceso, si hay alumnado que los necesita: el sistema de frecuencia modulada, el atril, la lupa '
                      'o el teclado adaptado.'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos (materiales y recursos):', [
                    'las fotografías antiguas, el diario de actividad, combas y chapas § Tema 1',
                    'juegos de mesa, dados, cartulinas y listas de control § Tema 2',
                    'la pizarra digital, el carro de portátiles, biografías impresas y Canva § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos (materiales y recursos):', [
                    'las tabletas, Book Creator, los pictogramas de ARASAAC y los códigos QR § Tema 14',
                    'la bolsa de textos, las fotografías, las listas de control y la radio escolar § Tema 15',
                    'los lotes de la biblioteca, la gráfica del tiempo libre, Canva y la radio escolar § Tema 16',
                    'la citación ilustrada, las grabaciones de hablantes, el mapa de Andalucía y una tableta para '
                    'grabar § Tema 17',
                    'la edición escolar de Platero y yo, fichas de vocabulario, la grabadora del centro y el Lector '
                    'inmersivo § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 2, 'Herramienta digital y para qué'),
        ('bloques', [
            ('todos', [
                ('1', 'Canva o Book Creator para elaborar el producto final.'),
                ('C', 'Herramientas y su función:', [
                    '**Kahoot!, Mentimeter o Plickers.** Ideas previas, repaso y cuestionario final; Plickers, sin '
                    'dispositivos del alumnado',
                    '**Padlet.** Muro colaborativo de hallazgos',
                    '**Genially.** Presentaciones interactivas y breakout',
                    '**Wordwall, Educaplay, Liveworksheets, Gimkit o Blooket.** Actividades multinivel con '
                    'autocorrección y metas colectivas',
                    '**Edpuzzle.** Vídeos con preguntas',
                    '**GeoGebra.** Geometría y representación',
                    '**Scratch, micro:bit o robots educativos.** Programación y pensamiento computacional',
                    '**Audacity.** Grabar y editar el pódcast',
                    '**Google Earth o mapas por satélite.** Localizar y medir distancias',
                    '**Inkarnate.** El mapa de la narrativa de la gamificación',
                    '**MyClassGame o ClassDojo.** Puntos, avatares y gestión del aula',
                    '**Classroomscreen.** Temporizador y semáforo de ruido o de ayuda',
                    '**ARASAAC y Pictotraductor.** Pictogramas para consignas y agendas visuales',
                    '**Lector inmersivo.** Lectura en voz alta y separación silábica',
                    '**Códigos QR.** Enlaces a las fuentes y al producto',
                    '**Google Classroom, Drive o Moodle Centros.** Entregas y difusión segura',
                    '**iPasen.** Comunicación con las familias y autorizaciones']),
                ('D', 'Inteligencia artificial que usa la docente desde su cuenta y sin datos del alumnado: Suno, para '
                      'una canción que ayude a recordar conceptos; Bing o Ideogram, para ilustrar un cuento o un cómic '
                      'histórico; Napkin, para convertir un texto en esquema, y ElevenLabs, para convertir un texto en '
                      'voz. § Manual; muchas exigen una edad mínima de 13 años o más'),
                ('D', 'Impresión 3D, cámara de documentos o grabación de las exposiciones, si el centro tiene el '
                      'equipamiento. § Rafa'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'Canva, para el apoyo visual del pódcast, con imágenes de época creadas con IA, siempre con el '
                    'rótulo «Imagen creada con IA» y sin retratos realistas § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'Book Creator, para editar cada libro digital con ilustraciones propias y grabar el audio § Tema 14',
                    'Canva, para diseñar la marca patrocinadora, con logotipo y eslogan § Tema 16',
                    'una tableta, para grabar el minuto de presentación y el juicio de prueba § Tema 17',
                    'el Lector inmersivo, para escuchar antes cada capítulo § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 3, 'Elemento andaluz, dentro de una actividad'),
        ('bloques', [
            ('todos', [
                ('1', 'El mismo elemento del principio g) de la metodología (hueco 2 del 4.2.2), ahora dentro de una '
                      'actividad concreta.'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'los juegos populares: la comba, la rayuela, el pañuelo y las chapas § Tema 1',
                    'un tema del patrimonio natural y cultural de Andalucía para cada juego, como el rescate del lince '
                    'en Doñana § Tema 2',
                    'las recoveras del pueblo y su escultura § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'las leyendas de Bécquer, con sus lugares en un plano de Sevilla § Tema 14',
                    'los pregones de los vendedores ambulantes que recuerdan los abuelos § Tema 15',
                    'Cuentos al amor de la lumbre, de Rodríguez Almodóvar, comparados con las versiones de los abuelos '
                    '§ Tema 16',
                    'el habla andaluza, los dos premios Nobel de Literatura andaluces, Juan Ramón Jiménez y Vicente '
                    'Aleixandre, y el himno de Andalucía § Tema 17',
                    'la Casa Museo Zenobia y Juan Ramón Jiménez, en Moguer § Tema 18',
                ]),
            ]),
            ('mates', [
                ('D', 'Un recetario andaluz como modelo, que se escala a 20 raciones. § Tu programación, UDP 5, '
                      'ejercicios 1.4 y 4.5'),
            ]),
            ('como', [
                ('D', 'Las recoveras: establecer conexiones entre las huertas, El Viso y Sevilla. § Tu programación, '
                      'UDP 8, ejercicio 2.2'),
            ]),
            ('artistica', [
                ('D', 'El flamenco: marcar en el reloj del compás los acentos de soleá y añadir al cancionero su patrón '
                      'de palmas. § Tu programación, UDP 3, ejercicios 2.2 y 5.2'),
            ]),
        ]),
        ('hueco', 4, 'Cómo participan las familias'),
        ('bloques', [
            ('todos', [
                ('1', 'Desde casa, con una entrevista a los abuelos o a otra persona mayor de la familia. § Temas 1, 15, '
                      '16 y 17'),
                ('C', 'Dentro del aula, como personas voluntarias en los grupos interactivos o en la tertulia literaria '
                      'dialógica. § Temas 14 y 18'),
                ('C', 'Como público, jurado o testigos del producto final. § Temas 2, 6 y 17'),
                ('C', 'Con una mochila viajera o un plan lector que recorre las casas. § Tema 16'),
                ('D', 'Autorizando la actividad complementaria: si supone una salida, requiere la autorización de las '
                      'familias. § Tu programación, 5.2.2'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    '«Entrevista a mis abuelos»: cada estudiante pregunta a qué jugaban de pequeños § Tema 1',
                    '«¿A qué jugamos en familia?»: cada estudiante juega en familia a un juego de mesa y anota cómo se '
                    'explica § Tema 2',
                    'el estreno del pódcast ante las familias § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'el voluntariado de las familias en los grupos interactivos y la lectura en casa § Tema 14',
                    '«Pregones de mis abuelos»: cada estudiante pregunta a sus abuelos qué pregonaban los vendedores '
                    'ambulantes § Tema 15',
                    '«Cuéntame un cuento»: cada estudiante pide a un abuelo o una abuela el cuento que le contaban de '
                    'pequeño § Tema 16',
                    '«Palabras de mis abuelos»: cada estudiante entrevista a una persona mayor de su familia y recoge '
                    'palabras, expresiones y refranes § Tema 17',
                    'la lectura en casa y la tertulia de familiares, que graban el capítulo final § Tema 18',
                ]),
            ]),
        ]),
        # ------------------------------------------------------------------ las cinco fases
        ('plantilla', 'Siempre · párrafos 2 a 6: las cinco fases, con su evidencia y su DUA',
         '**Motivación y activación (sesiones 1 y 2).** «[Nombre]»: [qué se hace], que activa lo que ya sabe (pauta 3.1 '
         'del Diseño Universal para el Aprendizaje, en adelante DUA). Como evaluación inicial, [5|instrumento], que se '
         'repetirá al final. Se plantea entonces el reto: «[título]».\n\n'
         '**Exploración (sesiones 3 a 5).** «[Nombre]»: [qué se hace, con una técnica cooperativa]. Como primera '
         'evidencia del criterio [6|código] de [área], [ejercicio], que se valora con [instrumento] para '
         'retroalimentar.\n\n'
         '**Estructuración (sesiones 6 a 8).** «[Nombre]»: [qué se hace], con una plantilla en tres niveles de ayuda '
         '(DUA, pauta 8.2) y el apoyo del profesorado de Pedagogía Terapéutica dentro del aula.\n\n'
         '**Aplicación (sesiones 9 a 11).** «[Nombre]»: [qué se hace] y la actividad complementaria «[nombre]», que '
         'aporta lo que el aula no tiene: [7|aportación].\n\n'
         '**Conclusión y difusión (sesión 12).** «[Nombre]»: [producto ante el público] (DUA, pauta 7.2: un reto real y '
         'con público). [El producto] es la evidencia final del criterio, que se valora con [instrumento], y el grupo '
         'reflexiona con [8|rutina o escalera] y repite [la evaluación inicial] para comprobar su progreso.'),
        ('hueco', 5, 'Evaluación inicial, que se repite al final para comparar'),
        ('bloques', [
            ('todos', [
                ('1', 'El KPSI de los objetivos: cada estudiante valora de 1 a 4 lo que sabe de cada uno (1, no lo sé; 2, '
                      'lo sé un poco; 3, lo sé bien; 4, podría explicárselo a un compañero). § Tu programación, figuras '
                      '25 y 26'),
                ('C', 'El Kahoot de ideas y emociones, al abrir la situación. § Tu programación, figura 25'),
                ('C', 'El Q-sort, cuando importan las ideas y las actitudes: cada estudiante ordena afirmaciones en «muy '
                      'de acuerdo» (2), «de acuerdo» (4), «en desacuerdo» (4) y «muy en desacuerdo» (2). § Tu '
                      'programación, UDP 8'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', ['una pauta de observación del trabajo en equipo § Tema 2']),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', [
                    'el anuncio de un objeto, que se reescribe al final y se compara con el primero § Tema 15',
                    'un minuto de presentación grabado, que se repite al final § Tema 17',
                    'la lectura grabada de un fragmento, con sus palabras por minuto en una gráfica y preguntas de '
                    'comprensión, que se repite al final § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 6, 'Evidencia: el criterio, el ejercicio y el instrumento § Como en tu programación: las primeras '
                     'evidencias, para retroalimentar; la final, para calificar'),
        ('bloques', [
            ('todos', [
                ('1', 'Para un producto escrito u oral: la rúbrica de un solo punto, como la del romance antes de '
                      'difundirlo (UDP 6), y para la evidencia final, la rúbrica analítica de Séneca. § Tu programación, '
                      'figura 27'),
                ('C', 'Para lo que se observa mientras se hace: la lista de cotejo, como la de las reglas del simulador '
                      'antes de programarlas (UDP 4), la escala de valoración o el diario de clase. § Figura 27'),
                ('C', 'Para la coevaluación: la rúbrica de un solo punto con «te regalo, te pido prestado» o la lista de '
                      'cotejo, como en la lectura expresiva de la leyenda (UDP 1). § Figura 27'),
                ('C', 'Para retroalimentar sin calificar: la escalera de la retroalimentación, que pasa por aclarar, '
                      'valorar, expresar inquietudes y sugerir, o «Dos estrellas y un deseo». § Walsh (2023), en tu '
                      'programación; «Dos estrellas y un deseo», en los temas 1, 15 y 17'),
            ]),
            ('general', [
                ('p', 'En tus supuestos, el criterio y su ejercicio; el instrumento, de las tablas de abajo:', [
                    '1.1.a de Educación Física: la ficha del juego adaptado, con los pasos y los beneficios para la '
                    'salud (estructuración) § Tema 1',
                    '5.1.a de Lengua: el reglamento del juego, a partir de un modelo y de una lista de control '
                    '(estructuración) § Tema 2',
                    '6.1.a de Lengua: decidir si cada respuesta de la IA es un dato o un bulo (exploración) § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos, el criterio y su ejercicio; el instrumento, de las tablas de abajo:', [
                    '4.1.a: el resumen en viñetas de la leyenda de su equipo (exploración) § Tema 14',
                    '5.1.a: el texto de su género, a partir de un modelo y de una lista de control (estructuración) '
                    '§ Tema 15',
                    '7.1.a: el libro que cada estudiante escoge para su tiempo libre en la biblioteca municipal '
                    '(exploración) § Tema 16',
                    '3.1.a: el alegato final en el salón de plenos (conclusión) § Tema 17',
                    '4.1.a: la tertulia, en la que el diálogo pasa de lo que dice el texto a lo que sugiere, y el '
                    'titular del capítulo (exploración y estructuración) § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 7, 'Actividad complementaria: lo que aporta y el aula no tiene § En cinco de tus ocho supuestos va '
                     'en la exploración'),
        ('bloques', [
            ('todos', [
                ('1', 'Una salida o la llegada de una persona experta, que aporta lo que el aula no tiene. § Si supone '
                      'una salida, requiere la autorización de las familias (tu programación, 5.2.2)'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la visita al centro de salud: la enfermera aporta «el criterio sanitario que el aula no tiene para '
                    'adaptar los juegos con seguridad» § Tema 1',
                    'la «Ludoteca de la paz»: «aporta lo que el aula no tiene: jugadores reales de todas las edades» '
                    '§ Tema 2',
                    'la salida a la escultura de las recoveras, donde una vecina, nieta de una recovera, cuenta el '
                    'oficio: «la única fuente que la IA no tiene: la memoria del pueblo» § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la visita de los validadores de lectura fácil: «comprobar que el texto lo entienden quienes más lo '
                    'necesitan» § Tema 14',
                    'el paseo «Cazadores de textos»: «textos auténticos del entorno, escritos para lectores reales» '
                    '§ Tema 15',
                    'la visita a la biblioteca municipal: «los libros que viajarán a las casas» § Tema 16',
                    'la vista en el salón de plenos: «un contexto formal auténtico» § Tema 17',
                    'la salida a Moguer, donde el alumnado reconoce los lugares de los capítulos leídos, «lo que '
                    'enriquece sus inferencias en la tertulia» § Tema 18',
                ]),
            ]),
            ('como', [
                ('D', 'La ruta por el Parque de La Muela o la llegada de la nieta de una recovera. § Tu programación, '
                      '5.2.2 (UDP 1 y 8)'),
            ]),
            ('artistica', [
                ('D', 'Una clase magistral en el aula y el baile con la peña para el recital del Día del Flamenco. § Tu '
                      'programación, UDP 3, ejercicios 3.3 y 3.5'),
            ]),
        ]),
        ('hueco', 8, 'Reflexión final'),
        ('bloques', [
            ('todos', [
                ('1', 'La rutina «Antes pensaba… ahora pienso». § Tus ocho supuestos'),
                ('C', 'La escalera de la metacognición, con las habilidades escritas como hechizos en el grimorio. § Tu '
                      'programación, UDP 1, ejercicio 6.7'),
                ('C', 'El mural de las emociones: colgar en el árbol del mural las emociones vividas. § Tu programación, '
                      'actividad 6 de las UDP'),
                ('C', 'La escala de autovaloración y el grimorio como portfolio. § Tu programación, figura 25'),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos, además:', [
                    'repetir la grabación inicial para comprobar su progreso § Tema 17',
                    'repetir la prueba inicial para comprobar la mejora en la gráfica § Tema 18',
                ]),
            ]),
        ]),
        ('tabla', DUA_FASES),
        ('texto', 'En tu programación, P1 es el compromiso, P2 la representación y P3 la acción y expresión, en el orden '
                  'del DUA 3.0 (CAST, 2024), y la «pauta» de cada fase es la directriz, del 1 al 9; en tus supuestos, '
                  'la pauta es la consideración (3.1, 8.2 y 7.2). Colores: morado, representación; azul, acción y '
                  'expresión; verde, compromiso. La columna de las consideraciones de la activación, la exploración, '
                  'la aplicación y la conclusión es una propuesta mía, dentro de tu directriz.'),
        ('tabla', MOMENTOS),
        ('texto', 'Es formativa cuando decide la docente, que ajusta la enseñanza a lo que muestran las evidencias, y '
                  'formadora cuando decide el alumnado, que elige su próximo paso y gana autonomía misión a misión. '
                  '(Tu programación, figura 25.)'),
        ('tabla', TECNICAS),
        ('texto', 'La técnica es el procedimiento con el que se recoge la información; el instrumento, la herramienta '
                  'que la registra; y la evidencia, el ejercicio o el producto que muestra el aprendizaje (artículo 10 '
                  'de la Orden de 30 de mayo de 2023, en tu programación, 7.1.2).'),
        # ------------------------------------------------------------------ párrafo final
        ('plantilla', 'Siempre · párrafo final: en conjunto',
         'En conjunto, la secuencia recorre el contexto primario o familiar, con [9|ejemplo]; el secundario o escolar, '
         'con [ejemplo]; y el terciario, institucional y social, con [ejemplo]. Alterna el trabajo individual, por '
         'parejas, en pequeño grupo y en gran grupo, en escenarios como [10|escenarios], y moviliza procesos cognitivos '
         'como el [11|proceso], al [ejercicio], el [proceso], al [ejercicio], y el [proceso], al [ejercicio]. Emplea '
         'técnicas cooperativas como [12|técnicas] y una actividad complementaria, [13|cuál], en la que confluyen [qué '
         'aporta].'),
        ('hueco', 9, 'Los tres contextos, con un ejemplo de cada uno'),
        ('bloques', [
            ('todos', [
                ('1', 'Los cuatro de tu programación: familiar, cuando participan las familias, como con los refranes y '
                      'las coplas de los abuelos y las abuelas (UDP 12); escolar, dentro del centro, como la radio '
                      'escolar (UDP 10); institucional, con personas e instituciones externas, como INFOCA y Protección '
                      'Civil (UDP 4); y social, cuando el producto llega al pueblo, como el estreno del vídeo en la '
                      'plaza (UDP 8). § Tu programación, 5.3; en el supuesto, institucional y social van juntos'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste (familiar · escolar · institucional y social):', [
                    'las entrevistas y el calendario para moverse en familia · el aula, la pista y el patio · el centro '
                    'de salud § Tema 1',
                    'los juegos en casa y las familias en la ludoteca · los demás cursos · la biblioteca municipal '
                    '§ Tema 2',
                    'el estreno ante las familias · el aula y la biblioteca · la salida y el testimonio de la vecina '
                    '§ Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste (familiar · escolar · institucional y social):', [
                    'el voluntariado de las familias y la lectura en casa · el alumnado de segundo y la biblioteca · la '
                    'asociación y el blog del centro § Tema 14',
                    'los objetos de casa, los pregones de los abuelos y las familias en el mercadillo · el aula, la '
                    'radio y el patio · los textos públicos del pueblo § Tema 15',
                    'los cuentos de los abuelos, las mochilas viajeras y el plan lector de verano · el aula, la '
                    'biblioteca escolar y la radio · la biblioteca municipal § Tema 16',
                    'las entrevistas a los abuelos y el jurado de familias · el aula y el otro grupo de quinto · el '
                    'salón de plenos del Ayuntamiento § Tema 17',
                    'la lectura en casa y la tertulia de familiares · el aula y la biblioteca · la biblioteca municipal '
                    'y la Casa Museo § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 10, 'Escenarios, con los agrupamientos'),
        ('bloques', [
            ('todos', [
                ('1', 'Los espacios de la leyenda de tus UDP: el aula, la biblioteca, el exterior, el huerto ecológico, '
                      'la sala de usos múltiples, el salón de actos, el aula de apoyo a la integración y el aula de '
                      'audición y lenguaje, y fuera del centro, como el Parque de La Muela (UDP 1). § Tu programación, '
                      '5.3'),
                ('C', 'Los agrupamientos, con su finalidad y sus técnicas: § Tu programación, figura 22', [
                    '**Individual.** Leer, escribir en el grimorio y realizar las evidencias; ticket de salida y '
                    'escalera',
                    '**Parejas.** Ayudarse, revisar y entrevistar; tutoría entre iguales',
                    '**Pequeño grupo.** Investigar y elaborar el producto; 1-2-4, folio giratorio y lápices al centro',
                    '**Gran grupo.** Compartir, debatir y celebrar; asamblea y mesa de debate'], True),
                ('D', 'Los equipos: cinco equipos heterogéneos de cuatro, formados a partir del sociograma y revisados '
                      'cada trimestre, con los roles rotativos de coordinador, secretario, portavoz y controlador del '
                      'tiempo y del material. § Tu programación, 5.3'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'el aula, la pista, el hogar y el centro de salud § Tema 1',
                    'el aula, el hogar y la biblioteca escolar § Tema 2',
                    'el aula, la biblioteca escolar y la calle § Tema 6',
                ], True),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'el aula, la biblioteca escolar y el hogar § Tema 14',
                    'el aula, la calle, el hogar y el patio § Tema 15',
                    'el aula, el hogar, la biblioteca escolar y la biblioteca municipal § Tema 16',
                    'el aula, el hogar y el salón de plenos § Tema 17',
                    'el aula, la biblioteca escolar, la biblioteca municipal y el museo § Tema 18',
                ], True),
            ]),
        ]),
        ('hueco', 11, 'Tres procesos cognitivos, cada uno con su ejercicio (los nueve, en la tabla de abajo)'),
        ('bloques', [
            ('todos', [
                ('1', 'Tres de distinta complejidad, cada uno con un ejercicio de la secuencia, como en tu programación, '
                      'donde a lo largo del curso «se equilibran los de menor y mayor complejidad». § Tu programación, '
                      '5.2.1'),
                ('C', 'Con la fórmula del manual, para una actividad concreta: «Con esta actividad se trabajan los '
                      'saberes X. Permite al alumnado realizar los procesos cognitivos que contempla el criterio X del '
                      'área X y valorar los desempeños X». § Manual'),
            ]),
            ('general', [
                ('p', 'Construido con tu secuencia del tema 2:', [
                    '«…y moviliza procesos cognitivos como el analítico, al analizar las reglas de varios juegos, el '
                    'lógico, al calcular la probabilidad con la regla de Laplace, y el creativo, al diseñar un juego en '
                    'el que nadie pierda»',
                ]),
            ]),
            ('lengua', [
                ('p', 'Construido con tu secuencia del tema 17:', [
                    '«…y moviliza procesos cognitivos como el crítico, al separar los tópicos de los hechos, el '
                    'deliberativo, al elegir sus pruebas, y el creativo, al redactar el alegato»',
                ]),
            ]),
        ]),
        ('tabla', PROCESOS),
        ('texto', 'Los nueve son los de la leyenda de tus UDP y coinciden con la lista de Séneca, que, como avisa tu '
                  'manual, puede cambiar. Cada ejemplo de la programación es un ejercicio de una actividad marcada con '
                  'ese proceso.'),
        ('hueco', 12, 'Técnicas cooperativas (explicadas en el 4.2.2)'),
        ('bloques', [
            ('todos', [
                ('1', 'El 1-2-4, el folio giratorio y los lápices al centro. § Seis de tus ocho supuestos'),
            ]),
            ('lengua', [
                ('p', 'Con la lectura compartida, en los supuestos de lectura:', [
                    'el 1-2-4, el folio giratorio y la lectura compartida § Tema 16',
                    'la lectura compartida, los lápices al centro y el 1-2-4 § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 13, 'Actividad complementaria y en qué confluye'),
        ('bloques', [
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la visita al centro de salud, en la que confluyen la salud y el cuidado de los mayores § Tema 1',
                    'la «Ludoteca de la paz», en la que confluyen el juego, la convivencia y las familias § Tema 2',
                    'la salida a la escultura de las recoveras, en la que confluyen la comunidad y la cultura andaluza '
                    '§ Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la visita de los validadores, en la que confluyen la inclusión y la literatura andaluza § Tema 14',
                    'el paseo «Cazadores de textos», en la que confluyen el entorno, la lectura funcional y la vida '
                    'cotidiana § Tema 15',
                    'la visita a la biblioteca municipal, en la que confluyen el tiempo libre, las familias y la '
                    'literatura popular andaluza § Tema 16',
                    'la vista en el salón de plenos, que aporta un contexto formal auténtico en el que confluyen las '
                    'familias, la institución municipal y la cultura andaluza § Tema 17',
                    'la salida a Moguer, en la que confluyen la cultura andaluza y la lectura § Tema 18',
                ]),
            ]),
        ]),
    ],
}

# ================================================================================================= 4.2.4
NEAE = {
    'titulo': 'Los tipos de NEAE y la pauta del DUA 3.0 que mejor les sirve',
    'cab': ['Pauta del DUA 3.0', 'Tipo de NEAE', 'Ejemplo para escribir'],
    'anchos': [4.6, 4.6, 7.8],
    'filas': [
        # --- 6.3: orden y anticipación
        ['6.3 «Organizar la información y los recursos» § Acción y expresión',
         'Trastorno por déficit de atención e hiperactividad § Necesidades educativas especiales',
         'cada sesión se presenta en una agenda visual de pasos numerados, con un temporizador § Lucía, en tus '
         'supuestos'],
        ['', 'Trastorno del espectro autista',
         'la agenda visual anticipa una estructura fija de sesión, con pictogramas en los espacios del centro § Libreta '
         'mágica'],
        ['', 'Discapacidad intelectual, retraso madurativo o capacidad intelectual límite § Esta última, dificultad de '
             'aprendizaje',
         'cada tarea se divide en pasos cortos y secuenciados, con pictogramas y autoinstrucciones § Programación y '
         'libreta mágica'],
        # --- 2.2: barreras en el texto o en los números
        ['2.2 «Respaldar decodificación de textos, notaciones matemáticas y símbolos» § Representación',
         'Dislexia § Dificultades de aprendizaje',
         'los textos se escuchan antes con el Lector inmersivo, y su ficha se apoya en pictogramas § Mario, en tus '
         'supuestos'],
        ['', 'Discalculia',
         'el material manipulativo apoya la notación matemática, como las regletas o los bloques de base 10 § Tu libreta '
         'definitiva; la plantilla de problemas, con la 6.3'],
        ['', 'Trastornos del desarrollo del lenguaje y la comunicación',
         'las consignas se acompañan de pictogramas y los textos se adaptan a lectura fácil § Tu libreta definitiva'],
        # --- 1.2 y 1.1: percepción
        ['1.2 «Apoyar múltiples formas de percibir la información» § Representación',
         'Discapacidad auditiva § Necesidades educativas especiales',
         'en primera fila y de frente, con consignas escritas, subtítulos y apoyos visuales, y el sistema de frecuencia '
         'modulada § Programación, figura 24'],
        ['', 'Discapacidad visual: ceguera',
         'se verbaliza todo lo que se escribe en la pizarra, y los textos, en braille § Libreta mágica'],
        ['1.1 «Apoyar oportunidades para personalizar la visualización de la información» § Representación',
         'Discapacidad visual: baja visión',
         'materiales ampliados, atril y buena luz, en un puesto fijo § Libreta mágica y versión 22.5'],
        # --- 2.3: la lengua
        ['2.3 «Cultivar la comprensión y el respeto entre idiomas y dialectos» § Representación',
         'Desconocimiento grave de la lengua de aprendizaje o incorporación tardía',
         'apoyo visual, un alumno tutor y un diccionario multilingüe, valorando su lengua y su cultura § Libreta '
         'mágica'],
        # --- 4.2 y 5.3: acción y expresión
        ['4.2 «Optimizar el acceso a herramientas accesibles, así como tecnologías y herramientas de asistencia y '
         'accesibles» § Acción y expresión',
         'Discapacidad motora',
         'el dictado por voz, los pulsadores o el teclado adaptado, con accesibilidad en los espacios y en las salidas '
         '§ Tu libreta definitiva y versión 22.5'],
        ['5.3 «Desarrollar fluidez con apoyo gradual para la práctica y el desempeño» § Acción y expresión',
         'Trastorno del habla: disfemia',
         'tiempo para expresarse, guion y ensayo previo, y exponer primero en pequeño grupo § Versión 22.5 y libreta '
         'mágica'],
        # --- 8.2: la que ya está en la secuencia
        ['8.2 «Optimizar el desafío y el apoyo» § Compromiso; ya está en tu secuencia',
         'Altas capacidades intelectuales',
         'retos de mayor complejidad y tareas de investigación, con la elección del reto § Versión 22.5 y libreta '
         'mágica'],
        ['', 'Situación de vulnerabilidad socioeducativa',
         'los materiales, en el aula, y el tiempo de tarea, en el centro, con refuerzo de lectura § Libreta mágica; '
         'Decreto 103/2026, de 17 de junio'],
        ['', 'Condiciones personales o de historia escolar',
         'tareas graduadas y tutoría entre iguales § Libreta mágica, para el desfase curricular'],
    ],
    'fondos': [_AYE] * 3 + [_REP] * 7 + [_AYE] * 2 + [_COM] * 3,
    'combinar': [(0, 2, 0), (3, 5, 0), (6, 7, 0), (12, 14, 0)],
    'juntar': True,
}

DIVERSIDAD = {
    'titulo': '4.2.4. Atención a la diversidad',
    'epigrafe': '4.2.4. ATENCIÓN A LA DIVERSIDAD',
    'reglas': [
        'Fija en todos los supuestos: solo cambian los dos ejemplos del DUA, el programa de refuerzo y los programas '
        'específicos.',
        'Aquí, solo dos ejemplos del DUA, uno por cada estudiante con NEAE. Las opciones para todo el grupo ya están en '
        'la secuencia.',
        'LOMLOE, NEAE y DUA ya se han definido antes. Pedagogía Terapéutica, Audición y Lenguaje y el Equipo de '
        'Orientación Educativa, con su nombre completo.',
    ],
    'cuerpo': [
        ('plantilla', 'Siempre · párrafo 1: la ley y el DUA',
         'La LOMLOE, en su artículo 71.2, obliga a asegurar los recursos para que el alumnado que requiere una atención '
         'diferente alcance el máximo desarrollo de sus capacidades, y en su artículo 4.3 dispone que las medidas se '
         'rijan por los principios del DUA. Siguiendo su versión 3.0 (CAST, 2024), todo el grupo cuenta con las mismas '
         'opciones, ya presentes en la secuencia.'),
        ('plantilla', 'Siempre · párrafo 2: un ejemplo del DUA para cada estudiante con NEAE',
         'Además, para cada estudiante con NEAE se concreta un ejemplo. Para Mario, conforme al principio de '
         'representación y a la pauta 2.2, «respaldar decodificación de textos, notaciones matemáticas y símbolos», '
         '[1|qué se hace]. Para Lucía, conforme al principio de acción y expresión y a la pauta 6.3, «organizar la '
         'información y los recursos», [2|qué se hace].'),
        ('hueco', 1, 'Mario (dislexia), pauta 2.2: escuchar antes lo que se lee'),
        ('bloques', [
            ('todos', [
                ('1', 'los textos se escuchan antes con el Lector inmersivo. § En todos tus supuestos'),
                ('C', '…y su texto o su ficha se apoya en pictogramas o en palabras clave. § Temas 1, 15 y 17'),
                ('p', 'En el tema 1, intercambiados: Lucía tiene dislexia (pauta 2.2) y Mario, TDAH (pauta 6.3). Si el '
                      'enunciado impone otro perfil, su pauta y su ejemplo están en la tabla del final.'),
            ]),
            ('general', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'la información sobre el aparato locomotor y los modelos de ficha se escuchan con el Lector '
                    'inmersivo, y su ficha se apoya en pictogramas § Tema 1, para Lucía',
                    'los reglamentos que se analizan y el de su equipo se escuchan con el Lector inmersivo, y la tabla '
                    'de resultados se apoya en símbolos § Tema 2',
                    'las respuestas de la IA y las biografías se escuchan con el Lector inmersivo § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'Así lo escribiste en tus supuestos:', [
                    'las leyendas originales se escuchan antes con el Lector inmersivo, y el glosario con pictogramas le '
                    'sirve también de apoyo § Tema 14',
                    'los textos fotografiados y los modelos de cada género se escuchan con el Lector inmersivo, y su '
                    'lista de control incluye pictogramas § Tema 15',
                    'el libro que elige y el cuento de su equipo se escuchan antes en audio o con el Lector inmersivo '
                    '§ Tema 16',
                    'la citación, la guía de escucha y las pruebas escritas se escuchan con el Lector inmersivo, y su '
                    'alegato se apoya en palabras clave y pictogramas § Tema 17',
                    'cada capítulo se escucha antes con el Lector inmersivo § Tema 18',
                ]),
            ]),
            ('mates', [
                ('D', 'el material manipulativo apoya la notación matemática, como las regletas o los bloques de base '
                      '10. § Tu libreta definitiva, consideración 2.2'),
            ]),
        ]),
        ('hueco', 2, 'Lucía (TDAH), pauta 6.3: la agenda visual'),
        ('bloques', [
            ('todos', [
                ('1', 'cada sesión se presenta en una agenda visual de pasos numerados, con un temporizador. § En todos '
                      'tus supuestos'),
                ('C', '…y asume un rol que la mantiene activa, como guía del calentamiento o ujier que llama a cada '
                      'testigo. § Temas 1 y 17'),
                ('C', '…y su rol en el equipo se recoge en una tarjeta. § Tema 2'),
            ]),
            ('general', [
                ('p', 'Qué se presenta en la agenda, en tus supuestos:', [
                    'cada sesión § Temas 1 y 2; en el 1, para Mario',
                    'cada tarea § Tema 6',
                ], True),
            ]),
            ('lengua', [
                ('p', 'Qué se presenta en la agenda, en tus supuestos:', [
                    'cada sesión, y en especial la rotación de los grupos interactivos § Tema 14',
                    'cada taller § Tema 15',
                    'el montaje de la feria § Tema 16',
                    'cada sesión § Tema 17',
                    'cada rotación de los grupos interactivos § Tema 18',
                ]),
            ]),
            ('mates', [
                ('D', 'la plantilla de resolución de problemas, con las preguntas en orden y los datos organizados, que '
                      '«encaja con la consideración 6.3». § Tu libreta definitiva (Instrucciones de 18 de junio de 2024, '
                      'letra b)'),
            ]),
        ]),
        ('plantilla', 'Siempre · párrafo 3: las medidas del capítulo IV',
         'En cuanto a las medidas, el capítulo IV de la Orden de 30 de mayo de 2023 distingue medidas generales, '
         'programas y medidas específicas. Se aplican medidas generales del artículo 27, como el apoyo de un segundo '
         'docente en el aula, la tutoría entre iguales y los agrupamientos heterogéneos, y un programa de refuerzo del '
         'aprendizaje de [3|área] (artículo 29) para el alumnado con dificultades en [aspecto]. Asimismo, las medidas '
         'específicas del artículo 33, recogidas en el informe de evaluación psicopedagógica, se concretan en el apoyo '
         'dentro del aula del profesorado de Pedagogía Terapéutica y de Audición y Lenguaje y en programas específicos, '
         'de conciencia fonológica y lectura para Mario y de atención y autocontrol para Lucía, cuyo seguimiento se '
         'acuerda con el Equipo de Orientación Educativa.'),
        ('hueco', 3, 'Programa de refuerzo: el área y la dificultad del grupo'),
        ('bloques', [
            ('todos', [
                ('1', 'Lengua Castellana y Literatura, para el alumnado con dificultades en la expresión escrita. '
                      '§ Temas 1, 2, 6 y 15'),
            ]),
            ('lengua', [
                ('p', 'Según la debilidad del grupo:', [
                    'la comprensión lectora § Tema 14',
                    'la lectura expresiva § Tema 16',
                    'la expresión oral § Tema 17',
                    'la fluidez lectora § Tema 18',
                ], True),
            ]),
            ('mates', [
                ('C', 'Matemáticas, para el alumnado con dificultades en la resolución de problemas. § Tu programación: '
                      'con la comprensión lectora, las dos dificultades del grupo'),
            ]),
        ]),
        ('texto', 'Los tipos de NEAE son los nueve del artículo 71.2 de la LOMLOE y los que añade el dosier de Diego del '
                  'manual: trastorno del espectro autista, discapacidad auditiva, motora e intelectual y trastorno del '
                  'habla. En la tabla van ordenados por pauta, de modo que una misma pauta te sirve para varios. La '
                  'relación de cada tipo con su pauta es una propuesta mía, salvo la discapacidad motora (4.2), que es '
                  'de tu libreta definitiva; los ejemplos salen de tus supuestos, tu programación, tu libreta '
                  'definitiva, la libreta mágica y la versión 22.5.'),
        ('tabla', NEAE),
        ('texto', 'Colores: azul, acción y expresión; morado, representación; verde, compromiso. Con dos pautas cubres '
                  'casi todos los casos: la 6.3, para quien necesita orden y anticipación (trastorno por déficit de '
                  'atención e hiperactividad, trastorno del espectro autista y discapacidad intelectual), y la 2.2, '
                  'para quien encuentra barreras en el texto o en los números (dislexia, discalculia y trastornos del '
                  'lenguaje). Y la 8.2, que ya está en tu secuencia, sirve a la vez para las altas capacidades, la '
                  'vulnerabilidad y la historia escolar.'),
    ],
}

APARTADOS = [SECUENCIA, DIVERSIDAD]
