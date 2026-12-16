# -*- coding: utf-8 -*-
"""Plantillas v24_46, sobre la v24_45: SOLO el primer bloque del 4.1, para no separar las ideas de los
criterios pedagógicos. En la v24_45, la frase del equipo técnico de coordinación pedagógica quedaba
entre los criterios y sus dos ejemplos. Ahora van seguidos: los criterios, para qué sirven
(planificar el tiempo escolar y extraescolar y asignar los agrupamientos) y sus dos ejemplos (la
actividad complementaria y los equipos formados a partir del sociograma); detrás, el acuerdo del
equipo técnico. Por el nuevo orden, los huecos 1 y 2 se intercambian (número y lugar de sus
opciones), y la regla de los criterios lo recuerda.

Uso: python3 -I plantillas_v24_46_4_1_criterios_juntos.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.45')
pon_texto(runs(p_ver)[0], 'Versión 24.46 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el bloque de los dos niveles
CAJA = tabla_que_empieza('SIEMPRE · LOS DOS NIVELES, EL DECRETO Y EL PROYECTO EDUCATIVO')
p = parrafos(CAJA)[1]
t = texto(p)
CRIT = ('y los criterios pedagógicos del centro, base para planificar el tiempo escolar y extraescolar y asignar '
        'los agrupamientos (artículo 21.3, letras a, b y c). ')
ETCP = 'Para avanzar en esa mejora, el equipo técnico de coordinación pedagógica acordó trabajar en todo el centro '
assert CRIT + ETCP + '[centro de interés]1. Siguiendo esos criterios, la programación didáctica incluye una ' \
       'actividad complementaria, [salida o visita]2, y los equipos de trabajo se forman a partir del sociograma.' in t, t
inicio = t[:t.index(CRIT)]
rehace_parrafo(p, [
    ('n', inicio + CRIT + 'Siguiendo esos criterios, la programación didáctica incluye una actividad complementaria, '),
    ('h', '[salida o visita]'), ('k', '1'),
    ('n', ', y los equipos de trabajo se forman a partir del sociograma. Para avanzar en la mejora del rendimiento '
          'escolar, el equipo técnico de coordinación pedagógica acordó trabajar en todo el centro '),
    ('h', '[centro de interés]'), ('k', '2'), ('n', '.'),
], moldes_de(p))

# los huecos: el de la actividad complementaria pasa a ser el 1 y va primero; el del equipo técnico, el 2
E1 = parrafo_que_empieza('1  Acuerdo del equipo técnico de coordinación pedagógica')
E2 = parrafo_que_empieza('2  Criterios pedagógicos: la actividad complementaria')
CAJA2 = tabla_que_empieza('SIEMPRE · EL EQUIPO DE CICLO, ORIENTACIÓN Y ESPECIALISTAS')
grupo2 = []
x = E2
while x is not CAJA2:
    grupo2.append(x)
    x = x.getnext()
assert texto(grupo2[-1]) == '' and E1.getnext() is not None
for q in grupo2:
    E1.addprevious(q)
assert grupo2[-1].getnext() is E1
pon_texto(runs(E2)[0], '1  ')
pon_texto(runs(E1)[0], '2  ')

# la regla de los criterios pedagógicos
R = una([t for t in body.iterchildren(qn('w:tbl'))
         if texto(t).startswith('EPÍGRAFE Y REGLAS') and '4.1. A NIVEL DE CENTRO' in texto(t)], 'reglas 4.1')
pr = una([q for q in parrafos(R) if texto(q).startswith('•Los criterios pedagógicos')], 'regla criterios')
r = runs(pr)[-1]
assert texto(r).endswith('y sus dos ejemplos: la actividad complementaria y los equipos formados a partir del sociograma.')
pon_texto(r, 'Los criterios pedagógicos (artículo 21.3.c) se nombran una sola vez, en el párrafo del decreto, y todo '
             'junto, sin nada en medio: lo que determinan, la planificación del tiempo escolar y extraescolar y los '
             'agrupamientos, y sus dos ejemplos, la actividad complementaria y los equipos formados a partir del '
             'sociograma. Detrás, el acuerdo del equipo técnico de coordinación pedagógica.')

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
