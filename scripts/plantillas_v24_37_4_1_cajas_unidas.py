# -*- coding: utf-8 -*-
"""Plantillas v24_37, sobre la v24_36: SOLO el 4.1, con tres cajas unidas, como pediste.

- Los dos niveles + el decreto y el proyecto educativo: una caja.
- El equipo de ciclo + orientación y especialistas: una caja.
- Recursos, información a las familias y protección de datos + familias y entorno: una caja
  (la participación de las familias y el entorno van detrás de la información y la autorización).
Los textos no cambian, salvo el enlace «Más allá de estar informadas, participan…». Mismos huecos.

Uso: python3 -I plantillas_v24_37_4_1_cajas_unidas.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.36')
pon_texto(runs(p_ver)[0], 'Versión 24.37 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')


def pon_cabecera(caja, nuevo):
    rs = runs(parrafos(caja)[0])
    pon_texto(rs[0], nuevo)
    for r in rs[1:]:
        pon_texto(r, '')


def es_blanco(e):
    return e is not None and e.tag == qn('w:p') and texto(e) == ''


def quita_caja(cj):
    """Quita la caja y los párrafos en blanco que la siguen."""
    sig = cj.getnext()
    cj.getparent().remove(cj)
    while es_blanco(sig):
        nx = sig.getnext()
        sig.getparent().remove(sig)
        sig = nx


A = tabla_que_empieza('SIEMPRE · LOS DOS NIVELES')
B = tabla_que_empieza('SIEMPRE · EL DECRETO Y EL PROYECTO EDUCATIVO')
C = tabla_que_empieza('SIEMPRE · EL EQUIPO DE CICLO Y EL PRODUCTO FINAL')
D = tabla_que_empieza('SIEMPRE · ORIENTACIÓN Y ESPECIALISTAS')
R = tabla_que_empieza('SIEMPRE · RECURSOS, INFORMACIÓN A LAS FAMILIAS Y PROTECCIÓN DE DATOS')
F = tabla_que_empieza('SIEMPRE · FAMILIAS Y ENTORNO')
assert A.getnext() is not None and es_blanco(A.getnext()) and es_blanco(A.getnext().getnext()) \
    and A.getnext().getnext().getnext() is B

# ---------------------------------------------------------------- 1. dos niveles + decreto
pa, pb = parrafos(A)[1], parrafos(B)[1]
assert texto(pa) == 'La intervención se articula en dos niveles.'
assert texto(pb).startswith('El primero es el de centro, en el que, de acuerdo con el Decreto 328/2010')
r0 = runs(pb)[0]
pon_texto(r0, 'La intervención se articula en dos niveles. ' + texto(r0))
pon_cabecera(B, 'SIEMPRE · LOS DOS NIVELES, EL DECRETO Y EL PROYECTO EDUCATIVO')
quita_caja(A)

# ---------------------------------------------------------------- 2. equipo de ciclo + orientación y especialistas
pc, pd = parrafos(C)[1], parrafos(D)[1]
assert texto(pc).endswith('que [qué aporta al producto].')
assert texto(pd).startswith('Antes del inicio, como tutora, me reúno con el equipo de orientación')
rd = runs(pd)
pon_texto(rd[0], ' ' + texto(rd[0]))
for r in rd:
    pc.append(r)
pon_cabecera(C, 'SIEMPRE · EL EQUIPO DE CICLO, ORIENTACIÓN Y ESPECIALISTAS')
quita_caja(D)

# ---------------------------------------------------------------- 3. recursos + familias y entorno
pr_, pf = parrafos(R)[1], parrafos(F)[1]
assert texto(pr_).endswith(', al ser el alumnado menor de catorce años.')
assert texto(pf).startswith('Más allá de la información, las familias participan en ')
rf = runs(pf)
assert texto(rf[0]) == 'Más allá de la información, las familias participan en '
pon_texto(rf[0], ' Más allá de estar informadas, participan en ')
for r in rf:
    pr_.append(r)
pon_cabecera(R, 'SIEMPRE · RECURSOS, FAMILIAS, ENTORNO Y PROTECCIÓN DE DATOS')
quita_caja(F)

# ---------------------------------------------------------------- regla de familias
reglas = una([t for t in body.iterchildren(qn('w:tbl')) if texto(t).startswith('EPÍGRAFE Y REGLAS')
              and 'Epígrafe: 4. PROPUESTA DE INTERVENCIÓN' in texto(t)], 'reglas 4.1')
p6 = parrafos(reglas)[6]
rs = runs(p6)
assert texto(rs[2]).startswith('Recursos, información a las familias y protección de datos'), texto(p6)
pon_texto(rs[2], 'Recursos, familias, entorno y protección de datos, siempre y en un mismo bloque. Se dice '
                 '«el alumnado», no «sus hijos e hijas».')
for r in rs[3:]:
    pon_texto(r, '')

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
