# -*- coding: utf-8 -*-
"""Plantillas v24_50, sobre la v24_49: el 4.1 recortado como lo escribió Gema a mano, con la
normativa entera, la Pedagogía Terapéutica y la Audición y Lenguaje enteras con «(en adelante, PT)» y
«(en adelante, AL)», y el equipo técnico de coordinación pedagógica entero.
- Bloque 1: los criterios, base para planificar el tiempo escolar (con la actividad complementaria que
  programa el equipo de ciclo) y para asignar los agrupamientos (a partir del sociograma).
- Bloque 2: fuera el acuerdo del equipo de ciclo (producto final y plan o programa); el profesorado
  interviene «a lo largo de las distintas sesiones».
- Bloque 3: fuera el «25», «del tercer ciclo», los días de la secuencia, la herramienta digital y el
  entorno; las familias participan en [actividad].
- Cierre: el equipo de ciclo valora la propuesta para trasladarla a la memoria de autoevaluación.
Se quitan los grupos de huecos que ya no están en el texto (3, 4, 8 y 11), se renumeran los demás, los
títulos de los bloques 2 y 3 dicen lo que llevan y se ajustan las reglas.

Uso: python3 -I plantillas_v24_50_4_1_recorte_de_gema.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.49')
pon_texto(runs(p_ver)[0], 'Versión 24.50 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')


def en_run(p, viejo, nuevo):
    r = una([r for r in runs(p) if viejo in texto(r)], viejo[:40])
    t = texto(r)
    assert t.count(viejo) == 1, t
    pon_texto(r, t.replace(viejo, nuevo))


def titulo(caja, nuevo):
    p = parrafos(caja)[0]
    pon_texto(runs(p)[0], nuevo)
    for r in runs(p)[1:]:
        pon_texto(r, '')


# ---------------------------------------------------------------- bloque 1
C1 = tabla_que_empieza('SIEMPRE · LOS DOS NIVELES, EL DECRETO Y EL PROYECTO EDUCATIVO')
p = parrafos(C1)[1]
t = texto(p)
CORTE = '(en adelante, Decreto 328/2010), '
assert t.count(CORTE) == 1 and 'acordó trabajar en todo el centro [centro de interés]2 y cada ciclo' in t, t
rehace_parrafo(p, [
    ('n', t[:t.index(CORTE) + len(CORTE)] + 'el proyecto educativo recoge los OGMRE-CE, las LGAP-CC y los criterios '
          'pedagógicos del centro (artículo 21.3, letras a, b y c), base para planificar el tiempo escolar, como la '
          'actividad complementaria que programa el equipo de ciclo, '),
    ('h', '[salida o visita]'), ('k', '1'),
    ('n', ', y para asignar los agrupamientos a partir del sociograma de cada grupo. Precisamente para avanzar en la '
          'mejora del rendimiento escolar, el equipo técnico de coordinación pedagógica acordó trabajar en todo el '
          'centro '),
    ('h', '[centro de interés]'), ('k', '2'), ('n', ' y cada ciclo lo adapta a su alumnado.'),
], moldes_de(p))

# ---------------------------------------------------------------- bloque 2
C2 = tabla_que_empieza('SIEMPRE · EL EQUIPO DE CICLO, ORIENTACIÓN Y ESPECIALISTAS')
titulo(C2, 'SIEMPRE · ORIENTACIÓN Y ESPECIALISTAS')
p = parrafos(C2)[1]
assert texto(p).startswith('En el equipo de ciclo se acuerda que ambos grupos presenten'), texto(p)
rehace_parrafo(p, [
    ('n', 'Antes del inicio, me reúno con el equipo de orientación y con el profesorado de Pedagogía Terapéutica '
          '(en adelante, PT) y de Audición y Lenguaje (en adelante, AL) para '),
    ('h', '[ajustar las medidas de …]'), ('k', '3'),
    ('n', '; este profesorado intervendrá dentro del aula a lo largo de las distintas sesiones, con un seguimiento '),
    ('h', '[periodicidad]'), ('n', '. Con '),
    ('h', '[especialista o maestro de otra área]'), ('k', '4'), ('n', ' acuerdo su aportación al producto final.'),
], moldes_de(p))

# ---------------------------------------------------------------- bloque 3
C3 = tabla_que_empieza('SIEMPRE · RECURSOS, FAMILIAS, ENTORNO Y PROTECCIÓN DE DATOS')
titulo(C3, 'SIEMPRE · RECURSOS, FAMILIAS Y PROTECCIÓN DE DATOS')
p = parrafos(C3)[1]
assert texto(p).startswith('Los recursos se organizan según el cuadrante'), texto(p)
rehace_parrafo(p, [
    ('n', 'Los recursos se organizan según el cuadrante de uso compartido del reglamento de organización y '
          'funcionamiento: el grupo utilizará el carro de portátiles los martes y jueves y acudirá a '),
    ('h', '[espacio y día: la biblioteca escolar, la sala de usos múltiples…]'), ('k', '5'),
    ('n', '. Los trabajos se alojarán en Google Classroom, con licencia de la Consejería, y las familias serán '
          'informadas por iPasen, por el que autorizarán la difusión de '),
    ('h', '[grabaciones o imágenes del alumnado]'), ('k', '6'),
    ('n', ', conforme a la Ley Orgánica 3/2018, de 5 de diciembre, de Protección de Datos Personales y garantía de '
          'los derechos digitales, al ser el alumnado menor de catorce años. Además, participarán en '),
    ('h', '[actividad]'), ('k', '7'), ('n', '.'),
], moldes_de(p))

# ---------------------------------------------------------------- cierre
CC = tabla_que_empieza('CIERRE (SIEMPRE): PROYECTO DE GESTIÓN Y MEMORIA DE AUTOEVALUACIÓN')
p = parrafos(CC)[1]
assert texto(p).startswith('El proyecto de gestión reserva una pequeña partida'), texto(p)
rehace_parrafo(p, [
    ('n', 'El proyecto de gestión reserva una pequeña partida del presupuesto anual para '),
    ('h', '[actividad o material]'), ('k', '10'),
    ('n', '. Al cierre, el equipo de ciclo valora la propuesta para posteriormente trasladarla a la memoria de '
          'autoevaluación.'),
], moldes_de(p))

# ---------------------------------------------------------------- «Según el supuesto»: 12 y 13 pasan a 8 y 9
for empieza, viejo, nuevo in [('SEGÚN EL SUPUESTO · 1.º', '12', '8'), ('SEGÚN EL SUPUESTO · 2.º', '13', '9')]:
    caja = tabla_que_empieza(empieza)
    r = una([r for r in runs(parrafos(caja)[1]) if es_numero(r) and texto(r) == viejo], empieza)
    pon_texto(r, nuevo)

# ---------------------------------------------------------------- grupos de huecos
def etiqueta(n, empieza):
    return parrafo_que_empieza(f'{n}  {empieza}')


def quita_desde_hasta(desde, hasta):
    x = desde
    fuera = []
    while x is not hasta:
        fuera.append(x)
        x = x.getnext()
    assert texto(fuera[-1]) == '' and len(fuera) < 40, len(fuera)
    for e in fuera:
        e.getparent().remove(e)
    return len(fuera)


E3 = etiqueta(3, 'El producto final que presentan ambos grupos')
E5 = etiqueta(5, 'Reunión con el equipo de orientación')
E8 = etiqueta(8, 'Herramienta digital con la que se elaboran los trabajos')
E9 = etiqueta(9, 'Grabaciones o imágenes que se difunden')
E11 = etiqueta(11, 'Con quién se colabora en el entorno')
S1 = tabla_que_empieza('SEGÚN EL SUPUESTO · 1.º')
assert texto(E3.getprevious()) == '' and texto(E8.getprevious()) == '' and texto(E11.getprevious()) == ''
print('quitados:', quita_desde_hasta(E3, E5), quita_desde_hasta(E8, E9), quita_desde_hasta(E11, S1))

for viejo, nuevo, empieza in [(5, 3, 'Reunión con el equipo de orientación'), (6, 4, 'Especialista o maestro de otra área'),
                              (7, 5, 'Espacios del centro y del entorno'), (9, 6, 'Grabaciones o imágenes'),
                              (10, 7, 'En qué participan las familias'), (12, 8, 'Lo que marca el proyecto educativo'),
                              (13, 9, 'Servicio complementario'), (14, 10, 'Actividad o material que precisa')]:
    e = etiqueta(viejo, empieza)
    assert texto(runs(e)[0]) == f'{viejo}  ', texto(runs(e)[0])
    pon_texto(runs(e)[0], f'{nuevo}  ')

# ---------------------------------------------------------------- reglas del 4.1
R = una([t for t in body.iterchildren(qn('w:tbl'))
         if texto(t).startswith('EPÍGRAFE Y REGLAS') and '4.1. A NIVEL DE CENTRO' in texto(t)], 'reglas 4.1')
def regla(empieza):
    return una([q for q in parrafos(R) if texto(q).startswith('•' + empieza)], empieza)

en_run(regla('«Antes del inicio»'), 'Equipo de orientación, Pedagogía Terapéutica y Audición y Lenguaje, sin siglas.',
       'El equipo de orientación y el equipo técnico de coordinación pedagógica, enteros y sin siglas. La Pedagogía '
       'Terapéutica y la Audición y Lenguaje, enteras, con «(en adelante, PT)» y «(en adelante, AL)».')
q = regla('Los criterios pedagógicos')
pon_texto(runs(q)[-1], 'Los criterios pedagógicos (artículo 21.3.c) se nombran una sola vez, en el párrafo del decreto, y '
          'todo junto, sin nada en medio: base para planificar el tiempo escolar, con la actividad complementaria que '
          'programa el equipo de ciclo, y para asignar los agrupamientos, a partir del sociograma de cada grupo. Detrás, '
          'el acuerdo del equipo técnico de coordinación pedagógica.')
en_run(regla('Recursos, familias, entorno y protección de datos'), 'Recursos, familias, entorno y protección de datos',
       'Recursos, familias y protección de datos')
en_run(regla('Se cierra siempre con el proyecto de gestión'), 'En total, unas 450 palabras, como en tus supuestos.',
       'En total, unas 390 palabras sin rellenar.')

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
