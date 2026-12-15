# -*- coding: utf-8 -*-
"""Plantillas v24_17, sobre la v24_16: el párrafo del 4.2 es el de tu hoja
(foto del 15 de diciembre de 2026), tal cual, con los nombres completos:

    A nivel de aula, la propuesta se concreta en la situación de aprendizaje
    «[título]», dirigida al grupo de [curso] de Educación Primaria y planteada
    desde [área eje], en conexión con el área de [área]. Se desarrolla durante
    el [trimestre], a lo largo de doce sesiones distribuidas en cuatro semanas,
    coincidiendo con [efeméride]. Parte del reto de [reto] y culmina en
    [producto final], que se presentará a [destinatario].

- Sale el ejemplo del tema 2, que era del párrafo anterior.
- La efeméride pasa a ser el hueco 1 (las sesiones ya no son hueco).
- Tu hoja no lleva el ODS en el 4.2: las reglas de la introducción, del 4.2 y
  de la conclusión dicen ahora que el ODS va solo en la introducción.

Uso: python3 -I plantillas_v24_17_situacion_hoja.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.16')
pon_texto(runs(p_ver)[0], 'Versión 24.17 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- el párrafo de tu hoja
caja = tabla_que_empieza('SIEMPRE · UN SOLO PÁRRAFO: QUÉ ES, POR QUÉ, CUÁNDO Y EN QUÉ CULMINA')
ps = parrafos(caja)
pon_texto(runs(ps[0])[0], 'SIEMPRE · UN SOLO PÁRRAFO: LOS DATOS DE LA SITUACIÓN (EL DE TU HOJA)')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rs = runs(ps[1])
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy(una([r for r in rs if texto(r) == '[título]'], 'hueco')),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '1'], 'número')),
}
rehace_parrafo(ps[1], [
    ('n', 'A nivel de aula, la propuesta se concreta en la situación de aprendizaje «'),
    ('h', '[título]'),
    ('n', '», dirigida al grupo de '), ('h', '[curso]'),
    ('n', ' de Educación Primaria y planteada desde '), ('h', '[área eje]'),
    ('n', ', en conexión con el área de '), ('h', '[área]'),
    ('n', '. Se desarrolla durante el '), ('h', '[trimestre]'),
    ('n', ', a lo largo de doce sesiones distribuidas en cuatro semanas, coincidiendo con '),
    ('h', '[efeméride]'), ('k', '1'),
    ('n', '. Parte del reto de '), ('h', '[reto con palabras del enunciado]'),
    ('n', ' y culmina en '), ('h', '[producto final]'),
    ('n', ', que se presentará a '), ('h', '[destinatario]'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- fuera el ejemplo del tema 2
caja_ej = una([t for t in body.iterchildren(qn('w:tbl'))
               if 'Con los datos de tu tema 2 · «Aquí nadie pierde»' in texto(t)], 'ejemplo tema 2')
antes = caja_ej.getprevious()
assert antes is not None and antes.tag == qn('w:p') and texto(antes) == '' and antes.getprevious() is caja
body.remove(antes)
body.remove(caja_ej)

# ---------------------------------------------------------------- la efeméride, hueco 1
et = parrafo_que_empieza('2  Efeméride (instrucción de efemérides')
pon_texto(runs(et)[0], '1  ')

# ---------------------------------------------------------------- reglas
cambia('Un solo párrafo, encadenado: qué situación es; por qué, porque lleva al aula el acuerdo del '
       'centro del 4.1 y responde a lo que se detectó en el grupo; cuándo; y en qué culmina, con el ODS '
       'en una línea, que ya se presentó en la introducción.',
       'Un solo párrafo, el de tu hoja: la situación, el curso y las áreas; el trimestre, las sesiones '
       'y la efeméride; y el reto, el producto final y su destinatario. El ODS ya va en la introducción.')
cambia('su imagen, y ya. En el 4.2, en una línea; en el marco normativo, si se quiere,',
       'su imagen, y ya. En el marco normativo, si se quiere,')
cambia('que ya van en la introducción y en el 4.2,', 'que ya van en la introducción,')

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
