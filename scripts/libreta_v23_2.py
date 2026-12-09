# -*- coding: utf-8 -*-
"""Libreta mágica 2.3.2 (9 de diciembre de 2026).

Parte de libreta-magica/Libreta_magica_v22_2.docx (no se toca), aplica todo lo de la v23 (libreta_v23.py, que no se
toca: este script la importa) y añade lo que pidió Gem después de recibirla:
  1. el tiempo: el supuesto entero, del 1 al 6, en 135 minutos (2 h 15 min). Nada queda «aparte»: cada apartado tiene
     sus minutos (79 hasta la secuencia y 31 después) y la tabla de reparto suma el supuesto entero (unas 3.300
     palabras);
  2. sin siglas en lo que se estudia: la chuleta, las tablas de las Novedades y las plantillas (opciones_plantillas_4.py)
     llevan los nombres completos, y hay una tabla de siglas con dónde se define cada una en el examen;
  3. ejemplos por bloque (general, Lengua, Matemáticas, Conocimiento del Medio y Educación Artística) en las Novedades,
     en las tablas de frases, marco normativo y autores, y en la chuleta.
Uso:  python3 scripts/libreta_v23_2.py
"""
import copy
import os
import sys

from docx import Document
from docx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import libreta_v23 as L  # noqa: E402
import opciones_plantillas_4 as O4  # noqa: E402

L.O3 = O4                                   # las plantillas, reglas y opciones de la versión 2.3.2
SALIDA = os.path.join(L.RAIZ, 'libreta-magica', 'Libreta_magica_v23_2.docx')
R, texto, reemplaza_en, fila = L.R, L.texto, L.reemplaza_en, L.fila_por_primera_celda

LECTURA = ('Instrucciones de 21 de junio de 2023, de la Viceconsejería de Desarrollo Educativo y Formación Profesional, '
           'sobre el tratamiento de la lectura para el despliegue de la competencia en comunicación lingüística en '
           'Educación Primaria y Educación Secundaria Obligatoria')
MATEMATICAS = ('Instrucciones de 18 de junio de 2024, de la Viceconsejería de Desarrollo Educativo y Formación '
               'Profesional, sobre las medidas para el fomento del razonamiento matemático a través del planteamiento y '
               'la resolución de retos y problemas')
BIBLIOTECAS = ('Instrucciones de 10 de septiembre de 2025, sobre la organización y funcionamiento de las bibliotecas '
               'escolares (título por comprobar)')
DIGITAL = ('Orden de 29 de marzo de 2021, por la que se establecen los marcos de la Competencia Digital en el sistema '
           'educativo no universitario de la Comunidad Autónoma de Andalucía')
AREAS = 'bloque de áreas (Lengua, Matemáticas, Conocimiento del Medio y Educación Artística)'


# ============================================================================================ tablas de las novedades
L.GENERALES = [
    '**Tiempo.** El supuesto entero, del 1 al 6, se escribe en 135 minutos (2 horas y 15 minutos): 5 de lectura, 9 de '
    'borrador, 3 de identificación e índice, 110 de redacción y 8 de revisión. De los 110, 79 son hasta la secuencia y '
    '31 para 4.2.4, 4.2.5, 5 y 6. Nada queda «aparte». Minutos de cada apartado: Parte I, C.1.',
    '**Extensión.** Como máximo 2.600 palabras hasta el final de la secuencia (se cuenta hasta «4.2.4. Atención a la '
    'diversidad»); con lo que va después, el supuesto entero tiene unas 3.300. Reparto medido en los ocho supuestos: '
    'Parte I, C.',
    '**Siglas.** En lo que se estudia, nombres completos. En el examen, cada sigla se escribe la primera vez con su '
    'nombre completo y «(en adelante, …)», y cada norma, con su título completo. Dónde se define cada una: tabla de '
    'siglas, justo debajo.',
    '**Autores.** Ninguno anterior a 2018. Las frases célebres van sin año. Un solo autor en la introducción y dos en '
    'el marco teórico.',
    '**Normas y enunciados.** Solo los de tus temas: nada de «cosas raras».',
    '**Estilo.** Impersonal («se reserva», «se presenta»); se evitan «aunque» y «pero»; «alumnado», no «hijos e '
    'hijas»; «Antes,» en lugar de «Antes de empezar,»; sin ristras de siglas.',
    '**Reciclar.** La frase célebre, el dato, el autor del tema y el marco se repiten de un supuesto a otro del mismo '
    'bloque: se estudian una vez (Ejemplos por bloque, más abajo).',
    '**Si algo de las partes I a IV contradice esta sección, manda esta sección.** Las fichas de la Parte III conservan '
    'autores anteriores a 2018, autores de atención a la diversidad en el apartado 3 y códigos de Rafa (T2, C8…): no se '
    'usan así.',
]

