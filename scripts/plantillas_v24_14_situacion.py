# -*- coding: utf-8 -*-
"""Plantillas v24_14, sobre la v24_13: el 4.2, en un solo párrafo encadenado.

Antes había dos párrafos: uno de datos, que repetía la introducción, y otro de
una sola frase («La situación conecta con los intereses del alumnado y da
continuidad a…»), que entraba a saco y repetía la línea del centro ya citada
en el 4.1. Ahora va un solo párrafo con hilo:

    qué situación es → por qué (lleva al aula el acuerdo del centro del 4.1 y
    responde a lo que se detectó en el grupo, con un reto cercano a sus
    intereses) → cuándo → en qué culmina, con el ODS en una línea.

Debajo, el párrafo montado con los datos de tu tema 2 («Jugamos en paz», las
discusiones por ganar en el recreo y el reto de crear juegos en los que nadie
pierda). «Hasta el [fecha], [efeméride]», como en tus supuestos.

Uso: python3 -I plantillas_v24_14_situacion.py ENTRADA.docx SALIDA.docx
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


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.13')
pon_texto(runs(p_ver)[0], 'Versión 24.14 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- regla del epígrafe
caja_reglas = tabla_que_empieza('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIANEpígrafe: 4.2. A NIVEL DE AULA')
VIEJA = ('El Objetivo de Desarrollo Sostenible, en una línea al final del párrafo 1, porque ya se '
         'presentó en la introducción. Después, la línea o el objetivo del contexto.')
r = una([r for r in caja_reglas.iter(qn('w:r')) if texto(r) == VIEJA], 'regla ODS')
pon_texto(r, 'Un solo párrafo, encadenado: qué situación es; por qué, porque lleva al aula el acuerdo '
             'del centro del 4.1 y responde a lo que se detectó en el grupo; cuándo; y en qué culmina, '
             'con el ODS en una línea, que ya se presentó en la introducción.')

# ---------------------------------------------------------------- el párrafo único
caja_p1 = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: LOS DATOS DE LA SITUACIÓN')
ps = parrafos(caja_p1)
pon_texto(runs(ps[0])[0], 'SIEMPRE · UN SOLO PÁRRAFO: QUÉ ES, POR QUÉ, CUÁNDO Y EN QUÉ CULMINA')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rs = runs(ps[1])
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy(una([r for r in rs if texto(r) == '[título]'], 'hueco')),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '1'], 'número')),
}
assert texto(rs[0]).startswith('A nivel de aula, la propuesta se concreta')
rehace_parrafo(ps[1], [
    ('n', 'A nivel de aula, la propuesta se concreta en la situación de aprendizaje «'),
    ('h', '[título]'),
    ('n', '», dirigida al grupo de '), ('h', '[curso]'),
    ('n', ' de Educación Primaria y planteada desde '), ('h', '[área eje]'),
    ('n', ', en conexión con '), ('h', '[áreas]'),
    ('n', '. Lleva al aula '), ('h', '[el acuerdo del centro del 4.1]'),
    ('n', ' y responde a '), ('h', '[lo que la evaluación inicial detectó en el grupo, citado en el contexto]'),
    ('n', ', con un reto cercano a sus intereses: '), ('h', '[reto con palabras del enunciado]'),
    ('n', '. Se desarrolla durante el '), ('h', '[trimestre]'),
    ('n', ', a lo largo de '), ('h', '[n.º EJ 12]'), ('k', '1'),
    ('n', ' sesiones distribuidas en '), ('h', '[n.º EJ 3 O 4]'),
    ('n', ' semanas, hasta el '), ('h', '[fecha]'), ('n', ', '), ('h', '[efeméride]'), ('k', '2'),
    ('n', ', y culmina en '), ('h', '[producto final]'),
    ('n', ', que se presentará a '), ('h', '[destinatario]'),
    ('n', ', en coherencia con el ODS '), ('h', '[n.º]'), ('n', ', '), ('h', '[nombre]'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- ejemplo con tu tema 2
molde_ej = una([t for t in body.iterchildren(qn('w:tbl'))
                if texto(t).startswith('BLOQUE GENERAL · TEMAS 1 A 6Tema 2 · «Aquí nadie pierde»')],
               'ejemplo de la conclusión')
caja_ej = copy.deepcopy(molde_ej)
ps = parrafos(caja_ej)
pon_texto(runs(ps[1])[0], 'Con los datos de tu tema 2 · «Aquí nadie pierde»')
for r in runs(ps[1])[1:]:
    pon_texto(r, '')
rs = runs(ps[2])
pon_texto(rs[0], 'A nivel de aula, la propuesta se concreta en la situación de aprendizaje integrada «Aquí '
                 'nadie pierde: una ludoteca cooperativa para la paz», dirigida al grupo de quinto, que une '
                 'Lengua Castellana y Literatura y Matemáticas. Lleva al aula «Jugamos en paz» y responde a '
                 'las discusiones por ganar que surgen en los juegos del recreo, con un reto cercano a sus '
                 'intereses: crear juegos en los que nadie pierda. Se desarrolla durante el segundo '
                 'trimestre, a lo largo de doce sesiones distribuidas en tres semanas, hasta el 30 de '
                 'enero, Día Escolar de la No-violencia y la Paz, que el centro celebra el viernes 29, al '
                 'caer en sábado, y culmina en una ludoteca para todo el centro y las familias, en '
                 'coherencia con el ODS 16, Paz, justicia e instituciones sólidas.')
for r in rs[1:]:
    ps[2].remove(r)
for p in ps[3:]:
    p.getparent().remove(p)
blanco = caja_p1.getnext()
assert blanco.tag == qn('w:p') and texto(blanco) == ''
caja_p1.addnext(caja_ej)
caja_p1.addnext(copy.deepcopy(blanco))

# ---------------------------------------------------------------- fuera el párrafo 2
caja_p2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: EL CONTEXTO')
tras = caja_p2.getnext()
assert tras.tag == qn('w:p') and texto(tras) == ''
body.remove(tras)
body.remove(caja_p2)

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
