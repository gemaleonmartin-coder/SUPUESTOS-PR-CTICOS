# -*- coding: utf-8 -*-
"""Reparto de palabras para que todo el supuesto, relleno y con referencias, quepa en 3.050:
la estimación por apartados (plantilla vacía v24_45, tus ocho supuestos y relleno), el tope de cada
apartado, dónde recortar y las decisiones pendientes. Toma el formato del modelo completo sin rellenar.

Uso: python3 -I reparto_palabras_3050_v24_45.py MODELO.docx SALIDA.docx
"""
import sys

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body
sect = body.find(qn('w:sectPr'))
for e in list(body.iterchildren()):
    if e is not sect:
        body.remove(e)

GRIS = RGBColor(0x66, 0x66, 0x66)


def parrafo(piezas, tam=11, despues=6, antes=0):
    """piezas: texto o lista de (texto, negrita, gris, cursiva)."""
    if isinstance(piezas, str):
        piezas = [(piezas, False, False, False)]
    p = d.add_paragraph()
    p.paragraph_format.space_after = Pt(despues)
    p.paragraph_format.space_before = Pt(antes)
    for txt, neg, gris, cur in piezas:
        r = p.add_run(txt)
        r.font.size = Pt(tam)
        r.bold = neg
        r.italic = cur
        if gris:
            r.font.color.rgb = GRIS
    return p


def titulo(txt):
    parrafo([(txt, True, False, False)], tam=13, antes=12, despues=4).paragraph_format.keep_with_next = True


def vineta(piezas):
    p = parrafo(piezas)
    p.paragraph_format.left_indent = Cm(0.6)
    p.paragraph_format.first_line_indent = Cm(-0.4)
    p.runs[0].text = '•  ' + p.runs[0].text
    return p


# ---------------------------------------------------------------- portada
parrafo([('Reparto de palabras: todo el supuesto en 3.050', True, False, False)], tam=18, despues=4)
parrafo([('Plantillas, versión 24.45 · 16 de diciembre de 2026. Contado ya relleno, a partir de tus ocho '
          'supuestos. Todavía no se ha aplicado a las plantillas.', False, True, True)], tam=10, despues=10)

titulo('La cuenta')
vineta([('Ahora, relleno como en tus supuestos: ', False, False, False), ('≈ 3.490 palabras', True, False, False),
        (', más ≈ 250 de referencias: ', False, False, False), ('≈ 3.740.', True, False, False)])
vineta([('Tope, con todo: ', False, False, False), ('3.050 palabras.', True, False, False)])
vineta([('Hay que recortar ', False, False, False), ('unas 700 palabras.', True, False, False)])
vineta([('Con este reparto, hasta la secuencia didáctica quedan ', False, False, False),
        ('unas 2.110', True, False, False), (', muy por debajo del límite de 2.600.', False, False, False)])

# ---------------------------------------------------------------- la tabla
titulo('El reparto, apartado por apartado')
FILAS = [
    ('1. Introducción', '224', '273–368', '≈ 300', '240', 'Glosa y dato más breves'),
    ('2. Contextualización', '219', '260–286', '≈ 275', '230', 'Una frase menos por bloque'),
    ('3. Marco', '201', '166–323', '≈ 280', '230', 'Normas citadas más cortas'),
    ('4.1. Centro', '471', '344–424', '≈ 495', '380', 'Lo que más pesa es el título entero del Decreto 328/2010, '
                                                     'unas 80 palabras'),
    ('4.2. Situación', '71', '68–102', '≈ 85', '80', 'Nada'),
    ('4.2.1. Concreción', '235', '167–224', '≈ 230', '200', 'Saberes y descriptor en una línea'),
    ('4.2.2. Metodología', '196', '269–307', '≈ 285', '230', 'Párrafo 3 (anexo II) más corto'),
    ('4.2.3. Secuencia', '473', '571–643', '≈ 620', '520', 'Unas 80 palabras por fase'),
    ('Hasta la secuencia', '2.090', '2.358–2.429', '≈ 2.570', '2.110', 'Límite: 2.600'),
    ('4.2.4. Diversidad', '302', '334–361', '≈ 350', '280', 'Medidas en una frase'),
    ('4.2.5. Evaluación', '261', '—', '≈ 300', '230', 'Párrafo 1 más directo'),
    ('5. Conclusión', '172', '—', '≈ 270', '230', 'Párrafo 3 más breve'),
    ('Referencias', '—', '227–283', '≈ 250', '200', 'Solo las citadas'),
    ('Total', '2.825', '—', '≈ 3.740', '3.050', ''),
]
CAB = ['Apartado', 'Plantilla vacía', 'Tus supuestos', 'Ahora, relleno', 'Tope', 'Dónde recortar']
ANCHOS = [Cm(3.4), Cm(1.9), Cm(2.3), Cm(2.0), Cm(1.4), Cm(6.6)]
tabla = d.add_table(rows=1, cols=len(CAB))
tabla.style = d.styles['Table Grid']
tabla.autofit = False
for col, w in zip(tabla._tbl.tblGrid.findall(qn('w:gridCol')), ANCHOS):
    col.set(qn('w:w'), str(int(w.twips)))


