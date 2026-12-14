"""Doce secuencias didácticas de ejemplo, una por cada unidad de programación (UDP) de la programación, versión 35.

Cada una lleva la introducción del 4.2 (nombre de la situación de aprendizaje, sesiones, efeméride y Objetivo de
Desarrollo Sostenible) y la secuencia del 4.2.3 con la estructura de la plantilla: párrafo de materiales, cultura
andaluza y familias; cinco fases con su nombre; y el párrafo final «En conjunto».
Versión 2: el DUA va en cada actividad y es siempre el mismo, con su principio (3.1 en la motivación, 5.3 en la
exploración, 8.2 en la estructuración, 4.1 en la aplicación, y 7.2 y 9.3 en la conclusión). Tres evidencias, como en la
plantilla (exploración, estructuración y conclusión), con el criterio, el ejercicio y el instrumento de la tabla de
evaluación de cada UDP; la de la cuarta área queda de reserva en una nota. El párrafo final dice cómo intervienen las
familias, la actividad complementaria y la cultura andaluza (figura 11 de la programación).
Marcas: **negrita**; {D|...} DUA; {C|...}, {L|...}, {M|...}, {A|...} evidencia de cada área; [...] hueco por rellenar.
"""
import os
import re
import subprocess
import sys
import tempfile

from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.shared import Cm

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plantillas_v24 as P  # noqa: E402
from plantillas_v24 import Hoja, run, formato, OSCURO, HUECO, NOTA, TAM_TITULO, FUENTE_TITULO  # noqa: E402

SALIDA = os.path.join(P.RAIZ, 'libreta-magica', 'Secuencias_didacticas_12_UDP_v2.docx')
VERSION = 'Versión 2 · 14 de diciembre de 2026'

COLOR = {'D': '5B3F8C', 'C': '2E6B34', 'L': '8B2E3C', 'M': '1F4E79', 'A': '9A5410'}
MARCA = re.compile(r'\*\*(.+?)\*\*|\{([DCLMA])\|(.+?)\}|\[([^\[\]]+)\]')
PALABRA = re.compile(r'[\wÁÉÍÓÚÜÑáéíóúüñ][\wÁÉÍÓÚÜÑáéíóúüñ\-]*')

# ----------------------------------------------------------------------------------------------- el DUA, fijo
D1 = ('{D|(principio de representación del Diseño Universal para el Aprendizaje, en adelante DUA, pauta 3.1: '
      '«Conectar el conocimiento previo con el nuevo aprendizaje»)}')
D2 = '{D|(principio de compromiso del DUA, pauta 8.2: «Optimizar el desafío y el apoyo»)}'
D3 = '{D|(principio de compromiso del DUA, pauta 7.2: «Optimizar la relevancia, el valor y la autenticidad»)}'
D4 = ('{D|(principio de acción y expresión del DUA, pauta 5.3: «Desarrollar fluidez con apoyo gradual para la '
      'práctica y el desempeño»)}')
D5 = ('{D|(principio de acción y expresión del DUA, pauta 4.1: «Variar y respetar los métodos de respuesta, '
      'navegación y movimiento»)}')
D6 = '{D|(principio de compromiso del DUA, pauta 9.3: «Promover la reflexión individual y colectiva»)}'
PT = 'y el apoyo del profesorado de Pedagogía Terapéutica dentro del aula'
MOD = 'tras el modelado de la docente ' + D4
TIEMPO = 'con más tiempo para quien lo necesite ' + D5
REFLEXION = 'reflexiona con el mural de las emociones y la escalera de la metacognición ' + D6

AREAS_CMN = 'planteada desde Conocimiento del Medio, en conexión con Lengua, Matemáticas y Educación Artística'
AREAS_LCL = 'planteada desde Lengua, en conexión con Conocimiento del Medio, Matemáticas y Educación Artística'
AREAS_MAT = 'planteada desde Matemáticas, en conexión con Conocimiento del Medio, Lengua y Educación Artística'


def intro(titulo, areas, trimestre, sesiones, fechas, efemeride, pregunta, culmina, ods):
    return ('A nivel de aula, la propuesta se concreta en la situación de aprendizaje «%s», dirigida al grupo de quinto '
            'y %s. Se desarrolla durante el %s, a lo largo de %s sesiones, %s, coincidiendo con %s. Parte de la '
            'pregunta «%s» y culmina en %s, en coherencia con el Objetivo de Desarrollo Sostenible (ODS) %s.'
            % (titulo, areas, trimestre, sesiones, fechas, efemeride, pregunta, culmina, ods))


def materiales(mat, digital, formatos, andaluz, familias):
    # versión 2: la cultura andaluza y las familias pasan al párrafo final (andaluz y familias quedan como referencia)
    return ('En las actividades se emplean materiales variados (%s) y recursos tecnológicos con finalidad didáctica, '
            'como %s, y la información se presenta en distintos formatos (%s) para atender a los diferentes ritmos y '
            'estilos.' % (mat, digital, formatos))


def mot(ses, nombre, que, reto, instr='un KPSI', extra=''):
    rep = 'que se repetirán' if ' y un ' in instr else 'que se repetirá'
    t = ('**Motivación y activación (%s).** «%s»: %s, que activa lo que ya sabe %s. Como evaluación inicial, juega al '
         'Kahoot de ideas y emociones, con %s %s al final. Se plantea entonces el reto: «%s».'
         % (ses, nombre, que, D1, instr, rep, reto))
    return t + (' ' + extra if extra else '')


def expl(ses, nombre, que):
    return '**Exploración (%s).** «%s»: %s' % (ses, nombre, que)


def estr(ses, nombre, que, evid):
    return ('**Estructuración (%s).** «%s»: %s, con una plantilla en tres niveles de ayuda %s %s. %s.'
            % (ses, nombre, que, D2, PT, evid))


def apl(ses, nombre, que):
    """La evidencia de la aplicación pasa a la reserva: en el texto, solo la actividad y su DUA."""
    m = re.match(r'(.*)\. (\{[CLMA]\|.*\})\.$', que, re.S)
    return ('**Aplicación (%s).** «%s»: %s, %s.' % (ses, nombre, m.group(1), TIEMPO), m.group(2))


def concl(ses, nombre, que, evid, despues='', instr='el KPSI'):
    return ('**Conclusión y difusión (%s).** «%s»: %s, un reto real y con público %s. %s. Después, el grupo %s%s y '
            'repite %s para comprobar su progreso.'
            % (ses, nombre, que, D3, evid, despues + ', ' if despues else '', REFLEXION, instr))


def final(fam, esc, inst, escenarios, procesos, tecnicas, compl, confluyen, parejas=True, andaluz=''):
    (p1, e1), (p2, e2), (p3, e3) = procesos
    return ('En conjunto, la secuencia recorre el contexto primario o familiar, con las familias, que %s; el '
            'secundario o escolar, con %s; y el terciario, institucional y social, con %s. Alterna el trabajo '
            'individual, %sen pequeño grupo y en gran grupo, en escenarios como %s, y moviliza procesos cognitivos como '
            'el %s, al %s, el %s, al %s, y el %s, al %s. Emplea técnicas cooperativas como %s, y una actividad '
            'complementaria, %s, en la que confluyen %s. La cultura andaluza está presente %s.'
            % (fam, esc, inst, 'por parejas, ' if parejas else '', escenarios, p1, e1, p2, e2, p3, e3, tecnicas,
               compl, confluyen, andaluz))


T4 = 'el 1-2-4, el folio giratorio y los lápices al centro'

