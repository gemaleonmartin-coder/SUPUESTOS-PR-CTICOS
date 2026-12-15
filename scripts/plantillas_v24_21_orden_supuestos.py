# -*- coding: utf-8 -*-
"""Plantillas v24_21, sobre la v24_20, para que quede como en tus supuestos:

1. 4.2.1: un solo párrafo con el objetivo de etapa y las competencias de las
   dos áreas (el párrafo de la segunda área se une al de tu hoja).
2. 4.2.2: el primer párrafo son los principios pedagógicos del artículo 6
   («La propuesta responde a los principios pedagógicos…»); después, la
   metodología principal con el artículo 7.2, y al final el anexo II.
   Los huecos se renumeran por orden de aparición:
   principios e), g) y c) = 1, 2 y 3; metodología principal = 4; individual = 5;
   cooperativo = 6; entre iguales = 7; técnicas = 8; anexo II = 9.
   Se corrigen las referencias («hueco 5» → «hueco 8»; «hueco 7 del 4.2.2» →
   «hueco 2 del 4.2.2»; «párrafo 1» → «párrafo 2» en el comodín de género).

Uso: python3 -I plantillas_v24_21_orden_supuestos.py ENTRADA.docx SALIDA.docx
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


def es_blanco(e):
    return e is not None and e.tag == qn('w:p') and texto(e) == ''


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.20')
pon_texto(runs(p_ver)[0], 'Versión 24.21 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ================================================================ 1. 4.2.1 en un solo párrafo
c1 = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: OBJETIVO DE ETAPA Y COMPETENCIA DEL ÁREA EJE')
c2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: LA SEGUNDA ÁREA')
p1 = parrafos(c1)
pon_texto(runs(p1[0])[0], 'SIEMPRE · UN SOLO PÁRRAFO: OBJETIVO DE ETAPA, ÁREA EJE Y SEGUNDA ÁREA')
for r in runs(p1[0])[1:]:
    pon_texto(r, '')
p2 = parrafos(c2)
assert len(p2) == 2 and texto(p2[1]).startswith('Asimismo, desde [segunda área]')
assert texto(p1[1]).endswith('con el objetivo de etapa citado anteriormente.')
r0 = runs(p2[1])[0]
pon_texto(r0, ' ' + texto(r0))
for r in runs(p2[1]):
    p1[1].append(r)
despues = c2.getnext()
assert es_blanco(despues) and es_blanco(c2.getprevious())
body.remove(despues)
body.remove(c2)

# ================================================================ 2. 4.2.2: los principios, primero
caja_met = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: LA METODOLOGÍA PRINCIPAL, AL SERVICIO DEL RETO, Y EL ARTÍCULO 7.2')
caja_pri = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: TRES PRINCIPIOS DEL ARTÍCULO 6, CON SU LETRA Y SU EJEMPLO')
caja_an2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 3: LA ORIENTACIÓN METODOLÓGICA DEL ANEXO II')
# bloque de los principios: de su caja al blanco que va antes del párrafo 3
bloque = []
e = caja_pri
while e is not caja_an2:
    bloque.append(e)
    e = e.getnext()
assert es_blanco(bloque[-1]) and es_blanco(caja_pri.getprevious())
assert texto(bloque[-3]).startswith('Si el supuesto pide otro principio'), texto(bloque[-3])[:60]
blanco_antes = caja_met.getprevious()
assert es_blanco(blanco_antes)
for el in bloque:
    caja_met.addprevious(el)   # queda: reglas, blanco, principios…, blanco, metodología

# cabeceras
pon_texto(runs(parrafos(caja_pri)[0])[0], 'SIEMPRE · PÁRRAFO 1: TRES PRINCIPIOS DEL ARTÍCULO 6, CON SU LETRA Y SU EJEMPLO')
pon_texto(runs(parrafos(caja_met)[0])[0], 'SIEMPRE · PÁRRAFO 2: LA METODOLOGÍA PRINCIPAL, AL SERVICIO DEL RETO, Y EL ARTÍCULO 7.2')
for c in (caja_pri, caja_met):
    for r in runs(parrafos(c)[0])[1:]:
        pon_texto(r, '')

# el párrafo de los principios ya no empieza por «Asimismo»
cambios = 0
for p in body.iter(qn('w:p')):
    if texto(p).startswith('Asimismo, la propuesta responde a los principios pedagógicos del artículo 6'):
        r = runs(p)[0]
        assert texto(r).startswith('Asimismo, la propuesta')
        pon_texto(r, 'La propuesta' + texto(r)[len('Asimismo, la propuesta'):])
        cambios += 1
assert cambios == 2, cambios

# ejemplo del tema 1: primero los principios, después la metodología
ej = tabla_que_empieza('BLOQUE GENERAL · TEMAS 1 A 6Con los datos de tu tema 1 · «Abuelos en juego» (párrafos 1 y 2)')
pe = parrafos(ej)
p_met = una([p for p in pe if texto(p).startswith('Para afrontar el reto de mejorar la salud')], 'ej met')
p_pri = una([p for p in pe if texto(p).startswith('La propuesta responde a los principios pedagógicos')], 'ej pri')
assert p_met.getnext() is p_pri
p_met.addprevious(p_pri)

# renumeración de los huecos (números de los párrafos y etiquetas)
NUEVO = {'6': '1', '7': '2', '8': '3', '1': '4', '2': '5', '3': '6', '4': '7', '5': '8'}
NUM = 'D97706'
def es_numero(r):
    c = r.find(qn('w:rPr'))
    col = c.find(qn('w:color')) if c is not None else None
    return col is not None and col.get(qn('w:val')) == NUM
for caja in (caja_pri, caja_met):
    n = 0
    for r in runs(parrafos(caja)[1]):
        if es_numero(r):
            pon_texto(r, NUEVO[texto(r)])
            n += 1
    assert n == (3 if caja is caja_pri else 5), n
seccion = []
e = caja_pri.getprevious()
while not (e.tag == qn('w:p') and texto(e) == '4.2.3. Secuencia didáctica'):
    seccion.append(e)
    e = e.getnext()
etiquetas = 0
for el in seccion:
    if el.tag != qn('w:p'):
        continue
    rs = runs(el)
    if rs and es_numero(rs[0]) and len(texto(rs[0])) == 3 and texto(rs[0])[1:] == '  ' and texto(rs[0])[0] in NUEVO:
        pon_texto(rs[0], NUEVO[texto(rs[0])[0]] + '  ')
        etiquetas += 1
assert etiquetas == 8, etiquetas

# referencias
cambia('Sus técnicas, en el hueco 5;', 'Sus técnicas, en el hueco 8;')
cambia('(hueco 7 del 4.2.2)', '(hueco 2 del 4.2.2)')
cambia('en los roles rotativos del párrafo 1:', 'en los roles rotativos del párrafo 2:')

# regla del 4.2.2
cambia('Se empieza por la metodología principal, al servicio del reto, y el artículo 7.2 del Decreto 101/2023 '
       'la respalda, con su ejemplo de trabajo individual, cooperativo y entre iguales. Después, el artículo 6 del '
       'Decreto 101/2023, solo aquí: tres principios, cada uno con su letra, lo que pide y su ejemplo en la propuesta.',
       'Se empieza, como en tus supuestos, por el artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada '
       'uno con su letra, lo que pide y su ejemplo en la propuesta. Después, la metodología principal, al servicio '
       'del reto, y el artículo 7.2 del Decreto 101/2023 la respalda, con su ejemplo de trabajo individual, '
       'cooperativo y entre iguales.')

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
