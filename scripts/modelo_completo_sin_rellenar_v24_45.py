# -*- coding: utf-8 -*-
"""Modelo completo de supuesto, sin rellenar: las cajas amarillas de las plantillas v24_45, en el
orden del examen y con los epígrafes de cada apartado, para ver cómo se vería y contar las palabras.
Cada hueco cuenta con su texto entre corchetes; los números pequeños de los huecos se quitan. Los
bloques «Según el supuesto» del 4.1 van aparte, en gris, y no cuentan en el total.

Uso: python3 -I modelo_completo_sin_rellenar_v24_45.py PLANTILLAS.docx SALIDA.docx
"""
import copy
import re
import sys

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def relleno(t):
    for s in t.iter(qn('w:shd')):
        f = s.get(qn('w:fill'))
        if f and f != 'auto':
            return f


def es_numero(r):
    c = r.find(qn('w:rPr'))
    col = c.find(qn('w:color')) if c is not None else None
    return col is not None and col.get(qn('w:val')) == 'D97706'


def palabras(ps):
    return sum(len(texto(p).split()) for p in ps)


# ---------------------------------------------------------------- recoger las cajas, por apartado
APARTADOS = [  # (inicio del encabezado en la plantilla, epígrafes del examen)
    ('1. Introducción y justificación', ['1. INTRODUCCIÓN Y JUSTIFICACIÓN']),
    ('2. Contextualización', ['2. CONTEXTUALIZACIÓN']),
    ('3. Marco teórico y normativo', ['3. MARCO TEÓRICO Y NORMATIVO']),
    ('4.1. Intervención a nivel de centro', ['4. PROPUESTA DE INTERVENCIÓN', '4.1. A NIVEL DE CENTRO: COORDINACIÓN DOCENTE']),
    ('4.2. Intervención a nivel de aula', ['4.2. A NIVEL DE AULA: SITUACIÓN DE APRENDIZAJE «[TÍTULO]»']),
    ('4.2.1. Concreción curricular', ['4.2.1. CONCRECIÓN CURRICULAR']),
    ('4.2.2. Metodología', ['4.2.2. METODOLOGÍA']),
    ('4.2.3. Secuencia didáctica', ['4.2.3. SECUENCIA DIDÁCTICA']),
    ('4.2.4. Atención a la diversidad', ['4.2.4. ATENCIÓN A LA DIVERSIDAD']),
    ('4.2.5. Evaluación', ['4.2.5. EVALUACIÓN']),
    ('5. Conclusión', ['5. CONCLUSIÓN']),
]
datos = {a: {'fijo': [], 'opcional': []} for a, _ in APARTADOS}
actual = None
for e in body.iterchildren():
    if e.tag == qn('w:p'):
        t = texto(e)
        for a, _ in APARTADOS:
            if t.startswith(a) and not re.search(r'\d+$', t):   # el encabezado, no la línea del índice
                actual = a
    elif e.tag == qn('w:tbl') and actual and relleno(e) == 'FFF8E1':
        ps = list(e.iter(qn('w:p')))
        cab = texto(ps[0])
        cuerpo = []
        for p in ps[1:]:
            q = copy.deepcopy(p)
            for r in q.findall(qn('w:r')):
                if es_numero(r):
                    q.remove(r)
            if texto(q).strip():
                cuerpo.append(q)
        clave = 'opcional' if cab.startswith('SEGÚN EL SUPUESTO') else 'fijo'
        datos[actual][clave].append((cab, cuerpo))
for a, _ in APARTADOS:
    assert datos[a]['fijo'], a

# ---------------------------------------------------------------- vaciar el documento
sect = body.find(qn('w:sectPr'))
for e in list(body.iterchildren()):
    if e is not sect:
        body.remove(e)
for parte in [s.header for s in d.sections] + [s.footer for s in d.sections]:
    for p in parte.paragraphs:
        if p.text.strip() and not p.text.strip().isdigit():
            for r in p.runs:
                r.text = ''

GRIS = RGBColor(0x66, 0x66, 0x66)


def parrafo(txt='', tam=11, negrita=False, gris=False, cursiva=False, despues=6, antes=0, centrado=False):
    p = d.add_paragraph()
    p.paragraph_format.space_after = Pt(despues)
    p.paragraph_format.space_before = Pt(antes)
    if centrado:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if txt:
        r = p.add_run(txt)
        r.font.size = Pt(tam)
        r.bold = negrita
        r.italic = cursiva
        if gris:
            r.font.color.rgb = GRIS
    return p


def mete(ps):
    for p in ps:
        q = copy.deepcopy(p)
        sect.addprevious(q)


def punto(n):
    return f'{n:,}'.replace(',', '.')


