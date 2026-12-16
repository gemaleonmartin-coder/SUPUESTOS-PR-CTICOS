# -*- coding: utf-8 -*-
"""Plantillas v24_53, sobre la v24_52: en la motivación y activación del 4.2.3, el debate del 1-2-4 es
evidencia del criterio 3.2.a de Lengua de la programación, «(Evidencia: debate, LCL3.2.a)». La regla lo
recoge.

Uso: python3 -I plantillas_v24_53_secuencia_debate_evidencia.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.52')
pon_texto(runs(p_ver)[0], 'Versión 24.53 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

h = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.3. Secuencia didáctica'], '4.2.3')
fin = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.4. Atención a la diversidad'], '4.2.4')
els = []
e = h.getnext()
while e is not fin:
    els.append(e)
    e = e.getnext()


def caja(cabecera):
    return una([x for x in els if x.tag == qn('w:tbl') and texto(x).startswith(cabecera)], cabecera)


# ---------------------------------------------------------------- motivación: el debate, evidencia
mot = parrafos(caja('SIEMPRE · PÁRRAFOS 2 A 6'))[1]
assert texto(mot).startswith('Motivación y activación')
r = una([r for r in runs(mot) if texto(r).startswith('. Después, con un 1-2-4, el grupo debate ')], 'debate')
r2 = r.getnext()
while r2.tag != qn('w:r'):
    r2 = r2.getnext()
assert texto(r2) == '[qué]'
r3 = r2.getnext()
while r3.tag != qn('w:r'):
    r3 = r3.getnext()
assert texto(r3).startswith(' hasta llegar a una conclusión común, que recoge en '), texto(r3)
pon_texto(r3, ' (Evidencia: debate, LCL3.2.a)' + texto(r3))

# ---------------------------------------------------------------- la regla
REG = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
q = una([q for q in parrafos(REG) if texto(q).startswith('•Cinco fases con nombre')], 'regla fases')
rr = runs(q)[-1]
t = texto(rr)
V1 = 'y después el debate; al final, el mural con los datos obtenidos.'
assert t.count(V1) == 1, t
pon_texto(rr, t.replace(V1, 'y después el debate, que es evidencia del criterio 3.2.a de Lengua, «Participar en '
                             'interacciones orales, respetando las normas de la cortesía lingüística», si está en tu '
                             'concreción curricular: «(Evidencia: debate, LCL3.2.a)»; al final, el mural con los datos '
                             'obtenidos.'))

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
