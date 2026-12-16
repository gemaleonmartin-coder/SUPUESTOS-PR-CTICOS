# -*- coding: utf-8 -*-
"""Plantillas v24_43, sobre la v24_42: SOLO la secuencia didáctica (4.2.3):
- arriba, una mini introducción de dos líneas: el título, las sesiones y el ODS, con tus palabras
  de los supuestos («La secuencia se desarrolla en doce sesiones… y se organiza en cinco fases»);
- el bloque de los materiales, la cultura andaluza y las familias, con sus huecos y sus ejemplos,
  pasa abajo, justo antes del párrafo final, y es el párrafo 7;
- los huecos se renumeran por su nuevo orden: los de las fases (5, 6 y 7) pasan a 1, 2 y 3; los de
  los materiales (1 a 4), a 4, 5, 6 y 7; los del párrafo final (8, 9 y 10) no cambian;
- la regla de apertura, con el nuevo orden.

Uso: python3 -I plantillas_v24_43_secuencia_mini_introduccion.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.42')
pon_texto(runs(p_ver)[0], 'Versión 24.43 · 16 de diciembre de 2026')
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


def run_de(p, empieza):
    return una([r for r in runs(p) if texto(r).startswith(empieza)], empieza)


def renumera(p, viejos, nuevos):
    nums = [r for r in runs(p) if es_numero(r)]
    assert [texto(r) for r in nums] == viejos, [texto(r) for r in nums]
    for r, n in zip(nums, nuevos):
        pon_texto(r, n)


REGLAS = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
MAT = caja('SIEMPRE · PÁRRAFO 1: MATERIALES, CULTURA ANDALUZA Y FAMILIAS')
FASES = caja('SIEMPRE · PÁRRAFOS 2 A 6')
FINAL = caja('SIEMPRE · PÁRRAFO FINAL: EN CONJUNTO')
NOTA = una([x for x in els if x.tag == qn('w:p') and texto(x).startswith('En tu programación, P1 es el compromiso')],
           'nota del DUA')
assert REGLAS.getnext().getnext() is MAT and NOTA.getnext() is FINAL
ETQ = {n: etq(n, ini) for n, ini in [('1', 'Materiales variados'), ('2', 'Herramienta digital'),
                                     ('3', 'Elemento andaluz'), ('4', 'Cómo participan las familias'),
                                     ('5', 'Evaluación inicial'), ('6', 'Evidencias'),
                                     ('7', 'Actividad complementaria: lo que aporta')]}

# la regla de apertura
pr = una([p for p in parrafos(REGLAS) if texto(p).startswith('•Se abre con los materiales')], 'regla apertura')
r = run_de(pr, 'Se abre con los materiales')
assert texto(r) == ('Se abre con los materiales, la cultura andaluza y las familias. Las sesiones, la efeméride '
                    'y el reto ya están en el 4.2: no se repiten.'), texto(r)
pon_texto(r, 'Se abre con una mini introducción de dos líneas: el título, las sesiones y el ODS. Los materiales, '
             'la cultura andaluza y las familias van abajo, antes del párrafo final. La efeméride y el reto ya '
             'están en el 4.2: no se repiten.')

# la mini introducción, en una caja amarilla igual que la de los materiales
MINI = copy.deepcopy(MAT)
cab, txt = parrafos(MINI)[0], parrafos(MINI)[1]
assert len(parrafos(MINI)) == 2
pon_texto(runs(cab)[0], 'SIEMPRE · PÁRRAFO 1: EL TÍTULO, LAS SESIONES Y EL ODS')
for r in runs(cab)[1:]:
    pon_texto(r, '')
M = moldes_de(txt)
assert M['n'].find(qn('w:rPr')) is None or M['n'].find(qn('w:rPr')).find(qn('w:b')) is None
rehace_parrafo(txt, [
    ('n', 'La secuencia «'), ('h', '[título]'),
    ('n', '» se desarrolla en doce sesiones, se organiza en cinco fases y contribuye al ODS '),
    ('h', '[n.º]'), ('n', ', '), ('h', '[nombre]'), ('n', '.'),
], M)

# el bloque de los materiales (su caja, sus huecos y sus ejemplos), abajo, antes del párrafo final
bloque = []
x = MAT
while x is not FASES:
    bloque.append(x)
    x = x.getnext()
assert bloque[-1].tag == qn('w:p') and texto(bloque[-1]) == ''
blanco = copy.deepcopy(bloque[-1])
for q in bloque:
    FINAL.addprevious(q)
REGLAS.getnext().addnext(MINI)
MINI.addnext(blanco)
assert blanco.getnext() is FASES

# la caja de los materiales es ahora el párrafo 7
rc = run_de(parrafos(MAT)[0], 'SIEMPRE · PÁRRAFO 1: MATERIALES')
pon_texto(rc, texto(rc).replace('PÁRRAFO 1:', 'PÁRRAFO 7:', 1))

# los números, por el nuevo orden
for p in parrafos(FASES)[1:]:
    nums = [texto(r) for r in runs(p) if es_numero(r)]
    if nums:
        renumera(p, nums, [str(int(n) - 4) for n in nums])
renumera(parrafos(MAT)[1], ['1', '2', '3', '4'], ['4', '5', '6', '7'])
for viejo, nuevo in [('1', '4'), ('2', '5'), ('3', '6'), ('4', '7'), ('5', '1'), ('6', '2'), ('7', '3')]:
    pon_texto(runs(ETQ[viejo])[0], nuevo + '  ')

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