# recuentos
cuentas = []
acum = 0
for a, epis in APARTADOS:
    n = sum(palabras(c) for _, c in datos[a]['fijo'])
    acum += n
    cuentas.append((a, epis, n, acum))
total = acum
hasta_secuencia = dict((a, ac) for a, _, _, ac in cuentas)['4.2.3. Secuencia didáctica']
opc = [(cab, palabras(c)) for cab, c in datos['4.1. Intervención a nivel de centro']['opcional']]

# ---------------------------------------------------------------- portada y tabla de recuento
parrafo('Modelo completo de supuesto, sin rellenar', tam=18, negrita=True, despues=4)
parrafo('Las cajas amarillas de las plantillas, versión 24.45, en el orden del examen. Cada hueco cuenta '
        'con su texto entre corchetes; al rellenarlo, el texto crece (en el 4.1, alrededor de un 10 %).',
        tam=10, gris=True, cursiva=True, despues=10)
parrafo(f'Total: {punto(total)} palabras. Hasta la secuencia didáctica, que es lo que cuenta para tu '
        f'máximo de 2.600: {punto(hasta_secuencia)}.', tam=12, negrita=True, despues=8)

tabla = d.add_table(rows=1, cols=3)
tabla.style = d.styles['Table Grid']
for c, t in zip(tabla.rows[0].cells, ['Apartado', 'Palabras', 'Acumulado']):
    c.text = ''
    r = c.paragraphs[0].add_run(t)
    r.bold = True
    r.font.size = Pt(10)
for a, epis, n, ac in cuentas:
    fila = tabla.add_row().cells
    for c, t in zip(fila, [epis[-1].replace('4.1. A NIVEL DE CENTRO: COORDINACIÓN DOCENTE', '4.1. A NIVEL DE CENTRO'),
                           punto(n), punto(ac)]):
        c.text = ''
        r = c.paragraphs[0].add_run(t)
        r.font.size = Pt(10)
        if a == '4.2.3. Secuencia didáctica':
            r.bold = True
tabla.autofit = False
ANCHOS = [Cm(12), Cm(2.6), Cm(2.6)]
for col, w in zip(tabla._tbl.tblGrid.findall(qn('w:gridCol')), ANCHOS):
    col.set(qn('w:w'), str(int(w.twips)))
for fila in tabla.rows:
    for c, w in zip(fila.cells, ANCHOS):
        c.width = w
    for c in fila.cells[1:]:
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
sect.addprevious(tabla._tbl) if tabla._tbl.getnext() is not sect else None
parrafo('Aparte, si el enunciado lo pide, en el 4.1: ' +
        '; '.join(f'{cab.split(": ", 1)[-1].lower()}, {n}' for cab, n in opc) + ' palabras.',
        tam=10, gris=True, cursiva=True, antes=6, despues=0)
salto = parrafo()
br = OxmlElement('w:br')
br.set(qn('w:type'), 'page')
r = OxmlElement('w:r')
r.append(br)
salto._p.append(r)

# ---------------------------------------------------------------- el texto
for a, epis, n, ac in cuentas:
    for i, ep in enumerate(epis):
        parrafo(ep, tam=12, negrita=True, antes=12 if i == 0 else 4, despues=2)
    parrafo(f'{n} palabras · acumulado {punto(ac)}', tam=9, gris=True, cursiva=True, despues=6)
    fijos = datos[a]['fijo']
    if a == '4.1. Intervención a nivel de centro':       # los «Según el supuesto» van antes del cierre
        mete([p for _, c in fijos[:-1] for p in c])
        parrafo('Solo si el enunciado lo pide (no cuentan en el total):', tam=9, gris=True, cursiva=True, despues=2)
        for cab, c in datos[a]['opcional']:
            for p in c:
                q = copy.deepcopy(p)
                for rr in q.iter(qn('w:r')):
                    rpr = rr.find(qn('w:rPr'))
                    if rpr is None:
                        rpr = OxmlElement('w:rPr')
                        rr.insert(0, rpr)
                    if rpr.find(qn('w:i')) is None:
                        rpr.append(OxmlElement('w:i'))
                    col = rpr.find(qn('w:color'))
                    if col is None:
                        col = OxmlElement('w:color')
                        rpr.append(col)
                    col.set(qn('w:val'), '808080')
                sect.addprevious(q)
        mete(fijos[-1][1])
    else:
        mete([p for _, c in fijos for p in c])
    if a == '4.2.3. Secuencia didáctica':
        parrafo(f'Hasta aquí, {punto(ac)} palabras: es lo que cuenta para el máximo de 2.600.',
                tam=10, negrita=True, gris=True, despues=6, antes=4)

d.save(SALIDA)
print('total', total, '· hasta la secuencia', hasta_secuencia, '·', [(a[:6], n) for a, _, n, _ in cuentas], opc)
