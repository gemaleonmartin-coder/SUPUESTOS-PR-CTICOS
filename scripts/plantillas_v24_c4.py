"""Plantillas por importancia, versión 24: 4.2.3. Secuencia didáctica, 4.2.4. Atención a la diversidad y 4.2.5. Evaluación.

4.2.3: se abre con el párrafo de materiales de la versión 22.5, al que suben la cultura andaluza y las familias;
después, las cinco fases tal como las tenías, con la evidencia (criterio, ejercicio e instrumento) y el DUA para todo
el grupo (3.1 en la motivación; 8.2 y 7.2 a lo largo del desarrollo); y el párrafo final, con los procesos cognitivos de
tu programación en lugar de Bloom. Tablas: el DUA fase a fase, las evidencias e instrumentos fijos de tu programación y
los nueve procesos cognitivos con su ejemplo.
En la secuencia, mínimo tres evidencias, una por criterio.
4.2.4, sota, caballo y rey: la introducción con la LOMLOE y CAST (2024); un ejemplo fijo por estudiante con NEAE (modelado,
pautas o segmentación de actividades, cada uno con su pauta del DUA 3.0); las tres medidas generales fijas, los programas
en el área del supuesto y los programas específicos por ámbitos; y la tabla de los tipos de NEAE con su ejemplo fijo.
4.2.5: dos párrafos fijos, la evaluación del alumnado con la calificación, y la de las medidas de atención a la diversidad
y la práctica docente.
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
        'Cinco fases con nombre. No hace falta evidencia en todas las actividades: un mínimo de tres, y su número '
        'depende de los criterios que se trabajen, porque lo suyo es un ejemplo por criterio. Cada evidencia, con el '
        'criterio, el ejercicio y el instrumento de tu programación.',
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
         '**Exploración (sesiones 3 a 5).** «[Nombre]»: [qué se hace, con una técnica cooperativa]. Como evidencia '
         'del criterio [6|código] de [área], [ejercicio], que se valora con [instrumento] para retroalimentar.\n\n'
         '**Estructuración (sesiones 6 a 8).** «[Nombre]»: [qué se hace], con una plantilla en tres niveles de ayuda '
         '(DUA, pauta 8.2) y el apoyo del profesorado de Pedagogía Terapéutica dentro del aula. [El ejercicio] es la '
         'evidencia del criterio [código], que se valora con [instrumento].\n\n'
         '**Aplicación (sesiones 9 a 11).** «[Nombre]»: [qué se hace] y la actividad complementaria «[nombre]», que '
         'aporta lo que el aula no tiene: [7|aportación].\n\n'
         '**Conclusión y difusión (sesión 12).** «[Nombre]»: [producto ante el público] (DUA, pauta 7.2: un reto real y '
         'con público). [El producto] es la evidencia final del criterio [código], que se valora con [instrumento], y el '
         'grupo reflexiona con [8|rutina o escalera] y repite [la evaluación inicial] para comprobar su progreso.'),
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
        ('hueco', 6, 'Evidencias: el criterio, el ejercicio y el instrumento § Mínimo tres, una por criterio; como '
                     'en tu programación, las primeras, para retroalimentar, y la final, para calificar'),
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
_GRIS = 'EDEDED'

NEAE = {
    'titulo': 'Los tipos de NEAE y su ejemplo fijo: modelado, pautas o segmentación de actividades',
    'cab': ['Ejemplo fijo y pauta del DUA 3.0', 'Tipo de NEAE', 'Cómo se concreta'],
    'anchos': [4.6, 4.6, 7.8],
    'filas': [
        # --- modelado: 5.3
        ['**Modelado** · 5.3 «Desarrollar fluidez con apoyo gradual para la práctica y el desempeño» § DUA 3.0: '
         '«Utilice modelos diferenciados para emular»',
         'Dislexia § Dificultades de aprendizaje',
         'la docente lee antes en voz alta el texto, como modelo, y después lo escucha con el Lector inmersivo '
         '§ Mario; libreta mágica: «lectura previa o en voz alta»'],
        ['', 'Discapacidad intelectual o retraso madurativo',
         'el modelo de la tarea terminada, a la vista, para imitarlo paso a paso § Manual: «el aprendizaje por '
         'modelos»; libreta mágica: «modelo de la tarea terminada a la vista»'],
        # --- pautas: 6.3
        ['**Pautas** · 6.3 «Organizar la información y los recursos» § DUA 3.0: «Utilice organizadores gráficos y '
         'plantillas»',
         'Trastorno del espectro autista',
         'pictogramas en los espacios del centro y una agenda visual con la estructura fija de la sesión § Libreta '
         'mágica'],
        ['', 'Discalculia',
         'la plantilla de resolución de problemas, con las preguntas en orden y los datos organizados § Tu libreta '
         'definitiva: «encaja con la consideración 6.3»'],
        ['', 'Trastornos del desarrollo del lenguaje y la comunicación',
         'las consignas, con pictogramas, y los textos, en lectura fácil § Tu libreta definitiva'],
        ['', 'Discapacidad auditiva § Necesidades educativas especiales',
         'las consignas, por escrito, con subtítulos y apoyos visuales, en primera fila y de frente § Programación, '
         'figura 24; el sistema de frecuencia modulada es una adaptación de acceso'],
        ['', 'Trastorno del habla: disfemia',
         'un guion y un ensayo previo, para exponer primero en pequeño grupo § Libreta mágica'],
        # --- segmentación de actividades: 6.2
        ['**Segmentación de actividades** · 6.3 «Organizar la información y los recursos» § DUA 3.0: «Utilice listas '
         'de verificación y guías»; libreta mágica: «Organizar: agenda visual, listas de pasos, plantillas»',
         'Trastorno por déficit de atención e hiperactividad § Necesidades educativas especiales',
         'cada sesión se divide en pasos cortos y numerados, en una agenda visual con un temporizador § Lucía; manual: '
         '«tareas breves y segmentadas»'],
        ['', 'Capacidad intelectual límite § Dificultades de aprendizaje',
         'cada tarea se divide en pasos cortos y secuenciados, con pictogramas y más tiempo § Programación, figura 24, y '
         'manual'],
        ['', 'Desconocimiento grave de la lengua de aprendizaje o incorporación tardía',
         'mini roles poco a poco dentro de su grupo cooperativo, como empezar siendo solo el lector del título '
         '§ Manual, dosier de Diego'],
        # --- sin ejemplo fijo
        ['**Sin ejemplo fijo** § Entre paréntesis, su pauta; las ayudas de los sentidos y de la movilidad son '
         'adaptaciones de acceso (artículo 33.3 b)',
         'Discapacidad visual: ceguera',
         'se verbaliza todo lo que se escribe en la pizarra, y los textos, en braille (1.2) § Libreta mágica'],
        ['', 'Discapacidad visual: baja visión',
         'materiales ampliados, atril y buena luz, en un puesto fijo (1.1) § Libreta mágica y versión 22.5'],
        ['', 'Discapacidad motora',
         'el dictado por voz, los pulsadores o el teclado adaptado, con accesibilidad en los espacios y en las salidas '
         '(4.2) § Tu libreta definitiva y versión 22.5'],
        ['', 'Altas capacidades intelectuales',
         'retos de mayor complejidad y tareas de investigación, con la elección del reto (8.2, ya en tu secuencia), y el '
         'programa de profundización § Versión 22.5 y libreta mágica'],
        ['', 'Situación de vulnerabilidad socioeducativa',
         'los materiales, en el aula, y el tiempo de tarea, en el centro, con refuerzo de lectura (8.2) § Libreta '
         'mágica; Decreto 103/2026, de 17 de junio'],
        ['', 'Condiciones personales o de historia escolar',
         'tareas graduadas y tutoría entre iguales (8.2) § Libreta mágica, para el desfase curricular'],
    ],
    'fondos': [_AYE] * 10 + [_REP, _REP, _AYE, _COM, _COM, _COM],
    'fondo_celda': {(10, 0): _GRIS},
    'combinar': [(0, 1, 0), (2, 6, 0), (7, 9, 0), (10, 15, 0)],
    'juntar': True,
}

DIVERSIDAD = {
    'titulo': '4.2.4. Atención a la diversidad',
    'epigrafe': '4.2.4. ATENCIÓN A LA DIVERSIDAD',
    'reglas': [
        'Sota, caballo y rey: siempre lo mismo. Solo cambian el ejemplo de cada estudiante con NEAE, el área de los '
        'programas y los ámbitos de los programas específicos.',
        'El DUA para todo el grupo ya está en la secuencia. Aquí, un ejemplo fijo por estudiante con NEAE, según su '
        'NEAE: modelado, pautas o segmentación de actividades.',
        'Medidas generales, siempre las tres y no más: tutoría entre iguales, un segundo profesor o profesora en el aula '
        'y metodologías activas. Programas: de refuerzo y de profundización, en el área del supuesto. Medidas '
        'específicas: programas específicos, que el profesorado de Pedagogía Terapéutica y de Audición y Lenguaje '
        'trabaja por ámbitos.',
        'LOMLOE, NEAE, TDAH y DUA ya se han definido antes. Pedagogía Terapéutica y Audición y Lenguaje, con su nombre '
        'completo.',
    ],
    'cuerpo': [
        ('plantilla', 'Siempre · párrafo 1: la ley y el DUA',
         'La LOMLOE, en su artículo 71.2, obliga a asegurar los recursos para que el alumnado que requiere una atención '
         'diferente alcance el máximo desarrollo de sus capacidades, y en su artículo 4.3 dispone que las medidas se '
         'rijan por los principios del DUA. Siguiendo su versión 3.0 (CAST, 2024), todo el grupo cuenta con las mismas '
         'opciones, ya presentes en la secuencia.'),
        ('plantilla', 'Siempre · párrafo 2: un ejemplo fijo para cada estudiante con NEAE',
         'Además, para cada estudiante con NEAE se concreta un ejemplo. Para Mario, con dislexia, conforme al principio '
         'de acción y expresión y a la pauta 5.3, «desarrollar fluidez con apoyo gradual para la práctica y el '
         'desempeño», se emplea el modelado: [1|qué se hace]. Para Lucía, con TDAH, conforme al mismo principio y a la '
         'pauta 6.3, «organizar la información y los recursos», se emplea la segmentación de actividades: '
         '[2|qué se hace].'),
        ('hueco', 1, 'Mario (dislexia), modelado: la docente lee antes, como modelo'),
        ('bloques', [
            ('todos', [
                ('1', 'la docente lee antes en voz alta [el texto], como modelo, y Mario lo vuelve a escuchar con el '
                      'Lector inmersivo antes de leerlo él. § Libreta mágica: «lectura previa o en voz alta»; el Lector '
                      'inmersivo, en todos tus supuestos'),
                ('p', 'En el tema 1, intercambiados: Lucía tiene dislexia y Mario, TDAH. Si el enunciado impone otro '
                      'perfil, su ejemplo fijo y su pauta están en la tabla del final.'),
            ]),
            ('general', [
                ('p', 'El texto que se lee antes como modelo, en tus supuestos:', [
                    'la información sobre el aparato locomotor y los modelos de ficha § Tema 1, para Lucía',
                    'los reglamentos que se analizan y el de su equipo § Tema 2',
                    'las respuestas de la IA y las biografías § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'El texto que se lee antes como modelo, en tus supuestos:', [
                    'las leyendas originales § Tema 14',
                    'los textos fotografiados y los modelos de cada género § Tema 15',
                    'el libro que elige y el cuento de su equipo § Tema 16',
                    'la citación, la guía de escucha y las pruebas escritas § Tema 17',
                    'cada capítulo § Tema 18',
                ]),
            ]),
            ('mates', [
                ('D', 'la docente lee antes en voz alta el enunciado de cada problema, como modelo, con un ritmo y una '
                      'entonación facilitadora. § Instrucciones de 18 de junio de 2024, cuarta, b): «leer adecuadamente '
                      'los enunciados con un ritmo y una entonación facilitadora»'),
            ]),
        ]),
        ('hueco', 2, 'Lucía (TDAH), segmentación de actividades: pasos cortos y numerados'),
        ('bloques', [
            ('todos', [
                ('1', 'cada sesión se divide en pasos cortos y numerados, que se presentan en una agenda visual con un '
                      'temporizador. § Tus supuestos; manual: «tareas breves y segmentadas»; libreta mágica: «tareas '
                      'fragmentadas con pasos numerados»'),
            ]),
            ('general', [
                ('p', 'Qué se divide en pasos, en tus supuestos:', [
                    'cada sesión § Temas 1 y 2; en el 1, para Mario',
                    'cada tarea § Tema 6',
                ], True),
            ]),
            ('lengua', [
                ('p', 'Qué se divide en pasos, en tus supuestos:', [
                    'cada sesión, y en especial la rotación de los grupos interactivos § Tema 14',
                    'cada taller § Tema 15',
                    'el montaje de la feria § Tema 16',
                    'cada sesión § Tema 17',
                    'cada rotación de los grupos interactivos § Tema 18',
                ]),
            ]),
            ('mates', [
                ('D', 'el enunciado de cada problema se fragmenta en sus partes y se diferencian sus preguntas. '
                      '§ Instrucciones de 18 de junio de 2024, cuarta, b): «fragmentando las partes del enunciado, '
                      'diferenciando las preguntas del mismo»'),
            ]),
        ]),
        ('plantilla', 'Siempre · párrafo 3: las medidas del capítulo IV',
         'En cuanto a las medidas, el capítulo IV de la Orden de 30 de mayo de 2023 distingue medidas generales, '
         'programas y medidas específicas. Como medidas generales del artículo 27, Mario y Lucía cuentan con la tutoría '
         'entre iguales, el apoyo de un segundo profesor o profesora en el aula y metodologías activas. Respecto a los '
         'programas, se desarrollan programas de refuerzo del aprendizaje y de profundización (artículos 29 y 30) en el '
         'área de [3|área del supuesto]. Por último, como medida específica del artículo 33, se aplican programas '
         'específicos, que el profesorado de Pedagogía Terapéutica y de Audición y Lenguaje trabaja por ámbitos: '
         '[4|ámbitos].'),
        ('hueco', 3, 'Los programas, en el área del supuesto § Normalmente se usa el de refuerzo, pero se ponen los dos'),
        ('bloques', [
            ('todos', [
                ('1', 'El área eje del supuesto, la del 4.2.1. § Orden de 30 de mayo de 2023, artículo 28.4: se '
                      'desarrollan en el horario de las áreas objeto de refuerzo o de profundización'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', [
                    'Lengua Castellana y Literatura § Temas 2 y 6',
                    'el área eje es Educación Física, y tu supuesto puso el refuerzo en Lengua Castellana y Literatura '
                    '§ Tema 1',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', [
                    'Lengua Castellana y Literatura § Temas 14 a 18',
                ]),
            ]),
            ('mates', [
                ('D', 'Matemáticas. § Tu programación, figura 24: programa de refuerzo del aprendizaje de Lengua y de '
                      'Matemáticas'),
            ]),
        ]),
        ('hueco', 4, 'Los ámbitos de los programas específicos'),
        ('bloques', [
            ('todos', [
                ('1', 'el de la conciencia fonológica y la lectura, con Mario, y el de la atención y el autocontrol, con '
                      'Lucía. § Tus supuestos; tu programación, figura 24: «Programa específico de atención y '
                      'autocontrol»'),
                ('C', 'Otros ámbitos: la atención, el lenguaje y las habilidades sociales. § Libreta mágica, artículo '
                      '33.3 d)'),
            ]),
        ]),
        ('texto', 'Los tres ejemplos fijos son los que dio el maestro: modelado, pautas y segmentación de actividades. '
                  'Los tres caen en el principio de acción y expresión, y con dos pautas los tienes: el modelado, con la '
                  '5.3, que sugiere «modelos diferenciados para emular», y las pautas y la segmentación, con la 6.3, '
                  'que sugiere «organizadores gráficos y plantillas» y «listas de verificación y guías». La 6.3 es la '
                  'que ya llevaba la agenda visual de Lucía en tus supuestos. La relación de cada ejemplo con su pauta '
                  'y la de cada tipo de NEAE con su ejemplo son una propuesta mía; las estrategias salen de tus '
                  'supuestos, tu programación, tu libreta definitiva, la libreta mágica, el manual y la versión 22.5.'),
        ('tabla', NEAE),
        ('texto', 'Colores: azul, acción y expresión; morado, representación; verde, compromiso; en gris, los tipos sin '
                  'ejemplo fijo. Con los tres ejemplos fijos cubres diez tipos de NEAE. Los que quedan, la discapacidad '
                  'visual y la motora, se resuelven con su pauta y una adaptación de acceso, y las altas capacidades, la '
                  'vulnerabilidad y la historia escolar, con la 8.2, que ya está en tu secuencia.'),
    ],
}

# ================================================================================================= 4.2.5
EVALUACION = {
    'titulo': '4.2.5. Evaluación',
    'epigrafe': '4.2.5. EVALUACIÓN',
    'reglas': [
        'Dos párrafos, siempre los mismos: el primero, la evaluación del alumnado y la calificación; el segundo, la de '
        'las medidas de atención a la diversidad y la de la práctica docente, que se evalúan igual.',
        'Los criterios, los mismos del 4.2.1. El ejemplo de evidencia, uno de los de tu secuencia, y la técnica y el '
        'instrumento, de tu programación.',
        'Para calificar, siempre la rúbrica del criterio en el cuaderno de clase de Séneca.',
    ],
    'cuerpo': [
        ('plantilla', 'Siempre · párrafo 1: la evaluación del alumnado y la calificación',
         'Conforme al artículo 9.1 de la Orden de 30 de mayo de 2023, los criterios de evaluación son el referente de la '
         'evaluación, en este caso, [1|los criterios del 4.2.1], y se llevan a cabo tres evaluaciones: la del '
         'alumnado, la de las medidas de atención a la diversidad y la de la práctica docente. Por un lado, en la '
         'evaluación del alumnado se diferencian la técnica, que es el procedimiento con el que se recoge la '
         'información; el instrumento, la herramienta que la registra; y la evidencia, el ejercicio o el producto que '
         'muestra el aprendizaje. Por ejemplo, en la [2|fase], [el ejercicio] es la evidencia del criterio [código], '
         'que se recoge mediante [3|la técnica] con [el instrumento]. Por otro lado, para la calificación se aplica a '
         '[4|la evidencia final] la rúbrica del criterio del cuaderno de clase de Séneca.'),
        ('hueco', 1, 'Los criterios, los mismos del 4.2.1'),
        ('bloques', [
            ('todos', [
                ('1', 'los criterios [códigos] de [área], los mismos del 4.2.1. § Libreta mágica: «¿Coinciden los '
                      'criterios de 4.2.1 y 4.2.5?»'),
            ]),
        ]),
        ('hueco', 2, 'El ejemplo, de tu secuencia: la fase, el ejercicio y el criterio'),
        ('bloques', [
            ('todos', [
                ('1', 'Una de las evidencias que escribiste en la secuencia (hueco 6 del 4.2.3).'),
            ]),
            ('general', [
                ('p', 'En tus supuestos:', [
                    'en la estructuración, la ficha del juego adaptado, con los pasos y los beneficios para la salud, '
                    'del criterio 1.1.a de Educación Física § Tema 1',
                    'en la estructuración, el reglamento del juego, del criterio 5.1.a de Lengua § Tema 2',
                    'en la exploración, decidir si cada respuesta de la IA es un dato o un bulo, del criterio 6.1.a de '
                    'Lengua § Tema 6',
                ]),
            ]),
            ('lengua', [
                ('p', 'En tus supuestos:', [
                    'en la exploración, el resumen en viñetas de la leyenda de su equipo, del criterio 4.1.a § Tema 14',
                    'en la estructuración, el texto de su género, del criterio 5.1.a § Tema 15',
                    'en la exploración, el libro que escoge para su tiempo libre, del criterio 7.1.a § Tema 16',
                    'en la conclusión, el alegato final en el salón de plenos, del criterio 3.1.a § Tema 17',
                    'en la exploración, la tertulia, del criterio 4.1.a § Tema 18',
                ]),
            ]),
        ]),
        ('hueco', 3, 'La técnica y el instrumento, de tu programación (figura 27)'),
        ('bloques', [
            ('todos', [
                ('1', 'el análisis de producciones, con una rúbrica de un solo punto, como la del romance antes de '
                      'difundirlo. § Tu programación, figura 27 (UDP 6)'),
                ('C', 'la observación sistemática, con una lista de cotejo, como la de las reglas del simulador antes de '
                      'programarlas, una escala de valoración o el diario de clase. § Figura 27 (UDP 4)'),
                ('C', 'la coevaluación, con una rúbrica de un solo punto y «te regalo, te pido prestado» o una lista de '
                      'cotejo, como en la lectura expresiva de la leyenda. § Figura 27 (UDP 1)'),
                ('C', 'las preguntas e intercambios orales y escritos, con el KPSI, el Q-sort, el ticket de salida o el '
                      'semáforo, como el Q-sort sobre el trabajo de las mujeres. § Figura 27 (UDP 8)'),
                ('C', 'la autoevaluación, con la escala de autovaloración, la escalera de la metacognición o el grimorio '
                      'como portfolio, como los hechizos del grimorio al cerrar cada misión. § Figura 27 (UDP 1 a 12)'),
            ]),
        ]),
        ('hueco', 4, 'La evidencia final, que se califica'),
        ('bloques', [
            ('todos', [
                ('1', 'el producto final, en la conclusión y difusión. § Tu programación, 7.1.3: «Cada criterio se '
                      'califica aplicando su instrumento a la evidencia final, normalmente el producto de la misión»'),
                ('C', '…con la escala del artículo 12 de la Orden: insuficiente, de 1 a 4; suficiente, 5; bien, 6; '
                      'notable, 7 u 8; y sobresaliente, 9 o 10. § Tu programación, «Ejemplo de calificación» de las UDP'),
                ('C', '…con un ejemplo de nivel, como en tu programación: «En NT, por ejemplo, identifica con la clave la '
                      'mayoría de los árboles y los describe con apoyo puntual». § UDP 1'),
            ]),
            ('lengua', [
                ('p', 'Así califica tu programación, con la evidencia final del criterio:', [
                    '3.1.a, su parte del reportaje (ejercicio 5.1) § UDP 2',
                    '3.3.a, el romance de la campaña (ejercicio 6.1) § UDP 6',
                    '10.1.a, el vídeo (ejercicio 6.2) § UDP 8',
                    '8.2.a, los audiocuentos (ejercicio 6.1) § UDP 10',
                ]),
            ]),
            ('mates', [
                ('D', '6.2.a, con la gráfica (ejercicio 5.4) como evidencia final. § Tu programación, UDP 9'),
            ]),
            ('como', [
                ('D', '5.1.a, con la guía (ejercicio 6.1) como evidencia final, o 6.1.a, con el recetario (ejercicio '
                      '6.1). § Tu programación, UDP 1 y 5'),
            ]),
        ]),
        ('plantilla', 'Siempre · párrafo 2: las medidas de atención a la diversidad y la práctica docente',
         'Las medidas de atención a la diversidad y la práctica docente (artículo 10.7 de la misma Orden) se evalúan de '
         'la misma manera: la técnica es la observación; los instrumentos, la lista de cotejo y la escala de '
         'observación; y las evidencias, el diario docente y el propio desarrollo de la atención a la diversidad. Como '
         'agentes, intervienen [5|agentes].'),
        ('hueco', 5, 'Agentes'),
        ('bloques', [
            ('todos', [
                ('1', 'la tutora, que se autoevalúa, y el profesorado de Pedagogía Terapéutica y de Audición y Lenguaje, '
                      'con quien comparte el diario. § Tu programación, 7.1.5 y fila 10 de las UDP'),
                ('C', '…y el alumnado, que al cerrar la situación valora las actividades, el trabajo en equipo y el papel '
                      'de la docente. § Tu programación, 7.1.5'),
                ('C', '…y las familias, con un cuestionario. § Tu programación, fila 10 de las UDP'),
                ('C', '…y el equipo docente. § Libreta mágica: «el docente, el alumnado (cuestionario breve), el equipo '
                      'docente y, en su caso, las familias»'),
            ]),
        ]),
        ('texto', 'Las definiciones de técnica, instrumento y evidencia son las de tu programación (7.1.2). En el segundo '
                  'párrafo, «escala de observación» es el nombre de la Orden (artículo 10.4); tu programación la llama '
                  '«escala de valoración». Las técnicas y los instrumentos de tu programación, con su ejemplo, están en '
                  'la tabla del 4.2.3.'),
    ],
}

APARTADOS = [SECUENCIA, DIVERSIDAD, EVALUACION]