# ----------------------------------------------------------------------------------------------- las doce
UDP = [
    {
        'n': 1, 'titulo': 'Donde anidan los Ahoras',
        'intro': intro('Donde anidan los Ahoras', AREAS_CMN, 'primer trimestre', 'diez',
                       'del 28 de septiembre al 9 de octubre', 'el Día Mundial de la Salud Mental (10 de octubre)',
                       '¿Cómo nos cuidan los árboles y cómo podemos cuidarlos nosotros?',
                       'la ruta sensorial por La Muela, que la clase guiará para Educación Infantil, y en su guía '
                       'ilustrada', '15, Vida de ecosistemas terrestres'),
        'p1': materiales('la clave dicotómica y el metro', 'Canva para montar la guía',
                         'visual, oral y manipulativo', 'los poemas de Machado y Lorca de cada parada',
                         'las familias, que participan en la batida de limpieza'),
        'fases': [
            mot('sesión 1', 'Se forma la Orden 5.0',
                'el grupo lee la leyenda de Los Ahoras y nombra con un 1-2-4 sus prisas',
                'Diseñar una ruta por La Muela que ayude a otras personas a calmarse y a cuidar sus árboles'),
            expl('sesiones 2 y 3', 'La clave de La Muela',
                 'tras practicar la clave dicotómica, su base de orientación, el grupo sale al Parque de La Muela, la '
                 'actividad complementaria, que aporta lo que el aula no tiene, porque no se guía una ruta sin '
                 'recorrerla antes. Allí, con los lápices al centro y ' + MOD + ', mide con pasos la sombra de un pino. {C|Como '
                 'evidencia del criterio 5.1.a de Conocimiento del Medio, la identificación de los árboles con la '
                 'clave se valora con una rúbrica} para retroalimentar.'),
            estr('sesiones 4 y 5', 'Árboles en cifras',
                 'el grupo convierte aranzadas y fanegas a metros cuadrados, traza a escala el mapa de la ruta y, con '
                 'la lectura compartida, escoge un poema para la guía',
                 '{M|Esa conversión es la evidencia del criterio 7.1.a de Matemáticas, que se valora con una escala '
                 'de valoración}'),
            apl('sesiones 6 a 8', 'La voz de mi árbol',
                'cada estudiante escribe la voz de su árbol y la graba con su poema; después, con un folio giratorio, '
                'el equipo diseña con los Ahoras una parada de calma. {A|La grabación de la voz y el poema de su árbol '
                'es la evidencia del criterio 3.2.a de Educación Artística, que se valora con una rúbrica}.'),
            concl('sesiones 9 y 10', 'Donde anidan los Ahoras',
                  'el Día Mundial de la Salud Mental, la clase guía la ruta al alumnado de cinco años de Educación '
                  'Infantil',
                  '{L|Leer su poema y dirigir la calma en cada parada es la evidencia final del criterio 7.1.a de '
                  'Lengua, que se valora con una lista de cotejo}',
                  'limpia La Muela con las familias'),
        ],
        'final': final('limpian La Muela con la clase en la batida', 'la ruta para Educación Infantil', 'la guía para el Ayuntamiento',
                       'el aula y La Muela',
                       [('práctico', 'medir la sombra de un pino'), ('creativo', 'escribir la voz de su árbol'),
                        ('reflexivo', 'escribir en el grimorio')],
                       T4,
                       'la ruta por La Muela', 'naturaleza, poesía y calma', andaluz='en la ruta, con los poemas de Machado y Lorca de cada parada'),
        'nota': 'Tu programación añade la meta 3.4 del ODS 3, sobre la salud mental. En el colegio, la efeméride se '
                'celebra el 9 de octubre.',
    },
    {
        'n': 2, 'titulo': 'Hecho en El Viso',
        'intro': intro('Hecho en El Viso', AREAS_LCL, 'primer trimestre', 'catorce', 'del 13 al 30 de octubre',
                       'el Día de la Empresa Andaluza (28 de octubre)',
                       '¿Qué hace que un oficio o una empresa de El Viso llegue lejos?',
                       'el reportaje «Hecho en El Viso», que se estrenará en el colegio y emitirá la televisión local',
                       '8, Trabajo decente y crecimiento económico'),
        'p1': materiales('la escaleta, el micrófono y el trípode',
                         'el editor de vídeo para montar el reportaje', 'visual, oral y escrito',
                         'los oficios del pueblo, cuyas tejas están en monumentos andaluces',
                         'las familias, que responden desde casa la encuesta del reportaje'),
        'fases': [
            mot('sesiones 1 a 3', 'El oficio que admiro',
                'el grupo nombra con un 1-2-4 el oficio que admira y, con los lápices al centro, analiza un reportaje '
                'de Doce TV, su base de orientación',
                'Grabar un reportaje que dé a conocer los oficios del pueblo y a las personas que hay detrás'),
            expl('sesiones 4 a 6', 'Ruta por los oficios',
                 'con un folio giratorio y ' + MOD + ', el grupo prepara sus preguntas y recorre a pie los oficios del pueblo, '
                 'la actividad complementaria, que aporta lo que el aula no tiene: las personas que hay detrás de cada '
                 'oficio. Entrevista en los obradores, la tienda de deportes y el plató, y sigue en la barrería el '
                 'barro hasta la teja. {L|Como evidencia del criterio 3.2.a de Lengua, esas entrevistas se valoran con '
                 'una escala de valoración} para retroalimentar.'),
            estr('sesiones 7 a 9', 'La escaleta',
                 'con la lectura compartida, el grupo selecciona las ideas clave, reparte cada oficio en los tres '
                 'sectores, calcula el coste y el precio y escribe su guion',
                 '{M|Ajustar la escaleta a diez minutos es la evidencia del criterio 8.2.a de Matemáticas, que se '
                 'valora con una escala de valoración}'),
            apl('sesiones 10 y 11', 'Nuestra parte',
                'cada estudiante locuta su parte en registro formal y, con un 1-2-4, el equipo presupuesta su idea y '
                'monta y subtitula su parte. {C|Promover una idea de negocio sostenible para el pueblo es la evidencia '
                'del criterio 6.2.a de Conocimiento del Medio, que se valora con una rúbrica}.'),
            concl('sesiones 12 a 14', 'Hecho en El Viso',
                  'la clase une las cinco partes y estrena el reportaje el Día de la Empresa Andaluza',
                  '{A|Compartirlo ese día es la evidencia final del criterio 4.3.a de Educación Artística, que se '
                  'valora con una lista de cotejo}',
                  'lo entrega a Doce TV'),
        ],
        'final': final('responden desde casa la encuesta del reportaje', 'el estreno en el colegio', 'Doce TV y Desarrollo Local',
                       'el aula y las calles del pueblo',
                       [('analítico', 'analizar el reportaje de modelo'), ('lógico', 'calcular el coste y el precio'),
                        ('creativo', 'promover una idea de negocio')], T4, 'la ruta por los oficios',
                       'el trabajo y el orgullo del pueblo', andaluz='en el reportaje, que se estrena el Día de la Empresa Andaluza'),
        'nota': 'También coincide con el Día de la Hispanidad (12 de octubre; en el colegio, el 13), que va en la '
                'motivación.',
    },
    {
        'n': 3, 'titulo': 'Al compás de El Viso',
        'intro': intro('Al compás de El Viso', AREAS_LCL, 'primer trimestre', 'doce', 'del 3 al 18 de noviembre',
                       'el Día del Flamenco (16 de noviembre)',
                       '¿Qué cuentan de nosotros nuestra forma de hablar y de cantar?',
                       'el cancionero sonoro «Al compás de El Viso», que se presentará a los mayores en un recital',
                       '11, Ciudades y comunidades sostenibles'),
        'p1': materiales('el reloj del compás, cancioneros y el altavoz',
                         'la tableta para grabar los audios', 'visual, oral y musical',
                         'el flamenco y los rasgos del andaluz y del caló',
                         'las familias, que graban desde casa la copla que cantaban sus mayores, y con los mayores, que '
                         'reciben el recital'),
        'fases': [
            mot('sesiones 1 a 3', 'Al compás',
                'el grupo nombra con un 1-2-4 su alegría y, con los lápices al centro, compara en el reloj del compás '
                'la soleá y la bulería',
                'Recoger, transcribir y cantar los cantes y coplas del pueblo, valorando el andaluz y el caló'),
            expl('sesiones 4 y 5', 'Clase magistral',
                 'con un folio giratorio y ' + MOD + ', el grupo prepara sus preguntas y recibe la clase magistral de la Biblioteca '
                 'Municipal y de una cantaora o un guitarrista de la peña flamenca, la actividad complementaria, que aporta lo que el '
                 'aula no tiene: los cantes de la peña, que graba para el cancionero. {C|Como evidencia del criterio '
                 '2.1.a de Conocimiento del Medio, esas preguntas, que demuestran su curiosidad, se valoran con una '
                 'escala de valoración} para retroalimentar.'),
            estr('sesiones 6 y 7', 'Del cante al papel',
                 'con la lectura compartida, el grupo transcribe los cantes, calcula sus compases y detecta prejuicios '
                 'sobre el caló y el andaluz',
                 '{L|Conocer los rasgos del andaluz al transcribir es la evidencia del criterio 1.3.a de Lengua, que '
                 'se valora con una rúbrica}'),
            apl('sesiones 8 y 9', 'Nuestro capítulo',
                'con un 1-2-4, cada equipo graba un audio contra un prejuicio, ensaya el recital con Educación Física '
                'y monta su capítulo. {M|Inventar problemas con los años del festival es la evidencia del criterio '
                '3.2.a de Matemáticas, que se valora con una escala de valoración}.'),
            concl('sesiones 10 a 12', 'Al compás de El Viso',
                  'el Día del Flamenco, la clase ofrece el recital a los mayores y entrega el cancionero como archivo '
                  'sonoro a la Biblioteca Municipal y a la peña',
                  '{A|El cante y el baile del recital son la evidencia final del criterio 3.3.a de Educación '
                  'Artística, que se valora con una lista de cotejo}',
                  ''),
        ],
        'final': final('graban desde casa, para el cancionero, la copla que cantaban sus mayores', 'la biblioteca', 'la peña y la Biblioteca Municipal',
                       'el aula y la sala de usos múltiples',
                       [('lógico', 'agrupar los tiempos del compás'),
                        ('analítico', 'transcribir los cantes'), ('creativo', 'inventar problemas')], T4,
                       'la clase magistral', 'el flamenco y el habla andaluza', andaluz='en el cancionero, con los rasgos del andaluz, y en el recital del Día del Flamenco'),
        'nota': 'Familias: tu programación solo dice «colaboran las familias»; la copla de casa es propuesta mía.',
    },
    {
        'n': 4, 'titulo': 'Fuego en el campo',
        'intro': intro('Fuego en el campo', AREAS_MAT, 'primer trimestre', 'doce',
                       'del 19 de noviembre al 4 de diciembre', 'el Día de la Bandera Andaluza (4 de diciembre)',
                       '¿Por qué se extiende un incendio y cómo evitar que empiece?',
                       'la guía de prevención «Fuego en el campo», con un simulador en Scratch, para Protección Civil y '
                       'el Ayuntamiento', '13, Acción por el clima'),
        'p1': materiales('noticias, papel cuadriculado y una guía de modelo',
                         'Scratch para modelizar cómo avanza el fuego', 'visual, escrito y digital',
                         'el Plan INFOCA de la Junta, que el grupo describe el Día de la Bandera Andaluza',
                         'las familias, que reciben la guía y prueban en casa el simulador'),
        'fases': [
            mot('sesiones 1 a 4', 'Lo que temo del fuego',
                'el grupo nombra con un 1-2-4 su impotencia y, con los lápices al centro, clasifica las causas de los '
                'incendios',
                'Simular cómo se propaga el fuego y crear una guía de prevención para el campo y las parcelas de El '
                'Viso'),
            expl('sesiones 5 y 6', 'Quién apaga el fuego',
                 'con un folio giratorio y ' + MOD + ', el grupo prepara sus preguntas y recibe a una bombera o un bombero forestal '
                 'del Plan INFOCA y a Protección Civil, la actividad complementaria, que aporta lo que el aula no '
                 'tiene: la experiencia de quienes apagan los incendios. Después, marca en un mapa las zonas de '
                 'riesgo. {C|Como evidencia del criterio 9.2.a de Conocimiento del Medio, esa entrevista se valora '
                 'con una lista de cotejo} para retroalimentar.'),
            estr('sesiones 7 a 9', 'Las reglas del fuego',
                 'con la lectura compartida, el grupo lee guías de prevención, planifica sus capítulos y diseña en '
                 'papel las reglas del simulador',
                 '{M|Modelizar en Scratch cómo avanza el fuego es la evidencia del criterio 4.1.a de Matemáticas, que '
                 'se valora con una rúbrica}'),
            apl('sesión 10', 'Probar y prevenir',
                'con un 1-2-4, cada equipo prueba el simulador cambiando el viento y la humedad y propone al '
                'Ayuntamiento medidas de prevención. {A|El diseño de los carteles de la guía es la evidencia del '
                'criterio 4.1.a de Educación Artística, que se valora con una lista de cotejo}.'),
            concl('sesiones 11 y 12', 'Fuego en el campo',
                  'la clase entrega la guía a Protección Civil y al Ayuntamiento y comparte el simulador con los demás '
                  'colegios',
                  '{L|La guía, con el mapa, el gráfico y el simulador, es la evidencia final del criterio 5.1.a de '
                  'Lengua, que se valora con una rúbrica}'),
        ],
        'final': final('reciben la guía y prueban en casa el simulador', 'el simulador para otros colegios',
                       'Protección Civil y el Ayuntamiento', 'el aula y la biblioteca escolar',
                       [('analítico', 'clasificar las causas'),
                        ('lógico', 'diseñar las reglas del simulador'), ('práctico', 'probarlo con viento y humedad')],
                       T4, 'la llegada del Plan INFOCA', 'instituciones y prevención', andaluz='en el Plan INFOCA de la Junta, que el grupo describe el Día de la Bandera Andaluza',
                       parejas=False),
        'nota': 'Familias: en tu programación reciben la guía; probar el simulador en casa es propuesta mía. También '
                'coinciden el Día '
                'Mundial de la Infancia (20 de noviembre) y el Día de la Constitución Española (6 de diciembre; en el '
                'colegio, el 4). Esta UDP no tiene trabajo por parejas.',
    },
    {
        'n': 5, 'titulo': 'Sabores que llegaron a la plaza',
        'intro': intro('Sabores que llegaron a la plaza', AREAS_CMN, 'primer trimestre', 'once',
                       'del 9 al 23 de diciembre', 'el Día de la Lectura en Andalucía (16 de diciembre)',
                       '¿Qué historias cuentan los ingredientes de nuestra mesa?',
                       'el recetario intercultural «Sabores que llegaron a la plaza», para las familias, el comedor y '
                       'la plaza de abastos', '12, Producción y consumo responsables'),
        'p1': materiales('recetarios, bodegones y la báscula', 'los portátiles para graficar las sobras',
                         'visual, escrito y manipulativo',
                         'al-Ándalus en la cocina, los bodegones de Velázquez y «La cocina de las abuelas», de Galiana',
                         'las familias, que aportan desde casa una receta y el nombre con el que la llaman'),
        'fases': [
            mot('sesiones 1 a 3', 'El plato de mi familia',
                'el grupo nombra con un 1-2-4 la nostalgia de un plato familiar y, con los lápices al centro, busca el '
                'origen de los ingredientes, su base de orientación',
                'Elaborar un recetario con el origen de los ingredientes y consejos para no tirar comida'),
            expl('sesiones 4 y 5', 'En la plaza de abastos',
                 'el grupo sale a la plaza de abastos, la actividad complementaria, que aporta lo que el aula no tiene: '
                 'los puestos cuentan de dónde vienen sus productos y qué hacen con lo que no venden. De vuelta, con un '
                 'folio giratorio y ' + MOD + ', diseña con el comedor cómo pesar sus sobras. {C|Como evidencia del criterio 6.1.a '
                 'de Conocimiento del Medio, identificar en la plaza compras sostenibles se valora con una rúbrica} '
                 'para retroalimentar.'),
            estr('sesiones 6 y 7', 'Recetas para veinte',
                 'con la lectura compartida, el grupo lee «La cocina de las abuelas» el Día de la Lectura en Andalucía '
                 'y reformula cada receta como problema de raciones',
                 '{M|Justificar estrategias para pasar de cuatro a veinte raciones es la evidencia del '
                 'criterio 2.1.a de Matemáticas, que se valora con una rúbrica}'),
            apl('sesiones 8 y 9', 'Bodegones y sobras',
                'con un 1-2-4, cada equipo elige un bodegón para cada receta, grafica las sobras del comedor y añade '
                'consejos contra el desperdicio. {A|Distinguir bodegones de distintas épocas y culturas es la '
                'evidencia del criterio 1.1.a de Educación Artística, que se valora con una lista de cotejo}.'),
            concl('sesiones 10 y 11', 'Sabores que llegaron a la plaza',
                  'la clase prepara con higiene una receta sin fuego para veinte y entrega el recetario al comedor'
                  ' y a la plaza',
                  '{L|Leerlo a las familias es la evidencia final del criterio 7.2.a de Lengua, que se valora con una '
                  'escala de valoración}'),
        ],
        'final': final('aportan una receta de casa y escuchan el recetario', 'el comedor', 'los puestos de la plaza',
                       'el aula y la plaza de abastos',
                       [('analógico', 'hojear un recetario como modelo'),
                        ('crítico', 'identificar compras sostenibles'),
                        ('lógico', 'pasar las recetas a veinte raciones')], T4, 'la salida a la plaza',
                       'historia y consumo responsable', andaluz='con al-Ándalus en la cocina, los bodegones de Velázquez y la lectura de Galiana'),
        'nota': '',
    },
    {
        'n': 6, 'titulo': 'Lo que guarda el albero',
        'intro': intro('Lo que guarda el albero', AREAS_LCL, 'segundo trimestre', 'quince', 'del 11 al 29 de enero',
                       'el Día Escolar de la No-violencia y la Paz (30 de enero)',
                       'Si al construir una casa en El Viso aparece algo antiguo, ¿qué hacemos con ello y quién '
                       'decide?', 'la campaña «Para y avisa», que se lanzará ante las familias y la asociación cultural '
                       'del pueblo', '16, Paz, justicia e instituciones sólidas'),
        'p1': materiales('romances de ciego, cartulinas y témperas',
                         'la hoja de cálculo para los porcentajes de la encuesta', 'visual, oral y escrito',
                         'el romance de ciego con su cartelón y el patrimonio arqueológico de La Tablada',
                         'las familias, ante las que se lanza la campaña'),
        'fases': [
            mot('sesiones 1 a 4', 'Los huesos perdidos',
                'el grupo lee el romance de ciego de los huesos perdidos y nombra con un 1-2-4 su enfado',
                'Decidir en una mesa de debate qué hacer con lo que aparece al construir y difundirlo en una campaña',
                'un Q-sort',
                'Con los lápices al centro, separa datos y opiniones, su base de orientación, y recibe a la '
                'Asociación Cultural Fuente del Sol, la actividad complementaria, que aporta lo que el aula no '
                'tiene: la voz del pueblo.'),
            expl('sesiones 5 a 7', '¿Se para la obra?',
                 'el grupo lee en la biblioteca los casos de Carmona y Sevilla, redacta la encuesta ' + MOD + ' y, con un folio '
                 'giratorio, debate «¿aparcamiento o museo?». {M|Como evidencia del criterio 4.2.a de Matemáticas, el '
                 'uso de la hoja de cálculo para hallar frecuencias y porcentajes se valora con una escala de '
                 'valoración} para retroalimentar.'),
            estr('sesiones 8 a 10', 'La mesa de debate',
                 'con la lectura compartida, el grupo explica los derechos que chocan, delibera entre taparlo, llevarlo '
                 'al museo, exponerlo o replicarlo y redacta el acuerdo',
                 '{C|Practicar la escucha activa y el lenguaje no violento es la evidencia del criterio 9.1.a de '
                 'Conocimiento del Medio, que se valora con una escala de valoración}'),
            apl('sesiones 11 a 13', 'El cartel de obra',
                'con un 1-2-4, cada equipo diseña prototipos a escala del cartel, escribe el romance que responde a la '
                'queja y ensaya el lanzamiento. {A|Participar en las viñetas del cartelón es la evidencia del criterio '
                '4.2.a de Educación Artística, que se valora con una lista de cotejo}.'),
            concl('sesiones 14 y 15', 'Para y avisa',
                  'la clase lanza la campaña ante las familias y la asociación, entrega el cartel al Ayuntamiento y el '
                  'acuerdo al Consejo Local de Infancia y Adolescencia',
                  '{L|El romance del lanzamiento es la evidencia final del criterio 3.3.a de Lengua, que se valora con '
                  'una rúbrica}',
                  '', 'el Q-sort'),
        ],
        'final': final('asisten al lanzamiento de la campaña', 'la mesa de debate', 'el Ayuntamiento',
                       'el aula y la biblioteca escolar',
                       [('crítico', 'separar datos y opiniones'), ('deliberativo', 'decidir qué hacer con los restos'),
                        ('creativo', 'escribir el romance')], T4,
                       'la llegada de la asociación',
                       'patrimonio y participación', andaluz='en el romance de ciego y en el debate sobre los restos de La Tablada'),
        'nota': 'La efeméride va como rutina en su semana, sin ejercicio en la UDP: un juego cooperativo cada día y, '
                'el viernes 29, la firma del acuerdo emocional de la Orden.',
    },
    {
        'n': 7, 'titulo': 'El tren de Los Alcores',
        'intro': intro('El tren de Los Alcores', AREAS_CMN, 'segundo trimestre', 'quince', 'del 5 al 25 de febrero',
                       'el Día de Andalucía (28 de febrero)',
                       '¿Puede una familia de El Viso sin coche trabajar o estudiar en Sevilla?',
                       'la queja «Un billete para El Viso», que se leerá en público y se registrará ante el Consorcio '
                       'de Transporte Metropolitano del Área de Sevilla', '11, Ciudades y comunidades sostenibles'),
        'p1': materiales('horarios, noticias y modelos de petición',
                         'la hoja de cálculo para contar las respuestas de la encuesta', 'visual, escrito y gráfico',
                         'el antiguo tren de la Vía Verde y la estación de Plaza de Armas',
                         'las familias, que responden desde casa la encuesta y firman la queja'),
        'fases': [
            mot('sesiones 1 a 4', 'El autobús lleno',
                'el grupo nombra con un 1-2-4 la frustración y, con los lápices al centro, analiza el horario oficial '
                'de la M-126, su base de orientación',
                'Pedir por escrito, con datos y firmas, un transporte público mejor entre El Viso y Sevilla'),
            expl('sesiones 5 a 7', 'Tras las vías del tren',
                 'el Día Internacional de la Mujer y la Niña en la Ciencia, el grupo presenta el problema a una '
                 'ingeniera por videollamada. Después sale a la Vía Verde, la actividad complementaria, '
                 'que aporta lo que el aula no tiene: el trazado del antiguo tren, y, con un folio giratorio y ' + MOD + ', lo '
                 'compara con el autobús. {A|Como evidencia del criterio 2.2.a de Educación Artística, la '
                 'comparación de las estaciones de Plaza de Armas y Santa Justa se valora con una lista de cotejo} '
                 'para retroalimentar.'),
            estr('sesiones 8 a 10', 'Los datos de la queja',
                 'con la lectura compartida, el grupo cuenta las respuestas en la hoja de cálculo y corrige con calma '
                 'los gráficos',
                 '{M|Representar en gráficos los resultados es la evidencia del criterio 5.2.a de Matemáticas, que se '
                 'valora con una escala de valoración}'),
            apl('sesiones 11 a 13', 'Un horario de refuerzo',
                'con un 1-2-4, cada equipo propone con datos un horario de refuerzo, anota en el diario del error lo '
                'corregido y recoge las firmas de las familias. {L|Los borradores de la queja son la evidencia del '
                'criterio 6.2.a de Lengua, que se valora con una rúbrica}.'),
            concl('sesiones 14 y 15', 'Un billete para El Viso',
                  'el Día de Andalucía, la clase lee la queja en público y la registra ante el Consorcio y los dos '
                  'ayuntamientos',
                  '{C|Presentar la propuesta y sus retos es la evidencia final del criterio 3.4.a de Conocimiento del '
                  'Medio, que se valora con una rúbrica}',
                  ''),
        ],
        'final': final('responden la encuesta y firman la queja', 'la lectura pública', 'el Consorcio', 'el aula y la Vía Verde',
                       [('analítico', 'analizar el horario'),
                        ('crítico', 'comprobar qué fuente es fiable'),
                        ('creativo', 'proponer un horario de refuerzo')], T4, 'la salida a la Vía Verde',
                       'memoria y transporte accesible', andaluz='en el tren de la Vía Verde, la estación de Plaza de Armas y la queja leída el Día de Andalucía'),
        'nota': 'En el colegio, el Día de Andalucía se celebra el 25 de febrero. También coincide con el Día '
                'Internacional de la Mujer y la Niña en la Ciencia (11 de febrero), que va en la exploración.',
    },
    {
        'n': 8, 'titulo': 'Las recoveras: mujeres que movieron El Viso',
        'intro': intro('Las recoveras: mujeres que movieron El Viso', AREAS_CMN, 'segundo trimestre', 'catorce',
                       'del 2 al 19 de marzo', 'el Día Internacional de la Mujer (8 de marzo)',
                       '¿Cómo vivían las recoveras y qué nos enseñan sobre la igualdad de hoy y de mañana?',
                       'un vídeo que se estrenará en su plaza, ante vecinos y visitantes', '5, Igualdad de género'),
        'p1': materiales('la canasta, dinero de mentira y la báscula',
                         'el editor de vídeo de los portátiles y un código QR junto a la escultura',
                         'visual, oral y manipulativo', 'las recoveras, su escultura y el mural de Virginia Bersabé',
                         'las familias, que cuentan desde casa el oficio de las mujeres de su familia'),
        'fases': [
            mot('sesiones 1 a 3', 'La canasta misteriosa',
                'el grupo investiga qué esconde una canasta y, con los lápices al centro, ordena la jornada de una '
                'recovera, su base de orientación',
                'Contar en un vídeo cómo vivían las recoveras a quien pasa por su plaza', 'un KPSI y un Q-sort'),
            expl('sesiones 4 a 6', 'La nieta de una recovera',
                 'el Día Internacional de la Mujer, el grupo entrevista a la nieta de una recovera, la actividad '
                 'complementaria, que aporta lo que el aula no tiene: la memoria del pueblo. Con un folio giratorio y ' + MOD + ', '
                 'reconoce en su testimonio la desigualdad de entonces. {L|Como evidencia del '
                 'criterio 10.1.a de Lengua, sus preguntas sin estereotipos se valoran con una rúbrica} para '
                 'retroalimentar.'),
            estr('sesiones 7 a 9', 'El mercado de la recovera',
                 'con los lápices al centro, el grupo compra huevos y pan con dinero de mentira y obtiene la ganancia '
                 'de un día',
                 '{M|Tantear con precios supuestos cuántas docenas comprar es la evidencia del criterio 2.2.a de '
                 'Matemáticas, que se valora con una escala de valoración}'),
            apl('sesiones 10 a 12', 'Así era, así es',
                'con un 1-2-4, cada equipo formula reglas del femenino de los oficios, reconoce con datos del paro la '
                'brecha actual y graba escenas de «así era, así es». {A|Describir la escultura de Jesús Gavira Alba es '
                'la evidencia del criterio 1.2.a de Educación Artística, que se valora con una lista de cotejo}.'),
            concl('sesiones 13 y 14', 'Mujeres que movieron El Viso',
                  'la clase monta el vídeo con su reflexión sobre la igualdad y lo estrena en la Plaza de la Recovera, '
                  'con el Ayuntamiento',
                  '{C|Ese estreno es la evidencia final del criterio 5.2.a de Conocimiento del Medio, que se valora con '
                  'una escala de valoración}',
                  '', 'el KPSI y el Q-sort'),
        ],
        'final': final('cuentan el oficio de las mujeres de su familia', 'el mercado en clase', 'el estreno en la plaza',
                       'el aula y la Plaza de la Recovera',
                       [('sistémico', 'conectar las huertas, El Viso y Sevilla'),
                        ('crítico', 'reconocer la desigualdad de entonces'),
                        ('lógico', 'obtener la ganancia de un día')],
                       T4,
                       'la llegada de la nieta', 'memoria e igualdad', andaluz='en el vídeo sobre las recoveras, su escultura y el mural de Virginia Bersabé'),
        'nota': 'Familias: tu programación no tiene una actividad con ellas en esta UDP; contar el oficio de las mujeres '
                'de su familia es propuesta mía. Hay una segunda salida: el estreno en la plaza.',
    },
    {
        'n': 9, 'titulo': 'Código rojo',
        'intro': intro('Código rojo', AREAS_MAT, 'tercer trimestre', 'quince', 'del 29 de marzo al 16 de abril',
                       'el Día Mundial de la Salud: donación de sangre y médula ósea (7 de abril)',
                       '¿Por qué hace falta sangre todos los días y cómo podemos ayudar si aún no podemos donar?',
                       'el escape room «Código rojo», al que jugarán las familias', '3, Salud y bienestar'),
        'p1': materiales('tubos de colores, col lombarda y hielo',
                         'el blog de la clase para comunicar sus resultados', 'visual, escrito y manipulativo',
                         'los datos del Servicio Andaluz de Salud sobre las donaciones',
                         'las familias, que juegan al escape room y, a la salida, pueden donar en la furgoneta de Cruz '
                         'Roja'),
        'fases': [
            mot('sesiones 1 a 4', 'Quienes nos cuidaron',
                'el grupo reconoce con un 1-2-4 cómo le cuidaron los sanitarios y, con los lápices al centro, localiza '
                'el corazón y los vasos, su base de orientación',
                'Convertir nuestros experimentos en un escape room que anime a las familias a donar', 'un Q-sort'),
            expl('sesiones 5 a 7', 'Grupos sanguíneos',
                 'con un folio giratorio y ' + MOD + ', el grupo lee qué son los grupos sanguíneos, analiza con col lombarda y yodo '
                 'muestras de mentira y comprueba con cartas quién puede dar sangre a quién. {M|Como evidencia del '
                 'criterio 3.1.a de Matemáticas, sus conjeturas sobre el grupo de cada paciente se valoran con una '
                 'escala de valoración} para retroalimentar.'),
            estr('sesiones 8 y 9', 'Del miedo a la generosidad',
                 'el Día Mundial de la Salud, una persona voluntaria de Cruz Roja da una charla, la actividad '
                 'complementaria, que aporta lo que el aula no tiene: la experiencia de la donación. Con la '
                 'lectura compartida, el grupo valora los hábitos que permiten donar',
                 '{C|Reconocer los miedos a donar es la evidencia del criterio 4.1.a de Conocimiento del Medio, que se '
                 'valora con una lista de cotejo}'),
            apl('sesiones 10 a 13', 'La sangre caduca',
                'con un 1-2-4, cada equipo mide cada cuarto de hora el hielo derretido, comunica la gráfica en el blog '
                'y produce la historia y las salas. {A|Los carteles del escape room son la '
                'evidencia del criterio 3.1.a de Educación Artística, que se valora con una lista de cotejo}.'),
            concl('sesiones 14 y 15', 'Código rojo',
                  'cada equipo guía a las familias por su sala del escape room y la clase informa de la donación con '
                  'Cruz Roja',
                  '{L|Leerles la historia del escape room es la evidencia final del criterio 4.1.a de Lengua, que se '
                  'valora con una escala de valoración}',
                  '', 'el Q-sort'),
        ],
        'final': final('juegan al escape room y, a la salida, pueden donar en la furgoneta de Cruz Roja', 'la sala de usos múltiples', 'Cruz Roja',
                       'el aula y la biblioteca escolar',
                       [('analítico', 'analizar las muestras'), ('práctico', 'medir el hielo derretido'),
                        ('creativo', 'producir la historia y las salas')], T4, 'la charla de Cruz Roja',
                       'ciencia y generosidad', andaluz='de forma indirecta en los datos del Servicio Andaluz de Salud sobre las donaciones'),
        'nota': 'La cultura andaluza es indirecta en la figura 11 de tu programación; no hay un ejercicio con ella '
                'en la secuencia de la UDP.',
    },
    {
        'n': 10, 'titulo': 'Leyendas en la onda',
        'intro': intro('Leyendas en la onda', AREAS_LCL, 'tercer trimestre', 'diez', 'del 19 al 30 de abril',
                       'el Día Internacional del Libro (23 de abril)',
                       '¿Cómo se cuenta una leyenda a quien no puede ver dónde pasó?',
                       'cinco audiocuentos de leyendas de Sevilla, que se regalarán a la Organización Nacional de '
                       'Ciegos Españoles', '4, Educación de calidad'),
        'p1': materiales('una radio antigua y micrófonos',
                         'el editor de audio de los portátiles para transformar las voces', 'oral, sonoro y escrito',
                         'el «Canto a Andalucía», de Manuel Machado, y la «Baladilla de los tres ríos», de Lorca',
                         'las familias, que participan desde casa con una leyenda que se cuente en cada una'),
        'fases': [
            mot('sesiones 1 a 3', 'La radio antigua',
                'el grupo nombra con un 1-2-4 la vergüenza de oír su voz y, con la lectura compartida, graba a coro el '
                '«Canto a Andalucía», su base de orientación',
                'Contar con nuestra voz las leyendas de Sevilla a quien no puede ver sus lugares'),
            expl('sesiones 4 y 5', 'Por los lugares de las leyendas',
                 'el grupo recorre el centro histórico de Sevilla, la actividad complementaria, que aporta lo que el '
                 'aula no tiene: los lugares y los sonidos de cada leyenda. Con un folio giratorio y ' + MOD + ', comprueba con el '
                 'reloj sus estimaciones y produce su guion el Día Internacional del Libro. {L|Como evidencia del '
                 'criterio 8.2.a de Lengua, la descripción de su lugar para quien no puede verlo se valora con una '
                 'rúbrica} para retroalimentar.'),
            estr('sesiones 6 y 7', 'Efectos con objetos',
                 'con los lápices al centro, el grupo compara las culturas de las leyendas y estima cuánto durará cada '
                 'parte de su audiocuento',
                 '{A|Producir con objetos los efectos de su audiocuento es la evidencia del criterio 3.1.a de '
                 'Educación Artística, que se valora con una rúbrica}'),
            apl('sesiones 8 y 9', 'En la onda',
                'con un 1-2-4, cada equipo graba su audiocuento en la radio escolar, transforma las voces con efectos y '
                'lo edita completo. {M|Comprobar que dura unos cinco minutos es la evidencia del criterio 5.1.a de '
                'Matemáticas, que se valora con una escala de valoración}.'),
            concl('sesión 10', 'Leyendas a oscuras',
                  'la clase estrena los audiocuentos a oscuras en la biblioteca, con las familias',
                  '{C|Entregarlos a la Organización Nacional de Ciegos Españoles y a Radio Alcores es la evidencia '
                  'final del criterio 8.1.a de Conocimiento del Medio, que se valora con una lista de cotejo}'),
        ],
        'final': final('aportan una leyenda de casa y asisten al estreno a oscuras', 'la radio escolar', 'Radio Alcores',
                       'el aula y el centro de Sevilla',
                       [('analítico', 'interpretar el «Canto a Andalucía»'),
                        ('práctico', 'estimar los tiempos de la ruta'), ('creativo', 'transformar las voces')],
                       T4,
                       'la salida a Sevilla', 'literatura e inclusión', andaluz='en el «Canto a Andalucía», de Manuel Machado, y en las leyendas de Sevilla', parejas=False),
        'nota': 'Tu programación añade la meta 10.2 del ODS 10, sobre la inclusión de todas las personas. Esta UDP no '
                'tiene trabajo por parejas.',
    },
    {
        'n': 11, 'titulo': 'Detectives de bulos',
        'intro': intro('Detectives de bulos', AREAS_LCL, 'tercer trimestre', 'quince', 'del 3 al 24 de mayo',
                       'el Día Internacional contra el Acoso y el Ciberacoso (2 de mayo)',
                       '¿Cómo sabemos si lo que nos llega por el móvil es verdad, y qué hacemos si se usa para hacer '
                       'daño?', 'una guía de bolsillo y unos videotutoriales, que se presentarán en un taller con '
                       'mayores y familias', '16, Paz, justicia e instituciones sólidas'),
        'p1': materiales('bulos reales y gráficos de noticias', 'Maldita y Newtral para contrastar bulos',
                         'visual, escrito y audiovisual', '[elemento andaluz: en tu programación está «por elegir»]',
                         'las familias, que reciben la guía el Día Internacional de las Familias'),
        'fases': [
            mot('sesiones 1 a 5', '¿Verdad o bulo?',
                'el grupo lee un caso de ciberacoso, nombra con un 1-2-4 su desconfianza y, con los lápices al centro, '
                'traduce a números «el doble», su base de orientación',
                'Enseñar a las familias y a los mayores a detectar bulos y estafas y a actuar ante el ciberacoso',
                'un Q-sort'),
            expl('sesiones 6 a 9', 'Detectives de la información',
                 'con un folio giratorio y ' + MOD + ', el grupo prepara sus preguntas para los periodistas de Doce TV, la '
                 'televisión local, cuya llegada es la actividad complementaria, que aporta lo que el aula no tiene: '
                 'el oficio de quienes hacen las noticias. Después rastrea el origen de una foto viral. {L|Como '
                 'evidencia del criterio 6.1.a de Lengua, desmontar «Euromitos» el Día de Europa se valora con una '
                 'rúbrica} para retroalimentar.'),
            estr('sesiones 10 a 12', 'El detector de bulos',
                 'con la lectura compartida, el grupo detecta gráficos engañosos, calcula cuánto piden las estafas y '
                 'expresa en porcentajes los datos de la guía',
                 '{C|Diseñar el detector de bulos como un algoritmo es la evidencia del criterio 3.2.a de Conocimiento '
                 'del Medio, que se valora con una lista de cotejo}'),
            apl('sesiones 13 y 14', 'Videotutoriales',
                'con un 1-2-4, cada equipo escribe y graba su videotutorial y prueba la guía con otra clase. {A|Buscar '
                'en la biblioteca imágenes libres para la guía es la evidencia del criterio 2.1.a de Educación '
                'Artística, que se valora con una lista de cotejo}.'),
            concl('sesión 15', 'Detectives de bulos',
                  'la clase ofrece el taller a los mayores y entrega la guía y los videotutoriales a Doce TV, que los '
                  'emite',
                  '{M|Explicar a los mayores los números de las estafas es la evidencia final del criterio 6.1.a de '
                  'Matemáticas, que se valora con una lista de cotejo}', instr='el Q-sort'),
        ],
        'final': final('reciben la guía y el taller el Día Internacional de las Familias', 'la prueba con otra clase', 'Doce TV',
                       'el aula y la biblioteca escolar',
                       [('crítico', 'contrastar un bulo'),
                        ('lógico', 'diseñar el detector'),
                        ('creativo', 'escribir los videotutoriales')], T4, 'la llegada de Doce TV',
                       'medios y convivencia', andaluz='de forma indirecta en la leyenda de Los Ahoras, del escritor malagueño Sorialez, que guía la misión'),
        'nota': 'Pendiente en tu programación: el elemento andaluz está «por elegir» (en el párrafo final va la forma '
                'indirecta de tu programación, la leyenda de Los Ahoras), y el Centro de Participación '
                'Activa de mayores y el Plan Director, «por comprobar»; por eso no los nombro. También coinciden el '
                'Día de Europa (9 de mayo; en el colegio, el 11) y el Día Internacional de las Familias (15 de mayo; '
                'en el colegio, el 14). En el colegio, la efeméride principal se celebra el 3 de mayo.',
    },
    {
        'n': 12, 'titulo': 'El agua que no vemos',
        'intro': intro('El agua que no vemos', AREAS_CMN, 'tercer trimestre', 'quince',
                       'del 25 de mayo al 14 de junio',
                       'el Día del Medio Ambiente (5 de junio) y el Día de la Memoria Histórica y Democrática (14 de '
                       'junio)', '¿Por qué no podemos beber el agua que tenemos bajo los pies?',
                       'la campaña «El agua que no vemos», con un manifiesto para el Ayuntamiento y Aguas del Huesna',
                       '6, Agua limpia y saneamiento'),
        'p1': materiales('el cántaro y tiras de nitratos',
                         'Canva para crear los carteles con los lemas', 'visual, escrito y manipulativo',
                         'los refranes y las coplas del agua',
                         'las familias, que participan desde casa con los refranes de los abuelos y una muestra de su '
                         'agua'),
        'fases': [
            mot('sesiones 1 a 5', 'El cántaro de la abuela',
                'el grupo nombra con un 1-2-4 su preocupación y, con la lectura compartida, convierte en lemas los '
                'refranes recogidos en casa, su base de orientación',
                'Descubrir por qué no bebemos el agua del pueblo y pedir que se proteja'),
            expl('sesiones 6 a 8', 'Un acuífero en una botella',
                 'con los lápices al centro y ' + MOD + ', el grupo realiza el experimento del acuífero en una botella con pozo y '
                 'comprueba cuántas veces superan el límite los nitratos. {C|Como evidencia del criterio 2.3.a de '
                 'Conocimiento del Medio, la medida con tiras de los nitratos del agua de casa se valora con una '
                 'escala de valoración} para retroalimentar.'),
            estr('sesiones 9 y 10', 'La Fuente de La Muela',
                 'el Día del Medio Ambiente, el grupo sale a la Fuente de La Muela, la actividad complementaria, que '
                 'aporta lo que el aula no tiene: el lugar donde bebía el pueblo hace siglos. Con un folio giratorio, '
                 'toma muestras y mide cuánta agua sale',
                 '{M|Comprobar si La Muela daría agua al pueblo es la evidencia del criterio 2.3.a de Matemáticas, que '
                 'se valora con una escala de valoración}'),
            apl('sesiones 11 a 13', 'Cartas y manifiesto',
                'con un 1-2-4, cada equipo comunica a cada familia el resultado de su agua, crea en Canva los carteles '
                'y escribe el manifiesto. {L|Revisar entre iguales el manifiesto es la evidencia del criterio 9.2.a de '
                'Lengua, que se valora con una rúbrica}.'),
            concl('sesiones 14 y 15', 'El agua que no vemos',
                  'la clase presenta la campaña a las familias con coplas del agua y entrega el manifiesto al '
                  'Ayuntamiento y a Aguas del Huesna',
                  '{A|Expresar sus emociones ante el Canal de los Presos el Día de la Memoria Histórica y Democrática '
                  'es la evidencia final del criterio 2.3.a de Educación Artística, que se valora con una lista de '
                  'cotejo}'),
        ],
        'final': final('aportan los refranes de los abuelos y una muestra de su agua', 'el experimento', 'Aguas del Huesna', 'el aula y La Muela',
                       [('analítico', 'aclarar las ordenanzas del agua'),
                        ('lógico', 'comparar los nitratos'), ('creativo', 'crear los carteles')],
                       T4,
                       'la salida a La Muela', 'historia y cuidado del agua', andaluz='en los refranes, las coplas y el cántaro de las cantareras'),
        'nota': 'En el colegio, el Día del Medio Ambiente se celebra el 4 de junio.',
    },
]


