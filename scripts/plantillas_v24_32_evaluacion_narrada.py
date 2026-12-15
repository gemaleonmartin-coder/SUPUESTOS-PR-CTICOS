# -*- coding: utf-8 -*-
"""Plantillas v24_32, sobre la v24_31: SOLO se reescriben los dos bloques
amarillos del 4.2.5, sin «como» ni «y,» encadenados, y enlazados con la
concreción curricular (los criterios), la secuencia (una evidencia por fase)
y la atención a la diversidad (Mario y Lucía). Mismos huecos (1 a 4), mismo
orden. Normativa: Orden de 30 de mayo de 2023, artículos 9.1 y 10.7; las
primeras evidencias para retroalimentar y la final para calificar, de tu
programación (7.1.1 y 7.1.3).

Uso: python3 -I plantillas_v24_32_evaluacion_narrada.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.31')
pon_texto(runs(p_ver)[0], 'Versión 24.32 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

def moldes_de(p):
    rs = runs(p)
    return {'n': copy.deepcopy([r for r in rs if not es_numero(r) and not texto(r).startswith('[')][0]),
            'h': copy.deepcopy([r for r in rs if texto(r).startswith('[')][0]),
            'k': copy.deepcopy([r for r in rs if es_numero(r)][0])}


# ---------------------------------------------------------------- 4.2.5, párrafo 1
c1 = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: LA EVALUACIÓN DEL ALUMNADO Y LA CALIFICACIÓN')
p1 = parrafos(c1)[1]
assert texto(p1).startswith('Conforme al artículo 9.1 de la Orden de 30 de mayo de 2023, los criterios de evaluación')
assert [texto(r) for r in runs(p1) if es_numero(r)] == ['1', '2', '3']
rehace_parrafo(p1, [
    ('n', 'La evaluación cierra el recorrido que abrió la concreción curricular, ya que, conforme al artículo 9.1 '
          'de la Orden de 30 de mayo de 2023, sus referentes son los criterios de evaluación, en este caso, '),
    ('h', '[los criterios del 4.2.1]'), ('k', '1'),
    ('n', '. Su alcance, además, no se limita al alumnado, sino que llega también a las medidas de atención a la '
          'diversidad y a la propia práctica docente. Para valorar el aprendizaje se diferencian tres elementos: la '
          'técnica, que es el procedimiento con el que se recoge la información; el instrumento, que es la '
          'herramienta que la registra; y la evidencia, que es el ejercicio o el producto que muestra el '
          'aprendizaje. Desde la evaluación inicial hasta el producto final, cada fase de la secuencia deja su '
          'evidencia. En la '),
    ('h', '[fase]'), ('k', '2'), ('n', ', por ejemplo, '), ('h', '[el ejercicio]'),
    ('n', ' es la evidencia del criterio '), ('h', '[código]'),
    ('n', ', que la docente recoge mediante '), ('h', '[la técnica]'),
    ('n', ' para registrarla en '), ('h', '[el instrumento]'),
    ('n', '. Estas primeras evidencias sirven para retroalimentar al alumnado y darle tiempo a mejorar, de modo '
          'que la calificación llega al final, cuando se aplica a '),
    ('h', '[la evidencia final]'), ('k', '3'),
    ('n', ' la rúbrica del criterio del cuaderno de clase de Séneca.'),
], moldes_de(p1))

# ---------------------------------------------------------------- 4.2.5, párrafo 2
c2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: LAS MEDIDAS DE ATENCIÓN A LA DIVERSIDAD Y LA PRÁCTICA DOCENTE')
p2 = parrafos(c2)[1]
assert texto(p2).startswith('En cuanto a las medidas de atención a la diversidad y a la práctica docente')
assert [texto(r) for r in runs(p2) if es_numero(r)] == ['4']
rehace_parrafo(p2, [
    ('n', 'Las medidas de atención a la diversidad previstas para Mario y Lucía se evalúan de la misma manera '
          'que la práctica docente, que el artículo 10.7 de la misma Orden encomienda evaluar al propio '
          'profesorado. En ambos casos, la técnica es la observación, cuya información se registra en dos '
          'instrumentos: la lista de cotejo y la escala de observación. Las evidencias, por su parte, son el '
          'diario docente y el propio desarrollo de la atención a la diversidad a lo largo de las doce sesiones. '
          'En esta evaluación intervienen '),
    ('h', '[agentes]'), ('k', '4'),
    ('n', '. Sus conclusiones permiten ajustar la enseñanza, pues el mismo artículo 9.1 convierte la evaluación '
          'en un instrumento para mejorar la enseñanza y el aprendizaje.'),
], moldes_de(p2))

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
