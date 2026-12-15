# -*- coding: utf-8 -*-
"""Plantillas v24_18, sobre la v24_17: el párrafo 1 del 4.2.1 es el de tu hoja
(foto del 15 de diciembre de 2026), con los nombres completos:

    La situación de aprendizaje contribuye al objetivo de etapa [X], recogido en
    el artículo 5 del Decreto 101/2023. Conforme al anexo II de la Orden de 30 de
    mayo de 2023, se centra en [área eje] a través de la competencia específica
    [X], referida a [idea], que se desarrolla mediante el bloque de saberes
    básicos [X], y se valorará mediante el criterio de evaluación [código
    parafraseado]. Este anexo de dicha normativa conecta la competencia
    específica con el descriptor operativo [X], que conecta con la competencia
    clave [X], y el anexo III de la misma [Orden vincula] dicho descriptor con
    el objetivo de etapa citado anteriormente.

- En tu hoja falta el verbo de la última frase: se pone «Orden vincula», que es
  lo que ya decía la plantilla.
- En todo el 4.2.1, «objetivo de etapa», nunca «objetivo» a secas (salvo dentro
  de una cita entre comillas).
- Reglas y hueco 2: un descriptor, el bloque de saberes y el criterio
  parafraseado, como en tu hoja.

Uso: python3 -I plantillas_v24_18_concrecion_hoja.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.17')
pon_texto(runs(p_ver)[0], 'Versión 24.18 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el párrafo 1 de tu hoja
caja = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: OBJETIVO DE ETAPA Y COMPETENCIA DEL ÁREA EJE')
ps = parrafos(caja)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 1: OBJETIVO DE ETAPA Y COMPETENCIA DEL ÁREA EJE (EL DE TU HOJA)')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rs = runs(ps[1])
ORDEN = una([texto(r) for r in rs if texto(r).startswith(', recogido en el artículo 5 del Decreto 101/2023. Conforme al anexo II de la Orden de 30 de mayo de 2023, por la que')], 'orden')
assert ORDEN.endswith('(en adelante, Orden de 30 de mayo de 2023), se centra en '), ORDEN
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy(una([r for r in rs if texto(r) == '[desarrollado, con su letra]'], 'hueco')),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '1'], 'número')),
}
rehace_parrafo(ps[1], [
    ('n', 'La situación de aprendizaje contribuye al objetivo de etapa '),
    ('h', '[letra y lo que dice, con tus palabras]'), ('k', '1'),
    ('n', ORDEN), ('h', '[área eje]'),
    ('n', ' a través de la competencia específica '), ('h', '[n.º]'), ('k', '2'),
    ('n', ', referida a '), ('h', '[idea central]'),
    ('n', ', que se desarrolla mediante el bloque de saberes básicos '), ('h', '[descrito, sin código]'),
    ('n', ', y se valorará mediante el criterio de evaluación '), ('h', '[código]'),
    ('n', ', '), ('h', '[criterio parafraseado]'),
    ('n', '. Este anexo de dicha normativa conecta la competencia específica con el descriptor operativo '),
    ('h', '[código]'),
    ('n', ', que conecta con la competencia clave '), ('h', '[nombre, por las letras del descriptor]'),
    ('n', ', y el anexo III de la misma Orden vincula dicho descriptor con el objetivo de etapa citado anteriormente.'),
], MOLDE)

# ---------------------------------------------------------------- reglas y hueco 2
cambia('la competencia del área eje, con su criterio, su saber y dos descriptores;',
       'la competencia del área eje, con su bloque de saberes, su criterio y un descriptor;')
cambia('el anexo II de la Orden la conecta con sus descriptores, y el anexo III vincula uno de ellos con tu objetivo.',
       'el anexo II de la Orden la conecta con un descriptor operativo, y este, con su competencia clave; '
       'y el anexo III vincula ese descriptor con tu objetivo.')
cambia('El criterio del área eje, literal y entre comillas, como en tus supuestos; el de la segunda área, parafraseado.',
       'El criterio, con su código y parafraseado, en las dos áreas, como en tu hoja.')
cambia(' específica del área eje, con su criterio de quinto, su saber y dos descriptores (de tu tabla)',
       ' específica del área eje, con su bloque de saberes, su criterio de quinto y un descriptor (de tu tabla)')

# ---------------------------------------------------------------- «objetivo de etapa» en todo el 4.2.1
inicio = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.1. Concreción curricular'], 'título 4.2.1')
seccion = []
e = inicio.getnext()
while not (e.tag == qn('w:p') and texto(e) == '4.2.2. Metodología'):
    seccion.append(e)
    e = e.getnext()
PATRON = re.compile(r'\b(objetivos?)\b(?! de etapa)')
cambios = 0
for p in [q for el in seccion for q in parrafos(el)]:
    ts = list(p.iter(qn('w:t')))
    completo = ''.join(t.text or '' for t in ts)
    ini_de, fin_de = [], []
    pos = 0
    for t in ts:
        ini_de.append(pos)
        pos += len(t.text or '')
        fin_de.append(pos)
    # de atrás adelante: cada inserción no mueve las que quedan por hacer
    for m in reversed(list(PATRON.finditer(completo))):
        antes_txt = completo[:m.start()]
        if antes_txt.count('«') > antes_txt.count('»'):
            continue  # dentro de una cita: no se toca
        k = next(i for i, f in enumerate(fin_de) if f >= m.end())
        ini_k = ini_de[k]
        assert ini_k <= m.start(), ('partido entre runs', completo[m.start() - 30:m.end() + 30])
        a, b = m.end() - ini_k, ts[k].text
        ts[k].text = b[:a] + ' de etapa' + b[a:]
        ts[k].set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        cambios += 1
print('«objetivo de etapa» añadido:', cambios)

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
