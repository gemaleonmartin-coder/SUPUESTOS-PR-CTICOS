# -*- coding: utf-8 -*-
"""Word solo con los bloques amarillos (cómo se narra cada epígrafe) de las
plantillas v24_31 y, en el 4.2.4 y el 4.2.5, también sus huecos.

Se queda con:
- el título de cada epígrafe que tiene algo de lo anterior;
- todas las cajas amarillas (las de «SIEMPRE», «PÁRRAFO…», «SEGÚN EL
  SUPUESTO», «ENTRADA FIJA», «ENTORNO», «CENTRO», «ALUMNADO» y «CIERRE»);
- en el 4.2.4 y el 4.2.5, cada hueco: su etiqueta numerada y sus cajas de
  opciones, y la tabla «Si el supuesto trae otra NEAE».
Fuera: portada, índice, «Cómo se lee», reglas, ejemplos, notas y el resto de
huecos. Las plantillas no se tocan: se lee una copia.

Uso: python3 -I bloques_amarillos_v24_31.py ENTRADA.docx SALIDA.docx
"""
import sys
import docx
from docx.oxml.ns import qn

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body

ENTRADAS = ['0. Normativa', '1. Introducción y justificación', '2. Contextualización',
            '3. Marco teórico y normativo', '4.1. Intervención a nivel de centro: coordinación docente',
            '4.2. Intervención a nivel de aula: situación de aprendizaje', '4.2.1. Concreción curricular',
            '4.2.2. Metodología', '4.2.3. Secuencia didáctica', '4.2.4. Atención a la diversidad',
            '4.2.5. Evaluación', '5. Conclusión']
CON_HUECOS = {'4.2.4. Atención a la diversidad', '4.2.5. Evaluación'}
AMARILLO = 'FFF8E1'


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def relleno(tbl):
    tc = next(tbl.iter(qn('w:tc')))
    shd = tc.find('.//' + qn('w:shd'))
    return shd.get(qn('w:fill')) if shd is not None else None


def es_etiqueta(p):
    rs = p.findall(qn('w:r'))
    if not rs:
        return False
    t = texto(rs[0])
    return t.rstrip() .isdigit() and t.endswith('  ')


hijos = [e for e in body.iterchildren() if e.tag != qn('w:sectPr')]
titulo_doc = hijos[1]
assert texto(titulo_doc) == 'Plantillas por importancia'
version = hijos[2]
assert texto(version).startswith('Versión 24.31')

quedan = [titulo_doc, version]
seccion = None
titulo_de = {}
en_hueco = False
for e in hijos:
    t = texto(e)
    if e.tag == qn('w:p') and t in ENTRADAS:
        seccion = t
        titulo_de[t] = e
        en_hueco = False
        continue
    if seccion is None:
        continue
    if e.tag == qn('w:tbl'):
        if relleno(e) == AMARILLO:
            if titulo_de[seccion] not in quedan:
                quedan.append(titulo_de[seccion])
            quedan.append(e)
            en_hueco = False
        elif seccion in CON_HUECOS and en_hueco:
            quedan.append(e)
        continue
    # párrafos
    if seccion in CON_HUECOS and (es_etiqueta(e) or t.startswith('Si el supuesto trae otra NEAE')):
        quedan.append(e)
        en_hueco = True
    elif t.strip() and seccion in CON_HUECOS:
        en_hueco = False             # una nota cierra el hueco

guardar = set(map(id, quedan))
for e in hijos:
    if id(e) not in guardar:
        body.remove(e)

# un párrafo en blanco detrás de cada caja, para que no se junten
from copy import deepcopy
blanco = None
for e in list(body.iterchildren()):
    if e.tag == qn('w:p') and texto(e) == '' and e.find('.//' + qn('w:sectPr')) is None:
        blanco = e
        break
modelo_blanco = d.add_paragraph()._p
body.remove(modelo_blanco)
for e in list(body.iterchildren()):
    if e.tag == qn('w:tbl'):
        e.addnext(deepcopy(modelo_blanco))

titulo_doc.findall(qn('w:r'))[0].find(qn('w:t')).text = 'Cómo se narra: bloques amarillos'
for r in titulo_doc.findall(qn('w:r'))[1:]:
    for x in r.iter(qn('w:t')):
        x.text = ''
rv = version.findall(qn('w:r'))
rv[0].find(qn('w:t')).text = ('Solo los bloques amarillos de cada epígrafe y, en la atención a la diversidad '
                              'y la evaluación, también sus huecos · De las plantillas, versión 24.31')
for r in rv[1:]:
    for x in r.iter(qn('w:t')):
        x.text = ''

d.save(SALIDA)
n_am = sum(1 for e in body.iterchildren(qn('w:tbl')) if relleno(e) == AMARILLO)
print('cajas amarillas:', n_am, '· elementos:', len(list(body.iterchildren())))
for e in body.iterchildren():
    t = texto(e)
    print(' ', 'T' if e.tag == qn('w:tbl') else 'P', (relleno(e) if e.tag == qn('w:tbl') else ''), t[:70])