# ----------------------------------------------------------------------------------------------- tablas fijas
DUA_FIJO = {
    'cab': ['Fase', 'Principio', 'Pauta', 'Cómo aparece, igual en las doce'],
    'anchos': [4.0, 3.9, 4.0, 5.1],
    'negrita_col0': True,
    'filas': [
        ['Motivación y activación', 'Representación', '3.1 «Conectar el conocimiento previo con el nuevo aprendizaje»',
         '«…, que activa lo que ya sabe (principio de representación del Diseño Universal para el Aprendizaje, en '
         'adelante DUA, pauta 3.1: …)»'],
        ['Exploración', 'Acción y expresión',
         '5.3 «Desarrollar fluidez con apoyo gradual para la práctica y el desempeño»',
         '«… y tras el modelado de la docente (principio de acción y expresión del DUA, pauta 5.3: …)»'],
        ['Estructuración', 'Compromiso', '8.2 «Optimizar el desafío y el apoyo»',
         '«…, con una plantilla en tres niveles de ayuda (principio de compromiso del DUA, pauta 8.2: …) y el apoyo '
         'del profesorado de Pedagogía Terapéutica dentro del aula»'],
        ['Aplicación', 'Acción y expresión', '4.1 «Variar y respetar los métodos de respuesta, navegación y movimiento»',
         '«…, con más tiempo para quien lo necesite (principio de acción y expresión del DUA, pauta 4.1: …)»'],
        ['Conclusión y difusión', 'Compromiso', '7.2 «Optimizar la relevancia, el valor y la autenticidad»',
         '«…, un reto real y con público (principio de compromiso del DUA, pauta 7.2: …)»'],
        ['Conclusión: la reflexión', 'Compromiso', '9.3 «Promover la reflexión individual y colectiva»',
         '«… reflexiona con el mural de las emociones y la escalera de la metacognición (principio de compromiso del '
         'DUA, pauta 9.3: …)»'],
    ],
    'fondos': ['EAE1F2', 'DDEBF7', 'E2EFD9', 'DDEBF7', 'E2EFD9', 'E2EFD9'],
}

