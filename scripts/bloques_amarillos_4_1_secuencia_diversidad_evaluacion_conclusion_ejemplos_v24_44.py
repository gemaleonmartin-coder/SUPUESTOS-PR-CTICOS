# -*- coding: utf-8 -*-
"""El Word de bloques amarillos (4.1, secuencia, diversidad, evaluación y
conclusión, v24_44) con, debajo de la conclusión y sus huecos, el ejemplo
relleno si es de TIC y si es de lengua (y el párrafo 2 si es de oralidad),
tomados de Conclusiones_de_ejemplo_TIC_y_lengua_v24_39.docx.
Los dos Word de partida no se tocan: se leen y se guarda uno nuevo.

Uso: python3 -I bloques_amarillos_4_1_secuencia_diversidad_evaluacion_conclusion_ejemplos_v24_44.py BLOQUES.docx CONCLUSIONES.docx SALIDA.docx
"""
import sys
from copy import deepcopy
import docx
from docx.oxml.ns import qn

BLOQUES, CONCLUSIONES, SALIDA = sys.argv[1], sys.argv[2], sys.argv[3]
d = docx.Document(BLOQUES)
c = docx.Document(CONCLUSIONES)
body = d.element.body


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def pon(p, s):
    rs = p.findall(qn('w:r'))
    rs[0].find(qn('w:t')).text = s
    for r in rs[1:]:
        p.remove(r)


hijos = [e for e in body.iterchildren() if e.tag != qn('w:sectPr')]
assert texto(hijos[-2]).startswith('PÁRRAFO 3 · EN DEFINITIVA')
version = hijos[1]
assert texto(version).startswith('Solo los bloques amarillos')
assert 'versión 24.44' in texto(version)

ch = [e for e in c.element.body.iterchildren() if e.tag != qn('w:sectPr')]


def caja(empieza):
    for e in ch:
        if e.tag == qn('w:tbl') and texto(e.findall(qn('w:tr'))[1]).startswith(empieza):
            return deepcopy(e)
    raise SystemExit('no encuentro ' + empieza)


sub = next(e for e in ch if e.tag == qn('w:p') and texto(e).startswith('La conclusión entera'))
blanco = deepcopy(hijos[-1])
assert texto(blanco) == ''


def titulo(s):
    p = deepcopy(sub)
    pon(p, s)
    return p


nuevos = [
    titulo('Si es de TIC: tema 6, «Las que la IA olvidó», 270 palabras. En negrita, el autor y la norma del párrafo 2.'),
    caja('Tema 6 · '), deepcopy(blanco),
    titulo('Si es de lengua: tema 15, «¡Se cambia!», 270 palabras. En negrita, el autor y la norma del párrafo 2.'),
    caja('Tema 15 · '), deepcopy(blanco),
    titulo('Si es de oralidad (tema 17), solo cambia el párrafo 2'),
    caja('Tema 17 · '),
]
sect = body.find(qn('w:sectPr'))
for e in nuevos:
    sect.addprevious(e)

pon(version, 'Solo los bloques amarillos y, en la evaluación, también sus huecos; en la conclusión, debajo, '
             'el ejemplo si es de TIC y si es de lengua · De las plantillas, versión 24.44')

d.save(SALIDA)
for e in list(body.iterchildren())[-12:]:
    print(' ', 'T' if e.tag == qn('w:tbl') else 'P', texto(e)[:90])