L.FRASES = [
    ['General, tema 1', '«La infancia tiene maneras de ver…» (Rousseau)', '—', 'Papalia y Martorell (2021)',
     '2.1.a (y Ley de Educación de Andalucía, 4.1.a)'],
    ['General, tema 2', '«Ningún viento es favorable…» (Séneca)', '—', 'López (2020)', '2.1.c'],
    ['General, tema 6', '«Damos forma a nuestras herramientas…» (John Culkin)', 'UNESCO (2024): sesgos de género de la '
     'inteligencia artificial', 'Gómez (2026)', '2.1.l y 1.l'],
    ['Lengua (temas 14, 15 y 16)', '«El lenguaje es el vestido del pensamiento» (Samuel Johnson)',
     'PIRLS 2021: España, 521; Unión Europea, 528; OCDE, 533; Andalucía, 523', 'Cassany et al. (2019)', '16.2'],
    ['Lengua oral (tema 17)', '«Las personas saben hablar más o menos en el mismo sentido en que las arañas saben tejer '
     'sus telas» (Steven Pinker)', 'PIRLS 2021', 'Cassany et al. (2019)', '16.2'],
    ['Comunidad (tema 18)', '«Ningún aprendizaje significativo puede ocurrir sin una relación significativa» (James P. '
     'Comer)', 'PIRLS 2021', 'Cassany et al. (2019)', '91.1'],
    ['Matemáticas (temas 20 a 25)', '«El libro de la naturaleza está escrito en lengua matemática» (Galileo; nueva) o la '
     'que se atribuye a Piaget sobre descubrir por uno mismo (de tu libreta)', 'TIMSS 2023: España, 498 en matemáticas '
     '(502 en 2019); compruébalo', 'Alsina (2019)', '16.2 (el cálculo) o 17.g'],
    ['Conocimiento del Medio (temas 7 a 11)', '«La historia es testigo de los tiempos, luz de la verdad, vida de la '
     'memoria, maestra de la vida» (Cicerón) o el sentido del asombro (Rachel Carson); nuevas', 'TIMSS 2023: España, '
     '504 en ciencias (511 en 2019); compruébalo', 'Jiménez (2022), Granados (2021) o Arias y Egea (2022)',
     '16.2 (nociones de la cultura) o 19.2'],
    ['Educación Artística (temas 12 y 13)', '«El arte no reproduce lo visible, sino que hace visible» (Paul Klee; tu '
     'tema 12)', '— (se pasa a la pregunta)', 'Blanco y Cidrás (2022)', '16.2 (sentido artístico, creatividad y '
                                                                        'afectividad)'],
]

L.MARCO = [
    ['Lengua o cualquier propuesta con lectura', 'Artículo 2 (competencias clave)', 'Artículo 7.3 con las áreas '
     'transversales (y, si es andaluz, artículo 5, ñ u o)', LECTURA + ': «el alumnado pasa de aprender a leer a '
                                                                     'aprender leyendo»'],
    ['Lengua oral', 'Artículo 6.3 (expresión oral en todas las áreas)', 'Artículo 5 (letra ñ) y artículo 7.3',
     LECTURA + ': tertulias, clubes y debates en el tiempo de lectura'],
    ['Biblioteca', 'Artículo 2', 'Artículo 7.3', BIBLIOTECAS],
    ['Matemáticas', 'Artículo 2', 'Artículo 7.3', MATEMATICAS + ', con sus siete pasos heurísticos'],
    ['Conocimiento del Medio', 'Artículo 2', 'Artículo 7.3 (y artículo 5, o, si es patrimonio andaluz)',
     O4.ORDEN_31 + ', anexo II del área (no tiene instrucciones propias; con lectura, las de lectura)'],
    ['Educación Artística', 'Artículo 2', 'Artículo 7.3 (y artículo 5, o)', O4.ORDEN_31 + ', anexo II: que el '
     'alumnado conozca y disfrute las manifestaciones artísticas de su entorno (tu tema 12)'],
    ['Bloque general, sin lectura ni problemas (tema 1)', 'Sin artículo: el currículo estatal', 'Artículo 7.3',
     O4.ORDEN_31 + ', artículo 3 (situaciones que integren las áreas)'],
    ['Bloque general, currículo (tema 2)', 'Artículo 11.1 (qué es el currículo)', 'Artículo 7.3',
     O4.ORDEN_31 + ', anexo II'],
    ['Digital (tema 6)', 'Artículo 2', 'Artículo 7.3 y artículo 5 (letra o)', DIGITAL],
]

