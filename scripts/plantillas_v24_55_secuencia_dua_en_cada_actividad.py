# -*- coding: utf-8 -*-
"""Plantillas v24_55, sobre la v24_53 (sin las sesiones por actividad de la v24_54, que salieron de un
error de dictado: «día» era «DUA»): en el 4.2.3, cada actividad con su DUA. A la motivación (3.1), la
estructuración (8.2) y la conclusión (7.2) se suman la exploración, con los lápices al centro (principio de
acción y expresión, pauta 5.3: en tu programación, la exploración es «P3, pauta 5: mayor apoyo»), y la
aplicación, con más tiempo para quien lo necesita (principio de acción y expresión, pauta 4.1: «P3, pauta 4:
mayor tiempo»). La regla del DUA lo recoge.

Uso: python3 -I plantillas_v24_55_secuencia_dua_en_cada_actividad.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.53')
pon_texto(runs(p_ver)[0], 'Versión 24.55 · 16 de diciembre de 2026')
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


FASES = caja('SIEMPRE · PÁRRAFOS 2 A 6')
REG = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
exp_, est, apl = parrafos(FASES)[2:5]
assert texto(exp_).startswith('Exploración') and texto(apl).startswith('Aplicación')

r = una([r for r in runs(exp_) if texto(r) == '. Con los lápices al centro, cada equipo explora e investiga '], 'lápices')
pon_texto(r, '. Con los lápices al centro (DUA: principio de acción y expresión, pauta 5.3), cada equipo explora e '
             'investiga ')

assert texto(apl) == 'Aplicación (sesiones 9 a 11). «[Nombre]»: [qué se hace].', texto(apl)
r = runs(apl)[-1]
assert texto(r) == '.'
pon_texto(r, ', con más tiempo para quien lo necesita (DUA: principio de acción y expresión, pauta 4.1).')

q = una([q for q in parrafos(REG) if texto(q).startswith('•El DUA para todo el grupo')], 'regla DUA')
rr = runs(q)[-1]
t = texto(rr)
V1 = ('La 3.1, del principio de representación, fija en la motivación; la 8.2 y la 7.2, del principio de compromiso, '
      'a lo largo del desarrollo.')
assert t.count(V1) == 1, t
pon_texto(rr, t.replace(V1, 'Uno en cada actividad: la 3.1 (representación), en la motivación; la 5.3 (acción y '
                            'expresión), en la exploración, con los lápices al centro; la 8.2 (compromiso), en la '
                            'estructuración; la 4.1 (acción y expresión), en la aplicación, con más tiempo para quien '
                            'lo necesita, y la 7.2 (compromiso), en la conclusión. La 5.3 y la 4.1 salen de tu '
                            'programación: «P3, pauta 5: mayor apoyo» y «P3, pauta 4: mayor tiempo».'))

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
