# -*- coding: utf-8 -*-
"""Plantillas v24_45, sobre la v24_44: SOLO las cuatro cajas amarillas fijas del 4.1, de unas 610
palabras a unas 470 (contando cada hueco con su texto entre corchetes), como en tus supuestos:
- los criterios pedagógicos se nombran una vez y ahí mismo se dice para qué sirven: planificar el
  tiempo escolar y extraescolar y asignar los agrupamientos; fuera la segunda mención;
- menos explicación del equipo técnico de coordinación pedagógica y del equipo de ciclo: fuera «cada
  ciclo lo adapta a su alumnado», el detalle de los acuerdos del ciclo, «como tutora», «Acordamos…
  y fijamos», los indicadores explicados y «con lo que culmina el ciclo de mejora…»;
- recursos: fuera «materiales y digitales», el horario de 10:00 a 11:00, Drive y «por su parte»;
- cierre: el proyecto de gestión en una frase.
Los huecos, sus números y sus opciones no cambian. Con ello, la regla de los criterios pedagógicos.

Uso: python3 -I plantillas_v24_45_4_1_a_450_palabras.py ENTRADA.docx SALIDA.docx
"""
import copy
import os
import re
import subprocess
import sys
import tempfile

import docx
from docx.oxml.ns import qn

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def una(lista, que):
    assert len(lista) == 1, (que, len(lista))
    return lista[0]


def pon_texto(run, nuevo):
    ts = list(run.iter(qn('w:t')))
    ts[0].text = nuevo
    ts[0].set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    for t in ts[1:]:
        t.text = ''


def runs(p):
    return p.findall(qn('w:r'))


def parrafos(e):
    return list(e.iter(qn('w:p')))


def tabla_que_empieza(cabecera):
    return una([t for t in body.iterchildren(qn('w:tbl')) if texto(t).startswith(cabecera)], cabecera)


def parrafo_que_empieza(inicio):
    return una([p for p in body.iterchildren(qn('w:p')) if texto(p).startswith(inicio)], inicio)


def rehace_parrafo(p, piezas, moldes):
    for r in runs(p):
        p.remove(r)
    for tipo, txt in piezas:
        r = copy.deepcopy(moldes[tipo])
        pon_texto(r, txt)
        p.append(r)


def cambia(viejo, nuevo):
    r = una([r for r in body.iter(qn('w:r')) if viejo in texto(r)], viejo)
    pon_texto(r, texto(r).replace(viejo, nuevo))


NUM = 'D97706'


def es_numero(r):
    c = r.find(qn('w:rPr'))
    col = c.find(qn('w:color')) if c is not None else None
    return col is not None and col.get(qn('w:val')) == NUM



def moldes_de(p):
    rs = runs(p)
    return {'n': copy.deepcopy([r for r in rs if not es_numero(r) and not texto(r).startswith('[')][0]),
            'h': copy.deepcopy([r for r in rs if texto(r).startswith('[')][0]),
            'k': copy.deepcopy([r for r in rs if es_numero(r)][0])}


