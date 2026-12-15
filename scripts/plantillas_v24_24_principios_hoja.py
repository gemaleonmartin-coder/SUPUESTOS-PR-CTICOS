# -*- coding: utf-8 -*-
"""Plantillas v24_24, sobre la v24_23: el párrafo 1 del 4.2.2 (principios
pedagógicos) es el de tu hoja del 15 de diciembre de 2026, tal cual, con los
nombres completos en lugar de siglas:

    La propuesta responde a los principios pedagógicos del artículo 6 del
    Decreto 101/2023. Para garantizar una educación inclusiva, potencia el
    Diseño Universal para el Aprendizaje, recogido en su letra e), mediante
    herramientas como dar mayor tiempo a la hora de realizar una actividad1.
    Además, acerca al alumnado al patrimonio natural y cultural de la comunidad
    (letra g) con [ejemplo]2, y busca que desde las distintas áreas se
    favorezca la integración de las tecnologías de la información y la
    comunicación (letra c) a través de recursos como [ejemplo]3.

- El ejemplo del Diseño Universal para el Aprendizaje es el tuyo, fijo; el
  hueco 1 queda con sus opciones por si quieres otro.
- Se añade «que» en «busca que desde las distintas áreas se favorezca» y sale
  la «y» que quedó al tachar «utilización».
- El ejemplo del tema 1 se escribe igual.

Uso: python3 -I plantillas_v24_24_principios_hoja.py ENTRADA.docx SALIDA.docx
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


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.23')
pon_texto(runs(p_ver)[0], 'Versión 24.24 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el párrafo 1, el de tu hoja
caja = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: PRINCIPIOS PEDAGÓGICOS (ARTÍCULO 6)')
p = parrafos(caja)[1]
assert texto(p).startswith('La propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023. Para garantizar')
rs = runs(p)
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy([r for r in rs if texto(r) == '[ejemplo]'][0]),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '1'], 'número')),
}
rehace_parrafo(p, [
    ('n', 'La propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023. Para garantizar '
          'una educación inclusiva, potencia el Diseño Universal para el Aprendizaje, recogido en su letra e), '
          'mediante herramientas como dar mayor tiempo a la hora de realizar una actividad'),
    ('k', '1'),
    ('n', '. Además, acerca al alumnado al patrimonio natural y cultural de la comunidad (letra g) con '),
    ('h', '[ejemplo]'), ('k', '2'),
    ('n', ', y busca que desde las distintas áreas se favorezca la integración de las tecnologías de la '
          'información y la comunicación (letra c) a través de recursos como '),
    ('h', '[ejemplo]'), ('k', '3'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- el ejemplo del tema 1, igual
ej = una([q for q in body.iter(qn('w:p')) if texto(q).startswith(
    'La propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023. Desarrolla un proyecto')],
    'ejemplo tema 1')
t = texto(ej)
corte = t.index(' Conforme al artículo 7.2 del Decreto 101/2023,')
rehace_parrafo(ej, [('n',
    'La propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023. Dedica un tiempo del '
    'horario a un proyecto significativo para el alumnado, recogido en su letra i), con el servicio a los abuelos. '
    'Además, acerca al alumnado al patrimonio natural y cultural de la comunidad (letra g) con los juegos populares '
    'de su folclore.' + t[corte:])], {'n': copy.deepcopy(runs(ej)[0])})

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