VISTAZO = {
    'cab': ['UDP', 'Situación de aprendizaje', 'Sesiones', 'Efeméride', 'Objetivo de Desarrollo Sostenible'],
    'anchos': [1.6, 4.3, 2.4, 4.8, 3.9],
    'filas': [
        ['1', 'Donde anidan los Ahoras', '10', 'Día Mundial de la Salud Mental', '15 Vida de ecosistemas terrestres'],
        ['2', 'Hecho en El Viso', '14', 'Día de la Empresa Andaluza', '8 Trabajo decente y crecimiento económico'],
        ['3', 'Al compás de El Viso', '12', 'Día del Flamenco', '11 Ciudades y comunidades sostenibles'],
        ['4', 'Fuego en el campo', '12', 'Día de la Bandera Andaluza', '13 Acción por el clima'],
        ['5', 'Sabores que llegaron a la plaza', '11', 'Día de la Lectura en Andalucía',
         '12 Producción y consumo responsables'],
        ['6', 'Lo que guarda el albero', '15', 'Día Escolar de la No-violencia y la Paz',
         '16 Paz, justicia e instituciones sólidas'],
        ['7', 'El tren de Los Alcores', '15', 'Día de Andalucía', '11 Ciudades y comunidades sostenibles'],
        ['8', 'Las recoveras: mujeres que movieron El Viso', '14', 'Día Internacional de la Mujer',
         '5 Igualdad de género'],
        ['9', 'Código rojo', '15', 'Día Mundial de la Salud: donación de sangre y médula ósea', '3 Salud y bienestar'],
        ['10', 'Leyendas en la onda', '10', 'Día Internacional del Libro', '4 Educación de calidad'],
        ['11', 'Detectives de bulos', '15', 'Día Internacional contra el Acoso y el Ciberacoso',
         '16 Paz, justicia e instituciones sólidas'],
        ['12', 'El agua que no vemos', '15', 'Día del Medio Ambiente y Día de la Memoria Histórica y Democrática',
         '6 Agua limpia y saneamiento'],
    ],
}

