# -*- coding: utf-8 -*-
"""Plantillas v24_48, sobre la v24_47: SOLO el final del primer bloque del 4.1. Se recupera, con su
redacción de la v24_44, la última parte: «De ahí que el equipo de ciclo incluya en la programación
didáctica una actividad complementaria… y que los equipos de trabajo se formen a partir del sociograma
de cada grupo», primero, justo detrás de los criterios pedagógicos; y después, el centro de interés
con «y cada ciclo lo adapta a su alumnado», sin coma, como estaba. Los huecos no cambian.

Uso: python3 -I plantillas_v24_48_4_1_ultima_parte_recuperada.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.47')
pon_texto(runs(p_ver)[0], 'Versión 24.48 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el final del bloque de los dos niveles
CAJA = tabla_que_empieza('SIEMPRE · LOS DOS NIVELES, EL DECRETO Y EL PROYECTO EDUCATIVO')
p = parrafos(CAJA)[1]
t = texto(p)
CRIT = '(artículo 21.3, letras a, b y c). '
FINAL = (CRIT + 'Siguiendo esos criterios, la programación didáctica incluye una actividad complementaria, '
         '[salida o visita]1, y los equipos de trabajo se forman a partir del sociograma de cada grupo. Precisamente '
         'para avanzar en la mejora del rendimiento escolar, el equipo técnico de coordinación pedagógica acordó '
         'trabajar en todo el centro [centro de interés]2, y cada ciclo lo adapta a su alumnado.')
assert t.endswith(FINAL), t
inicio = t[:t.index(CRIT)]
rehace_parrafo(p, [
    ('n', inicio + CRIT + 'De ahí que el equipo de ciclo incluya en la programación didáctica una actividad '
          'complementaria, '),
    ('h', '[salida o visita]'), ('k', '1'),
    ('n', ', y que los equipos de trabajo se formen a partir del sociograma de cada grupo. Precisamente para avanzar '
          'en la mejora del rendimiento escolar, el equipo técnico de coordinación pedagógica acordó trabajar en todo '
          'el centro '),
    ('h', '[centro de interés]'), ('k', '2'), ('n', ' y cada ciclo lo adapta a su alumnado.'),
], moldes_de(p))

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
