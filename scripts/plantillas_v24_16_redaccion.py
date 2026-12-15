# -*- coding: utf-8 -*-
"""Plantillas v24_16, sobre la v24_15: mejor redacción en la metodología (4.2.2).

- «que según [autor] [rasgo] y que aquí se concreta en [despliegue]» pasa a
  «que, según [autor (año)], [rasgo esencial], y que en esta situación de
  aprendizaje se materializa en [despliegue]».
- «Así, como pide el artículo 7.2…» pasa a «En consonancia con el artículo
  7.2 del Decreto 101/2023, …».
- «Esta forma de trabajar concreta, además, los principios…» pasa a «Esta
  forma de trabajar permite, además, llevar a la práctica los principios…».
- El ejemplo del tema 1, con la misma redacción.
- Hueco 1 y sus opciones, sin «se concreta»: «cómo se materializa», «Se
  materializa en el servicio…» y, en el aprendizaje basado en retos, «la
  traduce en una pregunta esencial».

Las citas literales de tus supuestos («Así lo escribiste…») no se tocan.

Uso: python3 -I plantillas_v24_16_redaccion.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.15')
pon_texto(runs(p_ver)[0], 'Versión 24.16 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- párrafo 1
caja_p1 = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: LA METODOLOGÍA PRINCIPAL, AL SERVICIO DEL RETO')
p1 = parrafos(caja_p1)[1]
rs = runs(p1)
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy(una([r for r in rs if texto(r) == '[reto]'], 'hueco')),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '1'], 'número')),
}
assert 'y que aquí se concreta en ' in texto(p1) and 'Así, como pide el artículo 7.2' in texto(p1)
rehace_parrafo(p1, [
    ('n', 'Para afrontar el reto de '), ('h', '[reto]'),
    ('n', ', la propuesta se articula mediante '), ('h', '[metodología principal]'), ('k', '1'),
    ('n', ', que, según '), ('h', '[autor (año)]'), ('n', ', '), ('h', '[rasgo esencial]'),
    ('n', ', y que en esta situación de aprendizaje se materializa en '), ('h', '[despliegue]'),
    ('n', '. En consonancia con el artículo 7.2 del Decreto 101/2023, la metodología es activa, '
          'motivadora y participativa, parte de los intereses del alumnado y combina el trabajo '
          'individual ('),
    ('h', '[ejemplo]'), ('k', '2'),
    ('n', '), el cooperativo ('), ('h', '[ejemplo]'), ('k', '3'),
    ('n', ') y el aprendizaje entre iguales ('), ('h', '[ejemplo]'), ('k', '4'),
    ('n', '). Los equipos, heterogéneos y con roles rotativos, emplean técnicas cooperativas '
          '(Alonso et al., 2024) como '),
    ('h', '[técnica 1]'), ('k', '5'), ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', ', y '), ('h', '[técnica 2]'), ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- párrafo 2
caja_p2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: LOS PRINCIPIOS DEL ARTÍCULO 6')
r = una([r for r in caja_p2.iter(qn('w:r'))
         if 'Esta forma de trabajar concreta, además, los principios pedagógicos' in texto(r)], 'párrafo 2')
pon_texto(r, texto(r).replace('Esta forma de trabajar concreta, además, los principios pedagógicos',
                              'Esta forma de trabajar permite, además, llevar a la práctica los '
                              'principios pedagógicos'))

# ---------------------------------------------------------------- ejemplo del tema 1
caja_ej = una([t for t in body.iterchildren(qn('w:tbl'))
               if 'Con los datos de tu tema 1 · «Abuelos en juego»' in texto(t)], 'ejemplo tema 1')
ps = parrafos(caja_ej)
EJ = [
    'Para afrontar el reto de mejorar la salud de los abuelos y la propia a través del juego, la '
    'propuesta se articula mediante el aprendizaje-servicio, que, según Batlle (2020), integra en un '
    'mismo proyecto el aprendizaje curricular y un servicio a la comunidad, y que en esta situación de '
    'aprendizaje se materializa en una mañana activa y una guía de juegos contra el sedentarismo de los '
    'abuelos y del propio alumnado, en alianza con el centro de salud. En consonancia con el artículo '
    '7.2 del Decreto 101/2023, la metodología es activa, motivadora y participativa, parte de los '
    'intereses del alumnado y combina el trabajo individual (cada estudiante entrevista a un abuelo o '
    'una abuela), el cooperativo (cada equipo adapta un juego) y el aprendizaje entre iguales (los '
    'ensayos en pareja como monitores). Los equipos, heterogéneos y con roles rotativos, emplean '
    'técnicas cooperativas (Alonso et al., 2024) como el 1-2-4, en el que cada estudiante piensa su '
    'respuesta, la contrasta en pareja y el equipo acuerda la mejor, y el folio giratorio, en el que '
    'cada miembro redacta una parte de la ficha y pasa el folio al siguiente.',
    'Esta forma de trabajar permite, además, llevar a la práctica los principios pedagógicos del '
    'artículo 6 del Decreto 101/2023, en especial la realización de proyectos significativos para el '
    'alumnado (letra i), con el servicio a los abuelos, y el patrimonio cultural de Andalucía y su '
    'folclore (letra g), con los juegos populares.',
]
assert texto(ps[2]).startswith('Para afrontar el reto de mejorar la salud')
assert texto(ps[3]).startswith('Esta forma de trabajar concreta, además')
for p, txt in zip(ps[2:4], EJ):
    rs = runs(p)
    pon_texto(rs[0], txt)
    for r in rs[1:]:
        pon_texto(r, '')

# ---------------------------------------------------------------- hueco 1, sin «se concreta»
cambia(' principal: qué es, su autor y cómo se concreta', ' principal: qué es, su autor y cómo se materializa')
cambia('Se concreta en el servicio, que es el producto final', 'Se materializa en el servicio, que es el producto final')
cambia('Parte de una idea general, la concreta en una pregunta esencial',
       'Parte de una idea general, la traduce en una pregunta esencial')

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
