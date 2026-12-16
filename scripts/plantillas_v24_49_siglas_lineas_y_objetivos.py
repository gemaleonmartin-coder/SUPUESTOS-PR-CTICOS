# -*- coding: utf-8 -*-
"""Plantillas v24_49, sobre la v24_48: siglas para las líneas generales y los objetivos de mejora.
En la contextualización, la primera vez que se nombran, van con «(en adelante, LGAP-CC)» y
«(en adelante, OGMRE-CE)»; en el 4.1 se usan solo las siglas, para ahorrar palabras. Se ajustan las
reglas de los dos apartados. La norma literal del artículo 21.3 no se toca.

Uso: python3 -I plantillas_v24_49_siglas_lineas_y_objetivos.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.48')
pon_texto(runs(p_ver)[0], 'Versión 24.49 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

LIN = 'líneas generales de actuación pedagógica y la concreción curricular'
OBJ = 'objetivos generales destinados a la mejora del rendimiento escolar y de la calidad educativa del centro'


def en_run(p, viejo, nuevo):
    r = una([r for r in runs(p) if viejo in texto(r)], viejo[:40])
    t = texto(r)
    assert t.count(viejo) == 1, t
    pon_texto(r, t.replace(viejo, nuevo))


def parrafo_con(empieza, contiene):
    return una([p for p in body.iter(qn('w:p')) if texto(p).startswith(empieza) and contiene in texto(p)],
               empieza[:40])


# ---------------------------------------------------------------- contextualización: el párrafo del centro
pc = parrafo_con('Por lo que respecta al centro, se trata de un colegio', LIN)
en_run(pc, 'entre sus ' + LIN + ', ', 'entre sus ' + LIN + ' (en adelante, LGAP-CC), ')
en_run(pc, 'entre sus ' + OBJ + ', ', 'entre sus ' + OBJ + ' (en adelante, OGMRE-CE), ')

# regla de la contextualización
pr = parrafo_con('•Con los nombres del Decreto 483/2026', LIN)
en_run(pr, '«' + LIN + '» y «' + OBJ + '».',
       '«' + LIN + '» y «' + OBJ + '», la primera vez con sus siglas: (en adelante, LGAP-CC) y (en adelante, '
       'OGMRE-CE). En el 4.1 ya solo van las siglas.')

# ---------------------------------------------------------------- 4.1: el bloque de los dos niveles
CAJA = tabla_que_empieza('SIEMPRE · LOS DOS NIVELES, EL DECRETO Y EL PROYECTO EDUCATIVO')
p = parrafos(CAJA)[1]
en_run(p, 'el proyecto educativo recoge los ' + OBJ + ', las ' + LIN + ', y los criterios pedagógicos del centro',
       'el proyecto educativo recoge los OGMRE-CE, las LGAP-CC y los criterios pedagógicos del centro')

# reglas del 4.1
pr = parrafo_con('•Se abre con «La intervención se articula en dos niveles.»', 'objetivos de mejora')
en_run(pr, 'Las líneas generales y los objetivos de mejora solo se citan, no se explican.',
       'Los objetivos de mejora y las líneas generales solo se citan, con sus siglas de la contextualización '
       '(OGMRE-CE y LGAP-CC), no se explican.')
pr = parrafo_con('•El Decreto 328/2010, con su título entero', 'letras a, b y c')
en_run(pr, 'Del artículo 21.3, los nombres oficiales de las letras a, b y c.',
       'Del artículo 21.3, las letras a y b, con sus siglas, y la c, con su nombre oficial.')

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
