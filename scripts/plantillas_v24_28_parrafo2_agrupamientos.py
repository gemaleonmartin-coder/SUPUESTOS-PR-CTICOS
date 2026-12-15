# -*- coding: utf-8 -*-
"""Plantillas v24_28, sobre la v24_27: SOLO se cambia la redacción del
párrafo 2 del 4.2.2: sin repetir «la propuesta» y con los equipos
heterogéneos unidos a los agrupamientos (individual, parejas y pequeño grupo,
como en la figura 22 de tu programación). Mismos huecos (4 a 8), mismo orden.

    El reto se aborda a través de [metodología principal]4, que, según
    [autor (año)], [rasgo esencial], y que en esta situación de aprendizaje se
    materializa en [despliegue]. Para ello, el alumnado trabaja sobre todo en
    pequeño grupo, en equipos heterogéneos con roles rotativos, que ponen en
    marcha técnicas cooperativas (Alonso et al., 2024): con [técnica 1]5,
    [cómo funciona], y, mediante [técnica 2], [cómo funciona]. Estos equipos
    se alternan con otros agrupamientos, el individual y las parejas, según la
    finalidad de cada actividad, de modo que la metodología adquiere el carácter activo, motivador y participativo
    que pide el artículo 7.2 del Decreto 101/2023, parte de los intereses del
    alumnado y favorece el trabajo individual ([ejemplo]6), el cooperativo en
    los equipos ([ejemplo]7) y el aprendizaje entre iguales en las parejas
    ([ejemplo]8).

Uso: python3 -I plantillas_v24_28_parrafo2_agrupamientos.py ENTRADA.docx SALIDA.docx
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


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.27')
pon_texto(runs(p_ver)[0], 'Versión 24.28 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- solo el párrafo 2
caja = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: METODOLOGÍA PRINCIPAL Y TÉCNICAS COOPERATIVAS, CON EL ARTÍCULO 7.2')
p = parrafos(caja)[1]
assert texto(p).startswith('Para dar respuesta al reto, la propuesta se articula en torno a')
rs = runs(p)
antes = [texto(r) for r in rs if es_numero(r)]
assert antes == ['4', '5', '6', '7', '8'], antes
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy([r for r in rs if texto(r) == '[metodología principal]'][0]),
    'k': copy.deepcopy([r for r in rs if es_numero(r)][0]),
}
rehace_parrafo(p, [
    ('n', 'El reto se aborda a través de '), ('h', '[metodología principal]'), ('k', '4'),
    ('n', ', que, según '), ('h', '[autor (año)]'), ('n', ', '), ('h', '[rasgo esencial]'),
    ('n', ', y que en esta situación de aprendizaje se materializa en '), ('h', '[despliegue]'),
    ('n', '. Para ello, el alumnado trabaja sobre todo en pequeño grupo, en equipos heterogéneos con roles '
          'rotativos, que ponen en marcha técnicas cooperativas (Alonso et al., 2024): con '),
    ('h', '[técnica 1]'), ('k', '5'),
    ('n', ', '), ('h', '[cómo funciona]'),
    ('n', ', y, mediante '), ('h', '[técnica 2]'),
    ('n', ', '), ('h', '[cómo funciona]'),
    ('n', '. Estos equipos se alternan con otros agrupamientos, el individual y las parejas, según la finalidad de '
          'cada actividad, de modo que la metodología adquiere el carácter activo, motivador y participativo que pide el artículo 7.2 del Decreto '
          '101/2023, parte de los intereses del alumnado y favorece el trabajo individual ('),
    ('h', '[ejemplo]'), ('k', '6'),
    ('n', '), el cooperativo en los equipos ('), ('h', '[ejemplo]'), ('k', '7'),
    ('n', ') y el aprendizaje entre iguales en las parejas ('), ('h', '[ejemplo]'), ('k', '8'),
    ('n', ').'),
], MOLDE)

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