TITULO_FIJO = 'El DUA fijo y las doce de un vistazo'


def titulo_udp(u):
    return 'UDP %d · %s' % (u['n'], u['titulo'])


INDICE = [TITULO_FIJO] + [titulo_udp(u) for u in UDP]


# ----------------------------------------------------------------------------------------------- escritura
def plano(texto):
    """Texto sin marcas, para contar palabras."""
    return MARCA.sub(lambda m: m.group(1) or m.group(3) or m.group(4), texto)


def texto_fase(f):
    return f[0] if isinstance(f, tuple) else f


def palabras(texto):
    return len(PALABRA.findall(plano(texto)))


def escribe(p, texto):
    pos = 0
    for m in MARCA.finditer(texto):
        if m.start() > pos:
            run(p, texto[pos:m.start()])
        if m.group(1):
            run(p, m.group(1), b=True, color=OSCURO)
        elif m.group(2):
            run(p, m.group(3), color=COLOR[m.group(2)], b=m.group(2) != 'D')
        else:
            run(p, '[' + m.group(4) + ']', b=True, color=HUECO)
        pos = m.end()
    if pos < len(texto):
        run(p, texto[pos:])


def parrafo(h, texto, antes=0, despues=8):
    p = h.par()
    formato(p, antes=antes, despues=despues, jc='j')
    escribe(p, texto)
    return p