def celda(c, txt, negrita=False, derecha=False):
    c.text = ''
    r = c.paragraphs[0].add_run(txt)
    r.font.size = Pt(9.5)
    r.bold = negrita
    if derecha:
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT


for c, t in zip(tabla.rows[0].cells, CAB):
    celda(c, t, negrita=True)
for fila in FILAS:
    cs = tabla.add_row().cells
    fuerte = fila[0] in ('Hasta la secuencia', 'Total')
    for i, (c, t) in enumerate(zip(cs, fila)):
        celda(c, t, negrita=fuerte or i == 4, derecha=i in (1, 2, 3, 4))
for fila in tabla.rows:
    for c, w in zip(fila.cells, ANCHOS):
        c.width = w
parrafo([('La columna «Tope» es lo que se propone, ya relleno. Los topes de los apartados suman 2.850 y, con '
          '200 de referencias, 3.050.', False, True, True)], tam=9, antes=4)

# ---------------------------------------------------------------- cómo se ha calculado
titulo('Cómo se ha calculado')
vineta('Plantilla vacía: las cajas amarillas de la versión 24.45, con cada hueco contado con su texto entre '
       'corchetes (el documento «Modelo completo sin rellenar»).')
vineta('Tus supuestos: lo que de verdad escribiste en los ocho (temas 1, 2, 6, 14, 15, 16, 17 y 18). Al rellenar, '
       'cada apartado crece alrededor de un 30 % sobre la plantilla vacía.')
vineta('El 4.1 sale más largo que en tus supuestos porque la plantilla ya trae más: relleno con tus primeras '
       'opciones, entre 470 y 520.')
vineta('La secuencia suma algo más que en tus supuestos por lo que ya va fijo: las tres técnicas, el KPSI y el '
       'Q-sort, el mural, la rutina y la mini introducción.')
vineta('La evaluación y la conclusión aún no están escritas en tus supuestos: la evaluación, por la plantilla; la '
       'conclusión, como los ejemplos de TIC y de lengua (270 palabras).')

# ---------------------------------------------------------------- decisiones
titulo('Decisiones pendientes')
vineta([('El Decreto 328/2010 en el 4.1. ', True, False, False),
        ('Tu regla y tus supuestos ponen el título entero. Citarlo corto, «el Reglamento Orgánico de los '
         'centros (Decreto 328/2010, modificado por el Decreto 483/2026)», ahorra unas 70 palabras sin perder '
         'contenido.', False, False, False)])
vineta([('Las referencias. ', True, False, False),
        ('El reparto cuenta con que entran en las 3.050. Si no entran, quedan unas 200 palabras más para '
         'repartir.', False, False, False)])
vineta([('Aplicar el reparto a las plantillas. ', True, False, False),
        ('Todavía no se ha tocado nada: se aplicaría apartado por apartado, cuando lo digas.', False, False, False)])

d.save(SALIDA)
print('ok')