L.AUTORES = [
    ['General', '1 y 2', 'Papalia y Martorell (2021)', 'Desarrollo físico, cognitivo y psicosocial interrelacionado; '
     'quinto, operaciones concretas', 'Desarrollo humano (14.ª ed.). McGraw-Hill'],
    ['General', '1', 'López (2020)', 'El currículo, elemento clave; enfoque competencial: movilizar antes que acumular',
     'El currículo y la educación en el siglo XXI. Narcea'],
    ['General', '1', 'Gómez (2026)', 'Cuestionar, comprender e integrar la inteligencia artificial para enseñar a '
     'usarla de forma crítica', 'Inteligencia artificial y profesorado. Narcea'],
    ['General y áreas', '3', 'Sánchez y Ariza (2026)', 'La conexión del aula con la vida: el alumnado comprende para '
     'qué sirve lo que estudia', 'El enfoque integrado en educación. Narcea (tu tema 12; bibliografía de los temas 2, 7, '
     '12 y 20)'],
    ['General', '1', 'UNESCO (2024)', 'Dato: los grandes modelos de lenguaje reproducen sesgos de género',
     'Challenging systematic prejudices. UNESCO'],
    ['Lengua', '1', 'Cassany, Luna y Sanz (2019)', 'La lengua va más allá de leer y escribir: permite interpretar el '
     'mundo y sienta las bases del aprendizaje permanente', 'Enseñar lengua. Graó'],
    ['Lengua', '3', 'Fabregat, Sánchez y Jódar (2023)', 'El lenguaje, herramienta de pensamiento y de construcción del '
     'conocimiento', 'Didáctica de la lengua y la literatura: Diez temas actuales. Graó'],
    ['Matemáticas', '1 (o 3)', 'Alsina (2019)', 'Itinerario de los contextos informales (vida cotidiana, materiales '
     'manipulativos, juegos) a los formales (lo gráfico y lo simbólico)', 'Itinerarios didácticos para la enseñanza de '
     'las matemáticas (6-12 años); la editorial, en tu tema'],
    ['Matemáticas', '1', 'TIMSS 2023', 'Dato: España, 498 en matemáticas en cuarto (502 en 2019); compruébalo',
     'Informe español de TIMSS 2023. Ministerio de Educación'],
    ['Conocimiento del Medio', '1 (o 3)', 'Jiménez (2022)', 'Enseñar ciencias construyendo y revisando modelos (idea '
     'a partir del título)', 'Modelizar en las clases de ciencias: Actividades y recursos útiles para la enseñanza y '
                             'aprendizaje con modelos'],
    ['Conocimiento del Medio', '1', 'Granados (2021)', 'La geografía para un mundo sostenible (idea a partir del '
     'título)', 'Enseñar y aprender geografía para un mundo sostenible'],
    ['Conocimiento del Medio', '1', 'Arias y Egea (2022)', 'Didáctica de la geografía y la historia (idea a partir del '
     'título)', 'Didáctica de Geografía e Historia en Educación Primaria. Síntesis'],
    ['Educación Artística', '1', 'Blanco y Cidrás (2022)', 'El dibujo, lenguaje espontáneo para jugar, crear y '
     'compartir la mirada sobre el mundo (tu tema 12)', 'Dibujar el mundo: Jugar, crear, compartir. Octaedro'],
    ['Educación Artística', '1 o 3', 'Jové (2025)', 'Proyectos de indagación con prácticas artísticas contemporáneas '
     '(tu tema 12)', 'Hilos y artes: Proyectos de aprendizaje y de vida. Octaedro'],
    ['Comunes', '3', 'Moya y Luengo (2023)', 'Las situaciones de aprendizaje integran todos los elementos del currículo',
     'Desarrollo curricular LOMLOE: Teoría y práctica. Grupo Anaya'],
    ['Comunes', '4.2.2', 'Vergara (2021)', 'Aprendizaje basado en proyectos', 'Un aula, un proyecto. Narcea'],
    ['Comunes', '4.2.2', 'Batlle (2020)', 'Aprendizaje-servicio: «compromiso social en acción»',
     'Aprendizaje-servicio. Santillana'],
    ['Comunes', '4.2.2', 'Prieto-Andreu et al. (2022)', 'Gamificación: motivación y rendimiento',
     'Revista Electrónica Educare, 26(1)'],
    ['Comunes', '4.2.2', 'Basilotta y García (2023)', 'Metodologías activas con tecnologías digitales',
     'Metodologías activas aplicando tecnologías digitales. Narcea'],
    ['Comunes', '4.2.2', 'Alonso et al. (2024)', 'Técnicas cooperativas (lápices al centro, folio giratorio, 1-2-4)',
     'El desafío del aprendizaje cooperativo en la Universidad. Narcea'],
    ['Comunes', '4.2.4', 'CAST (2024)', 'Diseño Universal para el Aprendizaje, versión 3.0: principios y pautas',
     'Universal Design for Learning Guidelines version 3.0'],
]


