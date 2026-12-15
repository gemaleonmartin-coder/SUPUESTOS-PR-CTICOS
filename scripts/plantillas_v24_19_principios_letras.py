# -*- coding: utf-8 -*-
"""Plantillas v24_19, sobre la v24_18: el párrafo 2 del 4.2.2 (los principios
pedagógicos del artículo 6 del Decreto 101/2023) se reescribe con la letra de
cada principio y lo que pide, inspirado (sin copiar) en tus borradores de la
hoja del 15 de diciembre de 2026:

    Asimismo, la propuesta responde a los principios pedagógicos del artículo 6
    del Decreto 101/2023, en especial a tres de ellos: el de la letra e), que
    potencia el Diseño Universal para el Aprendizaje para garantizar una
    educación inclusiva, mediante herramientas como [ejemplo]6; el de la letra
    g), que hace del patrimonio cultural y natural de Andalucía parte del
    currículo, con [ejemplo]7; y el de la letra c), que favorece desde todas las
    áreas la integración de las tecnologías de la información y la
    comunicación, a través de [ejemplo]8.

Letras comprobadas en el Decreto 101/2023, artículo 6: c) tecnologías,
e) Diseño Universal para el Aprendizaje, g) patrimonio de Andalucía, i) proyectos.
También: la regla del 4.2.2, los huecos 6, 7 y 8 (con su letra) y el ejemplo del
tema 1 (letras i y g, como en tu supuesto).

Uso: python3 -I plantillas_v24_19_principios_letras.py ENTRADA.docx SALIDA.docx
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


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.18')
pon_texto(runs(p_ver)[0], 'Versión 24.19 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el párrafo 2, con las letras
caja = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: LOS PRINCIPIOS DEL ARTÍCULO 6, EN LA PROPUESTA')
ps = parrafos(caja)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 2: TRES PRINCIPIOS DEL ARTÍCULO 6, CON SU LETRA Y SU EJEMPLO')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rs = runs(ps[1])
assert texto(ps[1]).startswith('Esta forma de trabajar permite, además, llevar a la práctica')
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy([r for r in rs if texto(r) == '[ejemplo]'][0]),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '6'], 'número')),
}
rehace_parrafo(ps[1], [
    ('n', 'Asimismo, la propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023, '
          'en especial a tres de ellos: el de la letra e), que potencia el Diseño Universal para el Aprendizaje '
          'para garantizar una educación inclusiva, mediante herramientas como '),
    ('h', '[ejemplo]'), ('k', '6'),
    ('n', '; el de la letra g), que hace del patrimonio cultural y natural de Andalucía parte del currículo, con '),
    ('h', '[ejemplo]'), ('k', '7'),
    ('n', '; y el de la letra c), que favorece desde todas las áreas la integración de las tecnologías de la '
          'información y la comunicación, a través de '),
    ('h', '[ejemplo]'), ('k', '8'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- el ejemplo del tema 1, igual
ej = una([p for p in body.iter(qn('w:p')) if texto(p).startswith(
    'Esta forma de trabajar permite, además, llevar a la práctica los principios pedagógicos del artículo 6 '
    'del Decreto 101/2023, en especial la realización de proyectos significativos')], 'ejemplo tema 1')
rehace_parrafo(ej, [
    ('n', 'Asimismo, la propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023, '
          'en especial a dos de ellos: el de la letra i), que dedica un tiempo del horario a proyectos '
          'significativos para el alumnado, con el servicio a los abuelos; y el de la letra g), que hace del '
          'patrimonio cultural y natural de Andalucía parte del currículo, con los juegos populares de su folclore.'),
], {'n': copy.deepcopy(runs(ej)[0])})

# ---------------------------------------------------------------- regla y huecos 6, 7 y 8
cambia('Después, el artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada uno con su ejemplo en la propuesta.',
       'Después, el artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada uno con su letra, '
       'lo que pide y su ejemplo en la propuesta.')
cambia(' del Diseño Universal para el Aprendizaje: cómo se lleva a la propuesta',
       ' del principio e), el Diseño Universal para el Aprendizaje: cómo se lleva a la propuesta')
for viejo, nuevo in [(' de Andalucía', ' del principio g), el patrimonio cultural y natural de Andalucía'),
                     (' de lo digital', ' del principio c), las tecnologías de la información y la comunicación')]:
    et = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == 'Ejemplo'.join(['', viejo]) or
              (len(runs(p)) == 3 and texto(runs(p)[1]) == 'Ejemplo' and texto(runs(p)[2]) == viejo)], viejo)
    pon_texto(runs(et)[2], nuevo)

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