def portada(h):
    p = h.par()
    formato(p, antes=60, despues=6, jc='c')
    run(p, 'SUPUESTOS PRÁCTICOS · EDUCACIÓN PRIMARIA · ANDALUCÍA 2027', b=True, color='666666')
    p = h.par()
    formato(p, antes=24, despues=6, jc='c')
    run(p, 'Doce secuencias didácticas de ejemplo', b=True, tam=30, color=OSCURO)
    p = h.par()
    formato(p, despues=6, jc='c')
    run(p, 'Una por cada unidad de programación de tu programación (versión 35)', color='444444')
    p = h.par()
    formato(p, despues=30, jc='c')
    run(p, VERSION, i=True, color='444444')
    c = h.caja(None, 'FAFAFA', borde='BFBFBF')
    p = h.par(c)
    formato(p, despues=4)
    run(p, 'CÓMO ESTÁN HECHAS', b=True, color='404040')
    puntos = [
        'Cada una tiene la introducción del 4.2 (nombre de la situación de aprendizaje, sesiones, efeméride y Objetivo '
        'de Desarrollo Sostenible) y la secuencia del 4.2.3, con la estructura de tu plantilla: materiales; cinco '
        'fases; y el párrafo «En conjunto».',
        'Tres evidencias, como en tu plantilla: en la exploración, para retroalimentar; en la estructuración; y en la '
        'conclusión, la final. Cada una con el criterio, el ejercicio y el instrumento de tu programación. La de la '
        'cuarta área va de reserva, en gris, por si el supuesto es de esa área.',
        'El DUA en cada actividad, siempre el mismo y con su principio: 3.1 en la motivación, 5.3 en la exploración, '
        '8.2 en la estructuración, 4.1 en la aplicación, y 7.2 y 9.3 en la conclusión.',
        'El párrafo final dice cómo intervienen las familias, la actividad complementaria y la cultura andaluza, esta '
        'con la figura 11 de tu programación. Para no repetirlas, las familias y la cultura andaluza ya no van en el '
        'primer párrafo.',
        'Todo sale de tu programación, menos los nombres de las actividades, entre comillas, la frase de lo que aporta '
        'la actividad complementaria y la actividad de las familias de las UDP 3, 4 y 8, que son míos. Las notas '
        'grises, debajo de cada una, avisan de lo que falta o de lo que he dejado fuera.',
    ]
    for t in puntos:
        p = h.par(c)
        formato(p, sangria=0.5, colgante=0.45, despues=3)
        run(p, '•\t')
        run(p, t)
    p = h.par(c)
    formato(p, antes=4, despues=3)
    run(p, 'Colores: ', b=True)
    for clave, nombre in (('C', 'Conocimiento del Medio'), ('L', 'Lengua'), ('M', 'Matemáticas'),
                          ('A', 'Educación Artística')):
        run(p, nombre, b=True, color=COLOR[clave])
        run(p, ', ')
    run(p, 'cada evidencia en el color de su área; ')
    run(p, 'el DUA', color=COLOR['D'])
    run(p, ', en morado.')