def novedades(m):
    """La sección de novedades de la v23, con siglas, ejemplos por bloque y las tablas ampliadas."""
    P, REG, tabla, hueco, caja_plantilla, caja_reglas = (O4.PLANTILLAS, O4.REGLAS, L.tabla, L.hueco, L.caja_plantilla,
                                                         L.caja_reglas)
    els = m.banda_nueva('NOVEDADES 2.3', 'Lo aprendido en los supuestos')
    els.append(m.parrafo('Esta sección recoge lo aprendido al redactar los ocho supuestos (temas 1, 2, 6, 14, 15, 16, '
                         '17 y 18) y las correcciones de Edu y de Gem. Va numerada como el índice del supuesto, igual '
                         'que el manual (Parte I, G), el banco (Parte II) y la lista final (Parte IV): **4.2.1 es '
                         'siempre la concreción curricular**. Las plantillas, con sus opciones, están en el Word de '
                         'plantillas v23_2. **Versión 2.3.2:** el supuesto entero en 135 minutos, sin siglas y con '
                         'ejemplos por bloque.'))
    els.append(m.titulo1('Lo que vale para todo el supuesto'))
    els += m.vinetas(L.GENERALES)

    els.append(m.titulo1('Siglas: qué significan y dónde se definen'))
    els.append(m.parrafo('En el orden en que salen en el supuesto. En el examen, la primera vez, el nombre completo y '
                         '«(en adelante, …)»; después, ya la sigla.'))
    els += [tabla(['Sigla o nombre corto', 'Qué significa', 'Dónde se define y cómo'], O4.SIGLAS,
                  [2100, 4100, 3440]), hueco()]

    els.append(m.titulo1('Ejemplos por bloque'))
    els.append(m.parrafo('Lo que se estudia una vez y sirve para todos los supuestos del bloque. Cada ejemplo está '
                         'desarrollado en el Word de plantillas v23_2, en las opciones de su apartado. Lo marcado como '
                         '«nueva» o «compruébalo» no sale de tus temas.'))
    for bloque, _area, filas in O4.POR_BLOQUE:
        els += [tabla([bloque, 'Ejemplo'], filas, [2300, 7340]), hueco()]

    els.append(m.titulo1('1. Introducción y justificación'))
    els += [caja_reglas(REG['1']), hueco()]
    f1 = P['1']['filas']
    els += [caja_plantilla([f1[0], f1[1], f1[3], f1[4]], 'Plantilla tipo · ' + AREAS), hueco(),
            caja_plantilla([f1[0], f1[2], f1[3], f1[4]], 'Plantilla tipo · bloque general'), hueco()]
    els.append(m.titulo2('Frases, datos, autores y artículos de la ley que ya funcionan, por bloque'))
    els += [tabla(['Bloque y tema', 'Frase célebre', 'Dato', 'Autor del tema', 'Artículo de la ley'], L.FRASES,
                  [1700, 2700, 2240, 1700, 1300]), hueco()]

    els.append(m.titulo1('2. Contextualización'))
    els += [caja_reglas(REG['2']), hueco(), caja_plantilla(P['2']['filas']), hueco()]

    els.append(m.titulo1('3. Marco teórico y normativo'))
    els += [caja_reglas(REG['3']), hueco(), caja_plantilla(P['3']['filas']), hueco()]
    els.append(m.titulo2('Marco normativo según el supuesto: tres normas, nunca cuatro'))
    els += [tabla(['Supuesto', '1.ª Real Decreto 157/2022', '2.ª Decreto 101/2023', '3.ª norma, con su título completo'],
                  L.MARCO, [1800, 1900, 2100, 3840]), hueco()]
    els.append(m.parrafo(f'Las tres frases del marco normativo, para memorizar: «El artículo 2 del {O4.RD157}, define '
                         'las competencias clave como «desempeños que se consideran imprescindibles para que el '
                         'alumnado pueda progresar con garantías de éxito en su itinerario formativo, y afrontar los '
                         f'principales retos y desafíos globales y locales». En Andalucía, el {O4.D101} (en adelante, '
                         'Decreto 101/2023), garantiza en su artículo 7.3 un enfoque interdisciplinar, integrador y '
                         'holístico, que aquí une [A] y [B], con [C y D] como áreas transversales, en [dónde]. Por '
                         f'último, las {LECTURA}, [lo que se toma de ellas]».'))

    els.append(m.titulo1('4.1. A nivel de centro: coordinación docente'))
    els += [caja_reglas(REG['4.1']), hueco(), caja_plantilla(P['4.1']['filas'][:3]), hueco()]
    els.append(m.titulo1('4.2. A nivel de aula: situación de aprendizaje'))
    els += [caja_reglas(REG['4.2']), hueco(), caja_plantilla(P['4.2']['filas']), hueco()]
    els.append(m.titulo1('4.2.1. Concreción curricular'))
    els += [caja_reglas(REG['4.2.1']), hueco(), caja_plantilla(P['4.2.1']['filas']), hueco()]
    els.append(m.titulo1('4.2.2. Metodología'))
    els += [caja_reglas(REG['4.2.2']), hueco(), caja_plantilla(P['4.2.2']['filas']), hueco()]
    els.append(m.titulo1('4.2.3. Secuencia didáctica'))
    els += [caja_reglas(REG['4.2.3']), hueco(), caja_plantilla(P['4.2.3']['filas']), hueco()]
    els.append(m.titulo1('4.2.4. Atención a la diversidad (fija)'))
    els += [caja_reglas(REG['4.2.4']), hueco(), caja_plantilla(P['4.2.4']['filas'], 'Plantilla fija'), hueco()]

    els.append(m.titulo1('Autores por bloque (2018 en adelante)'))
    els.append(m.parrafo('Los de Lengua, el bloque general y los comunes están en las referencias de tus supuestos; los '
                         'de Matemáticas, Conocimiento del Medio y Educación Artística salen de tu tema 12 y de la '
                         '«Bibliografía por temas» de la programación. El apartado indica dónde se citan. Elizondo '
                         '(2026), si acaso, en el 4.2.4, nunca en el marco. Vygotsky y Bloom, sin año, solo como '
                         'clásicos (pendiente de que lo confirmes).'))
    els += [tabla(['Bloque', 'Apartado', 'Autor', 'Idea en una línea', 'Obra (para el apartado 6)'], L.AUTORES,
                  [1100, 900, 1900, 3140, 2600]), hueco()]
    return els


