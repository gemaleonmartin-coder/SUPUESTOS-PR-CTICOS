# -*- coding: utf-8 -*-
"""Plantillas v24_40, sobre la v24_39: SOLO el párrafo final de la secuencia didáctica (4.2.3),
rellenado con lo que va en todas las secuencias:
- escenarios: el aula y el hogar, siempre (las familias participan desde casa), y [otros escenarios];
- procesos cognitivos: el creativo, al crear el producto final o el mural, y el reflexivo, al debatir en
  asamblea lo aprendido, siempre; cambia solo uno;
- recursos digitales: la pizarra digital, el carro de portátiles y Google Classroom (tu programación);
- técnicas cooperativas: el 1-2-4, el folio giratorio y los lápices al centro (tus supuestos y la figura 22).
Con ello, la regla del párrafo final, el hueco 11 y sus ejemplos; el hueco 12 sale y el 13 pasa a 12.

Uso: python3 -I plantillas_v24_40_secuencia_parrafo_final.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.39')
pon_texto(runs(p_ver)[0], 'Versión 24.40 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el tramo del 4.2.3
h = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.3. Secuencia didáctica'], '4.2.3')
fin = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.4. Atención a la diversidad'], '4.2.4')
els = []
e = h.getnext()
while e is not fin:
    els.append(e)
    e = e.getnext()


def caja(cabecera):
    return una([x for x in els if x.tag == qn('w:tbl') and texto(x).startswith(cabecera)], cabecera)


def etq(n, empieza):
    return una([x for x in els if x.tag == qn('w:p') and runs(x) and texto(runs(x)[0]) == n + '  '
                and texto(x)[len(n) + 2:].startswith(empieza)], n + ' ' + empieza)


# reglas: el párrafo final
REGLAS = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
pr = una([p for p in parrafos(REGLAS) if texto(p).startswith('•Párrafo final')], 'regla final')
r = runs(pr)[-1]
assert texto(r) == ('Párrafo final: los tres contextos, los agrupamientos y los escenarios, tres procesos '
                    'cognitivos con su ejercicio, las técnicas cooperativas y la actividad complementaria.')
pon_texto(r, 'Párrafo final: los tres contextos, los agrupamientos y los escenarios, tres procesos cognitivos '
             'con su ejercicio (el creativo y el reflexivo, siempre), los recursos digitales, las técnicas '
             'cooperativas y la actividad complementaria.')

# el bloque amarillo del párrafo final
FINAL = caja('SIEMPRE · PÁRRAFO FINAL: EN CONJUNTO')
pf = parrafos(FINAL)[1]
M = moldes_de(pf)
rehace_parrafo(pf, [
    ('n', 'En conjunto, la secuencia recorre el contexto primario o familiar, con '), ('h', '[ejemplo]'), ('k', '9'),
    ('n', '; el secundario o escolar, con '), ('h', '[ejemplo]'),
    ('n', '; y el terciario, institucional y social, con '), ('h', '[ejemplo]'),
    ('n', '. Alterna el trabajo individual, por parejas, en pequeño grupo y en gran grupo, en escenarios como '
          'el aula, el hogar y '), ('h', '[otros escenarios]'), ('k', '10'),
    ('n', ', y moviliza procesos cognitivos como el '), ('h', '[proceso]'), ('k', '11'),
    ('n', ', al '), ('h', '[ejercicio]'),
    ('n', ', el creativo, al crear '), ('h', '[el producto final o el mural]'),
    ('n', ', y el reflexivo, al debatir en asamblea lo aprendido. Emplea recursos digitales como la pizarra '
          'digital, el carro de portátiles y Google Classroom, técnicas cooperativas como el 1-2-4, el folio '
          'giratorio y los lápices al centro, y una actividad complementaria, '), ('h', '[cuál]'), ('k', '12'),
    ('n', ', en la que confluyen '), ('h', '[qué aporta]'), ('n', '.'),
], M)

# hueco 11: solo cambia uno
E11 = etq('11', 'Tres procesos cognitivos')
pon_etiqueta(E11, '11', 'El', ' proceso cognitivo que cambia, con su ejercicio (los nueve, en la tabla de abajo)')
T11 = E11.getnext()
while T11.tag != qn('w:tbl'):
    T11 = T11.getnext()
assert texto(T11).startswith('PARA TODOS LOS BLOQUES')
p1 = parrafos(T11)[1]
rs = runs(p1)
assert texto(rs[0]) == ' 1.ª OPCIÓN ' and texto(rs[1]).startswith('  Tres de distinta complejidad')
pon_texto(rs[1], '  Van siempre el creativo, al crear el producto final o completar el mural, y el reflexivo, '
                 'al debatir en asamblea lo aprendido. El que cambia es uno de los otros siete, con un '
                 'ejercicio de la secuencia, como en tu programación, donde a lo largo del curso «se equilibran '
                 'los de menor y mayor complejidad».')
pon_texto(rs[2], ' · Tu programación, 5.2.1; la asamblea, para compartir, debatir y celebrar, en la figura 22')

for t, viejo, nuevo in [
    ('BLOQUE GENERAL', '«…y moviliza procesos cognitivos como el analítico, al analizar las reglas de varios juegos, '
     'el lógico, al calcular la probabilidad con la regla de Laplace, y el creativo, al diseñar un juego en el que '
     'nadie pierda»',
     '«…y moviliza procesos cognitivos como el analítico, al analizar las reglas de varios juegos, el '
     'creativo, al diseñar un juego en el que nadie pierda, y el reflexivo, al debatir en asamblea lo aprendido»'),
    ('BLOQUE DE LENGUA', '«…y moviliza procesos cognitivos como el crítico, al separar los tópicos de los hechos, '
     'el deliberativo, al elegir sus pruebas, y el creativo, al redactar el alegato»',
     '«…y moviliza procesos cognitivos como el crítico, al separar los tópicos de los hechos, el creativo, al '
     'redactar el alegato, y el reflexivo, al debatir en asamblea lo aprendido»')]:
    r = una([r for x in els if x.tag == qn('w:tbl') and texto(x).startswith(t) for r in x.iter(qn('w:r'))
             if texto(r) == viejo], viejo[:40])
    pon_texto(r, nuevo)

# hueco 12 (técnicas): ya está escrito en el bloque; fuera su etiqueta, y el 13 pasa a 12
E12 = etq('12', 'Técnicas cooperativas')
b = E12.getnext()
assert b.tag == qn('w:p') and texto(b) == ''
body.remove(E12)
body.remove(b)
E13 = etq('13', 'Actividad complementaria')
pon_texto(runs(E13)[0], '12  ')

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