def indice(h, paginas):
    p = h.par()
    formato(p, despues=10, salto=True)
    run(p, 'Índice', b=True, tam=TAM_TITULO, color=OSCURO, letra=FUENTE_TITULO)
    for texto in INDICE:
        p = h.par()
        formato(p, despues=4)
        p.paragraph_format.tab_stops.add_tab_stop(Cm(h.ancho), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        run(p, texto)
        run(p, '\t' + str(paginas.get(texto, '00')))


def secuencia(h, u):
    h.titulo(titulo_udp(u))
    h.hueco(None, 'Introducción · 4.2')
    parrafo(h, u['intro'])
    h.hueco(None, 'Secuencia didáctica · 4.2.3')
    parrafo(h, u['p1'])
    reserva = None
    for f in u['fases']:
        if isinstance(f, tuple):
            f, reserva = f
        parrafo(h, f)
    parrafo(h, u['final'])
    n_intro = palabras(u['intro'])
    n_sec = palabras(' '.join([u['p1']] + [texto_fase(f) for f in u['fases']] + [u['final']]))
    p = h.par()
    formato(p, antes=2, despues=2)
    run(p, 'Palabras: introducción, %d; secuencia, %d; en total, %d.' % (n_intro, n_sec, n_intro + n_sec),
        i=True, color=NOTA)
    if reserva:
        area = {'C': 'Conocimiento del Medio', 'L': 'Lengua', 'M': 'Matemáticas', 'A': 'Educación Artística'}
        p = h.par()
        formato(p, despues=2, jc='j')
        run(p, 'De reserva, si el supuesto es de %s, añade al final de la aplicación: '
            % area[reserva[1]], i=True, color=NOTA)
        escribe(p, reserva + '.')
    if u['nota']:
        p = h.par()
        formato(p, despues=2, jc='j')
        run(p, 'Ojo: ' + u['nota'], i=True, color=NOTA)
    return n_intro, n_sec


def construye(paginas=None):
    h = Hoja()
    portada(h)
    indice(h, paginas or {})
    h.titulo(TITULO_FIJO)
    h.hueco(None, 'El DUA, el mismo en las doce secuencias')
    h.tabla(None, DUA_FIJO)
    p = h.par()
    formato(p, despues=8, jc='j')
    run(p, 'Fondo morado, principio de representación; azul, acción y expresión; verde, compromiso. Son las pautas '
           'de las actividades de tu programación (pautas 3, 5, 8, 4 y 9) y la 7.2 de tus supuestos. Solo queda fuera '
           'la de la base de orientación, la 6.2, «Planificar y anticipar desafíos»: si te sobra tiempo, ponla en la '
           'motivación, junto a la base de orientación.', i=True, color=NOTA)
    h.hueco(None, 'Las doce de un vistazo')
    h.tabla(None, VISTAZO)
    cuentas = [secuencia(h, u) for u in UDP]
    h.doc.core_properties.title = 'Doce secuencias didácticas de ejemplo, versión 2'
    h.doc.core_properties.author = ''
    h.doc.save(SALIDA)
    return cuentas


def paginas_del_indice():
    tmp = tempfile.mkdtemp()
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, SALIDA],
                   capture_output=True, check=False)
    pdf = os.path.join(tmp, os.path.basename(SALIDA).replace('.docx', '.pdf'))
    pags = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
    res = {}
    for texto in INDICE:
        for k, pagina in enumerate(pags[2:], start=3):
            if P._titulo_en(pagina, texto):
                res[texto] = k
                break
    return res


def main():
    construye()
    paginas = paginas_del_indice()
    cuentas = construye(paginas)
    print(SALIDA)
    for texto in INDICE:
        print('  ', paginas.get(texto, '¿?'), texto)
    for u, (a, b) in zip(UDP, cuentas):
        print('   UDP %2d: introducción %3d, secuencia %3d, total %3d' % (u['n'], a, b, a + b))


if __name__ == '__main__':
    main()