def entradas_novedades():
    return [(L.NOVEDADES, 0), ('Lo que vale para todo el supuesto', 1), ('Siglas: qué significan y dónde se definen', 1),
            ('Ejemplos por bloque', 1), ('1. Introducción y justificación', 1), ('2. Contextualización', 1),
            ('3. Marco teórico y normativo', 1), ('4.1. A nivel de centro: coordinación docente', 1),
            ('4.2. A nivel de aula: situación de aprendizaje', 1), ('4.2.1. Concreción curricular', 1),
            ('4.2.2. Metodología', 1), ('4.2.3. Secuencia didáctica', 1), ('4.2.4. Atención a la diversidad (fija)', 1),
            ('Autores por bloque (2018 en adelante)', 1)]


L.entradas_novedades = entradas_novedades


# ============================================================================================ utilidades
def clona_fila(body, marca_tabla, primera, nuevas):
    """Copia, justo debajo, la fila cuya primera celda es «primera» y le da los textos «nuevas»."""
    for tbl in body.iter(qn('w:tbl')):
        if marca_tabla not in texto(tbl):
            continue
        for tr in tbl.findall(qn('w:tr')):
            tcs = tr.findall(qn('w:tc'))
            if tcs and texto(tcs[0]).strip() == primera:
                nuevo = copy.deepcopy(tr)
                tr.addnext(nuevo)
                for tc, t in zip(nuevo.findall(qn('w:tc')), nuevas):
                    ps = tc.findall(qn('w:p'))
                    reemplaza_en(ps[0], texto(ps[0]), t)
                    for p in ps[1:]:
                        tc.remove(p)
                return
    raise AssertionError((marca_tabla, primera))