def pon_etiqueta(p, n, primera, resto):
    rs = runs(p)
    pon_texto(rs[0], n + '  ')
    pon_texto(rs[1], primera)
    pon_texto(rs[2], resto)
    for r in rs[3:]:
        pon_texto(r, '')


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.44')
pon_texto(runs(p_ver)[0], 'Versión 24.45 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

DEC = ('el Decreto 328/2010, de 13 de julio, por el que se aprueba el Reglamento Orgánico de las escuelas infantiles de '
       'segundo ciclo, de los colegios de educación primaria, de los colegios de educación infantil y primaria, y de los '
       'centros públicos específicos de educación especial, modificado por el Decreto 483/2026, de 31 de agosto, por el que '
       'se adoptan medidas para la mejora del funcionamiento del sistema educativo y de la gestión de la actividad docente en '
       'la enseñanza no universitaria en Andalucía (en adelante, Decreto 328/2010)')


def caja_texto(cabecera):
    t = tabla_que_empieza(cabecera)
    ps = parrafos(t)
    assert len(ps) == 2
    return ps[1]


def numeros(p):
    return [texto(r) for r in runs(p) if es_numero(r)]


# 1. los dos niveles, el decreto y el proyecto educativo
p = caja_texto('SIEMPRE · LOS DOS NIVELES, EL DECRETO Y EL PROYECTO EDUCATIVO')
assert DEC in texto(p) and numeros(p) == ['1', '2']
rehace_parrafo(p, [
    ('n', 'La intervención se articula en dos niveles. El primero es el de centro, en el que, de acuerdo con ' + DEC +
          ', el proyecto educativo recoge los objetivos generales destinados a la mejora del rendimiento escolar y de la '
          'calidad educativa del centro, las líneas generales de actuación pedagógica y la concreción curricular, y los '
          'criterios pedagógicos del centro, base para planificar el tiempo escolar y extraescolar y asignar los '
          'agrupamientos (artículo 21.3, letras a, b y c). Para avanzar en esa mejora, el equipo técnico de coordinación '
          'pedagógica acordó trabajar en todo el centro '), ('h', '[centro de interés]'), ('k', '1'),
    ('n', '. Siguiendo esos criterios, la programación didáctica incluye una actividad complementaria, '),
    ('h', '[salida o visita]'), ('k', '2'),
    ('n', ', y los equipos de trabajo se forman a partir del sociograma.'),
], moldes_de(p))

# 2. el equipo de ciclo, orientación y especialistas
p = caja_texto('SIEMPRE · EL EQUIPO DE CICLO, ORIENTACIÓN Y ESPECIALISTAS')
assert numeros(p) == ['3', '4', '5', '6']
rehace_parrafo(p, [
    ('n', 'En el equipo de ciclo se acuerda que ambos grupos presenten '), ('h', '[producto final]'), ('k', '3'),
    ('n', ', con la aportación de la coordinación de '), ('h', '[plan o programa]'), ('k', '4'), ('n', ', que '),
    ('h', '[qué aporta al producto]'),
    ('n', '. Antes del inicio, me reúno con el equipo de orientación y con el profesorado de Pedagogía Terapéutica y '
          'de Audición y Lenguaje para '), ('h', '[ajustar las medidas de …]'), ('k', '5'),
    ('n', '; este profesorado intervendrá dentro del aula en '), ('h', '[sesiones]'),
    ('n', ', con un seguimiento '), ('h', '[periodicidad]'), ('n', '. Con '),
    ('h', '[especialista o maestro de otra área]'), ('k', '6'), ('n', ' acuerdo su aportación al producto final.'),
], moldes_de(p))

# 3. recursos, familias, entorno y protección de datos
p = caja_texto('SIEMPRE · RECURSOS, FAMILIAS, ENTORNO Y PROTECCIÓN DE DATOS')
assert numeros(p) == ['7', '8', '9', '10', '11']
rehace_parrafo(p, [
    ('n', 'Los recursos se organizan según el cuadrante de uso compartido del reglamento de organización y '
          'funcionamiento: el grupo usará el carro de 25 portátiles del tercer ciclo los martes y jueves y acudirá a '),
    ('h', '[espacio y día: la biblioteca escolar, la sala de usos múltiples…]'), ('k', '7'),
    ('n', ', días en los que la secuencia sitúa las actividades que los necesitan. Los trabajos se elaborarán con '),
    ('h', '[herramienta digital]'), ('k', '8'),
    ('n', ' y se alojarán en Google Classroom, con licencia de la Consejería. Las familias serán informadas por '
          'iPasen, por el que autorizarán la difusión de '), ('h', '[grabaciones o imágenes del alumnado]'), ('k', '9'),
    ('n', ', conforme a la Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de '
          'los derechos digitales, al ser el alumnado menor de catorce años. Más allá de estar informadas, participan '
          'en '), ('h', '[actividad]'), ('k', '10'), ('n', '; con el entorno, se colabora con '), ('h', '[entidad]'),
    ('k', '11'), ('n', ' para '), ('h', '[función]'), ('n', '.'),
], moldes_de(p))

# 4. cierre: proyecto de gestión y memoria de autoevaluación
p = caja_texto('CIERRE (SIEMPRE): PROYECTO DE GESTIÓN Y MEMORIA DE AUTOEVALUACIÓN')
assert numeros(p) == ['14']
rehace_parrafo(p, [
    ('n', 'El proyecto de gestión reserva una pequeña partida del presupuesto anual para '),
    ('h', '[actividad o material]'), ('k', '14'),
    ('n', '. Al cierre, el equipo de ciclo valora la propuesta con los indicadores del seguimiento y traslada a la '
          'memoria de autoevaluación los logros, las dificultades y las propuestas de mejora.'),
], moldes_de(p))

# la regla de los criterios pedagógicos y la extensión
R = [t for t in body.iterchildren(qn('w:tbl'))
     if texto(t).startswith('EPÍGRAFE Y REGLAS') and '4.1. A NIVEL DE CENTRO' in texto(t)]
R = una(R, 'reglas 4.1')
p = una([p for p in parrafos(R) if texto(p).startswith('•Los criterios pedagógicos')], 'regla criterios')
r = runs(p)[-1]
assert texto(r).startswith('Los criterios pedagógicos (artículo 21.3.c) se nombran una sola vez')
pon_texto(r, 'Los criterios pedagógicos (artículo 21.3.c) se nombran una sola vez, en el párrafo del decreto, con lo '
             'que determinan, la planificación del tiempo escolar y extraescolar y los agrupamientos, y sus dos '
             'ejemplos: la actividad complementaria y los equipos formados a partir del sociograma.')
p = una([p for p in parrafos(R) if texto(p).startswith('•Se cierra siempre')], 'regla cierre')
r = runs(p)[-1]
assert texto(r) == 'Se cierra siempre con el proyecto de gestión y la memoria de autoevaluación.'
pon_texto(r, 'Se cierra siempre con el proyecto de gestión y la memoria de autoevaluación. En total, unas 450 '
             'palabras, como en tus supuestos.')

d.save(SALIDA)

# ---------------------------------------------------------------- índice
ENTRADAS = ['0. Normativa', '1. Introducción y justificación', '2. Contextualización',
            '3. Marco teórico y normativo', '4.1. Intervención a nivel de centro: coordinación docente',
            '4.2. Intervención a nivel de aula: situación de aprendizaje', '4.2.1. Concreción curricular',
            '4.2.2. Metodología', '4.2.3. Secuencia didáctica', '4.2.4. Atención a la diversidad',
            '4.2.5. Evaluación', '5. Conclusión']
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, SALIDA],
                   check=True, capture_output=True)
    pdf = os.path.join(tmp, os.path.splitext(os.path.basename(SALIDA))[0] + '.pdf')
    txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], check=True, capture_output=True,
                         text=True).stdout
paginas = txt.split('\f')
print('páginas:', len(paginas) - 1)
desde = 2
numeros = {}
for ent in ENTRADAS:
    for k in range(desde, len(paginas)):
        if any(l.strip().startswith(ent[:28]) for l in paginas[k].splitlines()):
            numeros[ent] = k + 1
            desde = k
            break
    else:
        raise SystemExit('no encuentro ' + ent)
d = docx.Document(SALIDA)
for p in d.element.body.iterchildren(qn('w:p')):
    t = texto(p)
    for ent in ENTRADAS:
        if re.fullmatch(re.escape(ent) + r'\d+', t):
            ts = list(p.iter(qn('w:t')))
            assert ts[0].text == ent
            ts[-1].text = str(numeros[ent])
print(numeros)
d.save(SALIDA)
