# -*- coding: utf-8 -*-
"""Plantillas v24_31, sobre la v24_30: en el 4.2.4, el ejemplo de Mario y el
de Lucía dejan de ser hueco y pasan a ser fijos, válidos para cualquier
supuesto, con lo que llevas siempre en tus supuestos y en tu programación
(el Lector inmersivo y la agenda visual con temporizador; la base de
orientación de las doce UDP, la sesión que va de la evocación a la
metacognición, apartado 5.2, y el rol de cronometrador, figura 24).
Se cambia solo el párrafo 2 del 4.2.4 y la 1.ª opción de sus huecos 1 y 2.

Uso: python3 -I plantillas_v24_31_neae_fijo.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.30')
pon_texto(runs(p_ver)[0], 'Versión 24.31 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

MARIO = 'la docente lee antes en voz alta, como modelo, los textos de cada sesión y la base de orientación del producto, y Mario los vuelve a escuchar con el Lector inmersivo antes de leerlos él'
LUCIA = 'cada sesión se divide en pasos cortos y numerados, desde la evocación de lo aprendido hasta la metacognición, que se presentan en una agenda visual con un temporizador, y en su equipo asume el rol de cronometradora'

# ---------------------------------------------------------------- párrafo 2 del 4.2.4
caja = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: UN EJEMPLO FIJO PARA CADA ESTUDIANTE CON NEAE')
p = parrafos(caja)[1]
rs = runs(p)
assert [texto(r) for r in rs] == [
    'Además, para cada estudiante con NEAE se concreta un ejemplo. Para Mario, con dislexia, conforme al principio '
    'de acción y expresión y a la pauta 5.3, «desarrollar fluidez con apoyo gradual para la práctica y el '
    'desempeño», se emplea el modelado: ', '[qué se hace]', '1',
    '. Para Lucía, con TDAH, conforme al mismo principio y a la pauta 6.3, «organizar la información y los '
    'recursos», se emplea la segmentación de actividades: ', '[qué se hace]', '2', '.']
MOLDE = {'n': copy.deepcopy(rs[0]), 'k': copy.deepcopy(rs[2])}
rehace_parrafo(p, [('n', texto(rs[0]) + MARIO), ('k', '1'),
                   ('n', texto(rs[3]) + LUCIA), ('k', '2'), ('n', '.')], MOLDE)


def primera_opcion(etiqueta_inicio, nuevo, fuente):
    e = parrafo_que_empieza(etiqueta_inicio)
    t = e.getnext()
    assert t.tag == qn('w:tbl') and texto(parrafos(t)[0]) == 'PARA TODOS LOS BLOQUES'
    po = parrafos(t)[1]
    rs = runs(po)
    assert texto(rs[0]) == ' 1.ª OPCIÓN '
    gris = [r for r in rs if texto(r).startswith(' · ')]
    assert len(gris) == 1
    moldes = {'e': copy.deepcopy(rs[0]), 'n': copy.deepcopy(rs[1]), 'g': copy.deepcopy(gris[0])}
    rehace_parrafo(po, [('e', ' 1.ª OPCIÓN '), ('n', '  ' + nuevo + '.'), ('g', fuente)], moldes)


primera_opcion('1  Mario (dislexia), modelado', MARIO,
               ' · Libreta mágica: «lectura previa o en voz alta»; el Lector inmersivo, en todos tus supuestos; '
               'la base de orientación, en las doce UDP de tu programación')
primera_opcion('2  Lucía (TDAH), segmentación de actividades', LUCIA,
               ' · Tus supuestos; manual: «tareas breves y segmentadas»; libreta mágica: «tareas fragmentadas con '
               'pasos numerados»; tu programación: cada sesión, de la evocación a la metacognición (5.2), y el rol '
               'de cronometrador (figura 24)')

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