# ============================================================================================ correcciones 2.3.2
def corrige_v23_2(body, m):
    # portada
    R(body, 'Versión 2.3 · 9 de diciembre de 2026 · Lo aprendido en los supuestos y números del índice del supuesto',
      'Versión 2.3.2 · 9 de diciembre de 2026 · El supuesto entero en 135 minutos, sin siglas y con ejemplos por '
      'bloque')
    # plantilla de introducción del manual: bloque de áreas
    R(body, 'Plantilla de redacción · bloque de Lengua', 'Plantilla de redacción · ' + AREAS)

    # chuleta
    marca = 'Lo que hay que recordar'
    fila(body, marca, 'Palabras (2.600 hasta la secuencia)', [
        'Palabras y minutos (supuesto entero: 135)',
        'Hasta «4.2.4», como máximo 2.600: 1: 300 (10 min) · 2: 275 (9) · 3: 275 (9) · 4.1: 370 (12) · 4.2: 85 (3) · '
        '4.2.1: 200 (7) · 4.2.2: 285 (9) · 4.2.3: 600 (20). Después: 4.2.4: 350 (12) · 4.2.5: 240 (8) · 5: 90 (3) · '
        '6: 255 (8). Y además: lectura 5, borrador 9, identificación 3 y revisión 8'])
    fila(body, marca, 'Primeras menciones', [
        None, 'Ley Orgánica de Educación (LOE y LOMLOE) en 1 · Real Decreto 157/2022, Decreto 101/2023 y la tercera '
              'norma en 3, con su título completo · Decreto 483/2026 que modifica al 328/2010 en 4.1 · Orden de 30 de '
              'mayo de 2023 en 4.2.1 (o en 3, si es la tercera norma) · Las siglas, en la tabla de las Novedades'])
    fila(body, marca, 'Lo más probable en 2027', [
        None, 'Propuesta completa (formato F1); un supuesto temático (T1: sostenibilidad, salud, igualdad, medios '
              'digitales…) como principal, con un proyecto de centro (T5b) o una metodología impuesta (T6); 4.1 '
              'automatizado'])
    fila(body, marca, 'Cinco fases (4.2.3)', [
        None, 'Motivación y activación (1-2, pauta 3.1 del Diseño Universal para el Aprendizaje) · exploración (3-5) · '
              'estructuración (6-8, pauta 8.2) · aplicación (9-11) · conclusión y difusión (12, pauta 7.2) · párrafo '
              'final'])
    fila(body, marca, 'Diversidad (4.2.4)', [
        None, 'Fija: Ley Orgánica de Educación, artículos 71.2 y 4.3 → Diseño Universal para el Aprendizaje, versión '
              '3.0 (CAST, 2024), para todos (pautas 3.1, 7.2 y 8.2) → Mario (pauta 2.2) y Lucía (pauta 6.3) → capítulo '
              'IV de la Orden de 30 de mayo de 2023: artículos 27, 29 y 33'])
    fila(body, marca, 'Núcleo de autores (2018 en adelante)', [
        None, 'General: Papalia y Martorell (2021) · López (2020) · Gómez (2026) · Sánchez y Ariza (2026) · Lengua: '
              'Cassany et al. (2019) · Fabregat et al. (2023) · Matemáticas: Alsina (2019) · Conocimiento del Medio: '
              'Jiménez (2022) · Educación Artística: Blanco y Cidrás (2022), Jové (2025) · Comunes: Moya y Luengo '
              '(2023) · Vergara (2021) · Batlle (2020) · Prieto-Andreu et al. (2022) · Basilotta y García (2023) · '
              'Alonso et al. (2024) · CAST (2024)'])

    # A.2. Tiempo
    L.renombra(body, 'A.2. Tiempo (135 minutos para el supuesto)',
               'A.2. Tiempo: el supuesto entero, del 1 al 6, en 135 minutos (2 h 15 min)')
    R(body, 'el supuesto dispone de 135 minutos.', 'el supuesto dispone de 135 minutos (2 horas y 15 minutos). En ese '
                                                   'tiempo se escribe el supuesto entero, del 1 al 6: nada queda '
                                                   '«aparte».')
    R(body, 'Unas 2.600 palabras (23-24 palabras por minuto)', 'Todo el supuesto, del 1 al 6: unas 3.300 palabras '
                                                               '(unas 30 por minuto). Minutos de cada apartado: C.1')
    p = next(p for p in body.iter(qn('w:p')) if texto(p).startswith('Las 2.600 palabras son un techo realista'))
    reemplaza_en(p, texto(p), 'Unas 3.300 palabras en 110 minutos son unas 30 por minuto, más que las 23-24 que '
                              'calculaba la versión 2.2: compruébalo con un simulacro cronometrado. Hasta la secuencia, '
                              'como máximo 2.600. Sin plantillas memorizadas y sin borrador, no se llega.')

    # C.1. Reparto: minutos de cada apartado (110 de redacción: 79 hasta la secuencia y 31 después)
    marca = 'Hasta la secuencia'
    for primera, palabras, minutos in (
            ('1. Introducción y justificación', None, '10'), ('2. Contextualización', None, '9'),
            ('3. Marco teórico y normativo', None, '9'), ('4.1. A nivel de centro: coordinación docente', None, '12'),
            ('4.2. A nivel de aula: situación de aprendizaje', None, '3'), ('4.2.1. Concreción curricular', None, '7'),
            ('4.2.2. Metodología', None, '9'), ('4.2.3. Secuencia didáctica', None, '20'),
            ('4.2.4. Atención a la diversidad', 'unas 350', '12'), ('4.2.5. Evaluación', 'unas 240 (previsto)', '8'),
            ('5. Conclusión', 'unas 90 (previsto)', '3'), ('6. Referencias', 'unas 255', '8')):
        fila(body, marca, primera, [None, palabras, None, minutos])
    fila(body, marca, 'Hasta la secuencia', [
        None, '2.390 (con identificación, índice y epígrafes, entre 2.561 y 2.598)', None, '79'])
    clona_fila(body, marca, 'Hasta la secuencia', [
        'Todo el supuesto, del 1 al 6', 'unas 3.300 (2.390 + unas 935)', '—', '110 (135 con A.2)', '—'])
    R(body, 'Lo que va después de la secuencia (4.2.4, 4.2.5, 5 y 6) no cuenta para el límite, pero necesita su tiempo.',
      'Después de la secuencia (4.2.4, 4.2.5, 5 y 6) van unas 935 palabras más, que no cuentan para el límite de 2.600 '
      'pero se escriben dentro de los mismos 135 minutos: les tocan 31.')
    R(body, 'Los minutos de la tabla son los de la versión 2.2 y se ajustarán con los simulacros.',
      'Los minutos salen de repartir los 110 minutos de redacción: 79 hasta la secuencia y 31 después.')
    R(body, 'los de cierre (5 y 6) suman 9 minutos', 'los de cierre (5 y 6) suman 11 minutos')
    # C.3: aviso debajo de la tabla de variantes
    tbl = next(t for t in body.iter(qn('w:tbl')) if 'V1 Diversidad' in texto(t))
    tbl.addnext(m.parrafo('Las cifras de las variantes son las de la versión 2.2 (con unas 2.600 palabras en todo el '
                          'supuesto): sirven para ver qué apartado crece en cada tipo. Las palabras y los minutos que '
                          'mandan son los de C.1.'))

    # F.2. Citas mínimas: sin siglas
    CITAS = 'artículos 6 (letras c, e y g)'
    fila(body, CITAS, '1', [None, None, 'Ley Orgánica de Educación (LOE), modificada por la LOMLOE'])
    fila(body, CITAS, '4.2.4', [None, None, 'Ley Orgánica de Educación (modificada por la LOMLOE), artículos 71.2 y '
                                            '4.3; Orden de 30 de mayo de 2023, artículos 27, 29 y 33'])

    # Manual: minutos en cada ficha y sin siglas
    for viejo, nuevo in (
            ('unas 300 palabras · 4 párrafos', 'unas 300 palabras · 10 min · 4 párrafos'),
            ('unas 275 palabras · frase de entrada y 3 párrafos', 'unas 275 palabras · 9 min · frase de entrada y 3 '
                                                                  'párrafos'),
            ('unas 275 palabras · 2 párrafos (marco teórico y marco normativo)',
             'unas 275 palabras · 9 min · 2 párrafos (marco teórico y marco normativo)'),
            ('unas 370 palabras · 3 párrafos (corto)', 'unas 370 palabras · 12 min · 3 párrafos (corto)'),
            ('unas 85 palabras · 1 párrafo', 'unas 85 palabras · 3 min · 1 párrafo'),
            ('unas 200 palabras · 2 párrafos en cadena', 'unas 200 palabras · 7 min · 2 párrafos en cadena'),
            ('280 palabras · 12 min · 3 párrafos', 'unas 285 palabras · 9 min · 3 párrafos'),
            ('unas 600 palabras · apertura, cinco fases y párrafo final',
             'unas 600 palabras · 20 min · apertura, cinco fases y párrafo final'),
            ('290 palabras · 13 min · 4 párrafos', 'unas 350 palabras · 12 min · 3 párrafos (fija)'),
            ('240 palabras · 10 min · 4 párrafos', 'unas 240 palabras · 8 min · 4 párrafos'),
            ('90 palabras · 4 min · 3 frases', 'unas 90 palabras · 3 min · 3 frases'),
            ('110 palabras · 5 min · 2 bloques', 'unas 255 palabras · 8 min · 2 bloques'),
            ('Hueco reservado: 4 minutos', 'Hueco reservado: 3 minutos'),
            ('Cinco minutos con la lista ya preparada', 'Ocho minutos con la lista ya preparada'),
            ('los dos perfiles de NEAE (Mario y Lucía).', 'los dos perfiles de necesidades específicas de apoyo '
                                                          'educativo (Mario y Lucía).'),
            ('Lucía (necesidades educativas especiales por TDAH)', 'Lucía (necesidades educativas especiales por '
                                                                   'trastorno por déficit de atención e '
                                                                   'hiperactividad)'),
            ('(el apoyo dentro del aula de la PT)', '(el apoyo dentro del aula del profesorado de Pedagogía '
                                                    'Terapéutica)')):
        R(body, viejo, nuevo)


# ============================================================================================ main
def main():
    d = Document(L.ENTRADA)
    body = d.element.body
    m = L.Molde(body)
    n_tit = sum(L.renombra(body, v, n) for v, n in L.TITULOS)
    L.corrige_textos(body)
    n_pl = L.plantillas_manual(body)
    corrige_v23_2(body, m)
    L.inserta_en_indice(body)
    for e in novedades(m):
        m.salto.addprevious(e)
    L.guarda(d, SALIDA)
    for _ in range(2):                       # dos vueltas: el índice puede crecer y mover las páginas
        d = Document(SALIDA)
        total, sin = L.pon_paginas(d.element.body, SALIDA)
        L.guarda(d, SALIDA)
    print('títulos renombrados:', n_tit, '| plantillas del manual:', n_pl, '| páginas:', total,
          '| entradas sin página:', sin)
    print(SALIDA)


if __name__ == '__main__':
    main()
