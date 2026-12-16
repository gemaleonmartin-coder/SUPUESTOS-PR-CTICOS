# -*- coding: utf-8 -*-
"""Plantillas v24_38, sobre la v24_37: SOLO la frase de las familias del 4.1.

«Las familias, por su parte, serán informadas por iPasen, por el que también se recabará su
autorización antes de difundir…». Fuera el hueco del cauce (el 9) y su tabla; los huecos
siguientes bajan un número (del 10 al 15 pasan a ser del 9 al 14).

Uso: python3 -I plantillas_v24_38_4_1_familias_ipasen.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.37')
pon_texto(runs(p_ver)[0], 'Versión 24.38 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')


def es_blanco(e):
    return e is not None and e.tag == qn('w:p') and texto(e) == ''


R = tabla_que_empieza('SIEMPRE · RECURSOS, FAMILIAS, ENTORNO Y PROTECCIÓN DE DATOS')
pr_ = parrafos(R)[1]
rs = runs(pr_)
a = una([n for n, r in enumerate(rs) if texto(r) == '. Las familias, por su parte, son informadas mediante '], 'fam')
assert [texto(r) for r in rs[a + 1:a + 4]] == ['[cauce]', '9', ', y por iPasen se recaba su autorización antes de difundir ']
pon_texto(rs[a], '. Las familias, por su parte, serán informadas por iPasen, por el que también se recabará su '
                 'autorización antes de difundir ')
for r in rs[a + 1:a + 4]:
    pr_.remove(r)

# ---------------------------------------------------------------- números dentro de las cajas
CAMBIO = {str(n): str(n - 1) for n in range(10, 16)}
h41 = una([p for p in body.iterchildren(qn('w:p'))
           if texto(p) == '4.1. Intervención a nivel de centro: coordinación docente'], '4.1')
h42 = una([p for p in body.iterchildren(qn('w:p'))
           if texto(p) == '4.2. Intervención a nivel de aula: situación de aprendizaje'], '4.2')
els = []
e = h41.getnext()
while e is not h42:
    els.append(e)
    e = e.getnext()
vistos = []
for x in els:
    if x.tag == qn('w:tbl') and (texto(x).startswith('SIEMPRE') or texto(x).startswith('SEGÚN')
                                 or texto(x).startswith('CIERRE')):
        for r in runs(parrafos(x)[1]):
            if es_numero(r) and texto(r) in CAMBIO:
                vistos.append(texto(r))
                pon_texto(r, CAMBIO[texto(r)])
assert vistos == ['10', '11', '12', '13', '14', '15'], vistos

# ---------------------------------------------------------------- etiquetas: fuera la 9 y su tabla
e9 = una([x for x in els if x.tag == qn('w:p') and runs(x) and texto(runs(x)[0]) == '9  '
          and texto(x).startswith('9  Cauce para informar a las familias')], 'e9')
t9 = e9.getnext()
assert t9.tag == qn('w:tbl') and texto(t9).startswith('PARA TODOS LOS BLOQUES 1.ª OPCIÓN   una reunión informativa')
b9 = t9.getnext()
assert es_blanco(b9) and texto(runs(b9.getnext())[0]) == '10  '
for x in (e9, t9, b9):
    x.getparent().remove(x)
vistos = []
for x in els:
    if x.tag == qn('w:p') and x.getparent() is not None and runs(x) and es_numero(runs(x)[0]):
        n = texto(runs(x)[0]).strip()
        if texto(runs(x)[0]) == n + '  ' and n in CAMBIO:
            vistos.append(n)
            pon_texto(runs(x)[0], CAMBIO[n] + '  ')
assert vistos == ['10', '11', '12', '13', '14', '15'], vistos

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
