# -*- coding: utf-8 -*-
"""Plantillas v24_41, sobre la v24_40: SOLO el párrafo final de la secuencia didáctica (4.2.3):
- procesos cognitivos: solo dos, siempre los mismos, el creativo y el reflexivo; fuera el hueco 11
  (etiqueta, opciones y sus dos ejemplos); la tabla de los nueve se queda como consulta;
- contexto secundario o escolar, fijo: la presentación del producto final junto al otro grupo del
  curso (tu 4.1: «ambos grupos presentan»);
- actividad complementaria: la del contexto institucional o la del familiar; su hueco pasa del 12 al 11.
Con ello, la regla del párrafo final.

Uso: python3 -I plantillas_v24_41_secuencia_dos_procesos.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.40')
pon_texto(runs(p_ver)[0], 'Versión 24.41 · 16 de diciembre de 2026')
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


# reglas: el párrafo final
REGLAS = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
pr = una([p for p in parrafos(REGLAS) if texto(p).startswith('•Párrafo final')], 'regla final')
r = runs(pr)[-1]
assert texto(r).startswith('Párrafo final: los tres contextos')
pon_texto(r, 'Párrafo final: los tres contextos, los agrupamientos y los escenarios, dos procesos cognitivos, '
             'siempre el creativo y el reflexivo, los recursos digitales, las técnicas cooperativas y la '
             'actividad complementaria, que suele ser la del contexto institucional o la del familiar.')

# el bloque amarillo del párrafo final
FINAL = caja('SIEMPRE · PÁRRAFO FINAL: EN CONJUNTO')
pf = parrafos(FINAL)[1]
M = moldes_de(pf)
rehace_parrafo(pf, [
    ('n', 'En conjunto, la secuencia recorre el contexto primario o familiar, con '), ('h', '[ejemplo]'), ('k', '9'),
    ('n', '; el secundario o escolar, con la presentación del producto final junto al otro grupo del curso; '
          'y el terciario, institucional y social, con '), ('h', '[ejemplo]'),
    ('n', '. Alterna el trabajo individual, por parejas, en pequeño grupo y en gran grupo, en escenarios como '
          'el aula, el hogar y '), ('h', '[otros escenarios]'), ('k', '10'),
    ('n', ', y moviliza dos procesos cognitivos: el creativo, al crear '), ('h', '[el producto final o el mural]'),
    ('n', ', y el reflexivo, al debatir en asamblea lo aprendido. Emplea recursos digitales como la pizarra '
          'digital, el carro de portátiles y Google Classroom, técnicas cooperativas como el 1-2-4, el folio '
          'giratorio y los lápices al centro, y una actividad complementaria, '),
    ('h', '[cuál: la del contexto institucional o la del familiar]'), ('k', '11'),
    ('n', ', en la que confluyen '), ('h', '[qué aporta]'), ('n', '.'),
], M)

# hueco 11 (el proceso que cambiaba): fuera su etiqueta, sus opciones y sus dos ejemplos;
# la tabla de los nueve procesos se queda como consulta
E11 = etq('11', 'El proceso cognitivo que cambia')
quitar = [E11]
x = E11.getnext()
while not (x.tag == qn('w:p') and texto(x).startswith('Los nueve procesos cognitivos de tu programación')):
    quitar.append(x)
    x = x.getnext()
tablas = [texto(q) for q in quitar if q.tag == qn('w:tbl')]
assert len(tablas) == 3 and [t.startswith(c) for t, c in zip(tablas, [
    'PARA TODOS LOS BLOQUES', 'BLOQUE GENERAL · TEMAS 1 A 6', 'BLOQUE DE LENGUA · TEMAS 14 A 19'])] == [True] * 3
assert all(texto(q) == '' for q in quitar[1:] if q.tag == qn('w:p'))
for q in quitar:
    body.remove(q)

# el 12 (actividad complementaria) pasa a 11
E12 = etq('12', 'Actividad complementaria')
pon_texto(runs(E12)[0], '11  ')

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
