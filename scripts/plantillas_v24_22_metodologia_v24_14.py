# -*- coding: utf-8 -*-
"""Plantillas v24_22, sobre la v24_21: el 4.2.2 vuelve a la estructura de la
v24_14 (la de tus supuestos), conservando lo nuevo (las letras de los
principios, «se materializa» y la redacción de las técnicas):

  Párrafo 1: principios pedagógicos (artículo 6)        huecos 1, 2 y 3
  Párrafo 1, segunda parte: artículo 7.2                huecos 4, 5 y 6
  Párrafo 2: metodología principal y técnicas           huecos 7 y 8
  Párrafo 3: la orientación metodológica del anexo II   hueco 9

La regla del 4.2.2 vuelve a la de la v24_14, con la letra de cada principio.
El ejemplo del tema 1 sigue el mismo orden.

Uso: python3 -I plantillas_v24_22_metodologia_v24_14.py ENTRADA.docx SALIDA.docx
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


def es_blanco(e):
    return e is not None and e.tag == qn('w:p') and texto(e) == ''


def pon_cabecera(caja, nuevo):
    rs = runs(parrafos(caja)[0])
    pon_texto(rs[0], nuevo)
    for r in rs[1:]:
        pon_texto(r, '')


NUM = 'D97706'


def es_numero(r):
    c = r.find(qn('w:rPr'))
    col = c.find(qn('w:color')) if c is not None else None
    return col is not None and col.get(qn('w:val')) == NUM


def etiqueta(n):
    """Párrafo de etiqueta de hueco «n  …» del 4.2.2 (entre su título y el 4.2.3)."""
    return una([el for el in seccion if el.tag == qn('w:p') and runs(el) and es_numero(runs(el)[0])
                and texto(runs(el)[0]) == f'{n}  '], f'etiqueta {n}')


def tramo(desde, hasta):
    """Elementos desde «desde» (incluido) hasta «hasta» (excluido)."""
    out, e = [], desde
    while e is not hasta:
        out.append(e)
        e = e.getnext()
    return out


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.21')
pon_texto(runs(p_ver)[0], 'Versión 24.22 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- piezas del 4.2.2
titulo = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.2. Metodología'], 'título 4.2.2')
fin = una([p for p in body.iterchildren(qn('w:p')) if texto(p) == '4.2.3. Secuencia didáctica'], 'título 4.2.3')
seccion = tramo(titulo, fin)
caja_pri = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: TRES PRINCIPIOS DEL ARTÍCULO 6, CON SU LETRA Y SU EJEMPLO')
caja_met = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: LA METODOLOGÍA PRINCIPAL, AL SERVICIO DEL RETO, Y EL ARTÍCULO 7.2')
caja_an2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 3: LA ORIENTACIÓN METODOLÓGICA DEL ANEXO II')
ej = tabla_que_empieza('BLOQUE GENERAL · TEMAS 1 A 6Con los datos de tu tema 1 · «Abuelos en juego» (párrafos 1 y 2)')
lab_norma = parrafo_que_empieza('El artículo 7.2 del Decreto 101/2023, literal, y cómo lo encadenaste')

# orden actual: caja_met, blanco, ejemplo, blanco, etiqueta 7.2, norma, blanco, hueco 4…, hueco 5…7, hueco 8…, caja_an2
assert es_blanco(caja_met.getnext()) and caja_met.getnext().getnext() is ej
assert es_blanco(ej.getnext()) and ej.getnext().getnext() is lab_norma
h4, h5, h8 = etiqueta(4), etiqueta(5), etiqueta(8)
G_met = [caja_met, caja_met.getnext()]
G_ej = [ej, ej.getnext()]
G_norma = tramo(lab_norma, h4)
G_h4 = tramo(h4, h5)
G_h5_7 = tramo(h5, h8)
G_h8 = tramo(h8, caja_an2)
for g in (G_norma, G_h4, G_h5_7, G_h8):
    assert es_blanco(g[-1]), texto(g[0])[:40]
assert len(G_norma) == 3

# caja nueva del artículo 7.2: copia de la de la metodología
caja_72 = copy.deepcopy(caja_met)
blanco_72 = copy.deepcopy(caja_met.getnext())

# fuera todo y se vuelve a poner en el orden de la v24_14
for g in (G_met, G_ej, G_norma, G_h4, G_h5_7, G_h8):
    for el in g:
        body.remove(el)
for el in [caja_72, blanco_72] + G_norma + G_h5_7 + G_met + G_ej + G_h4 + G_h8:
    caja_an2.addprevious(el)

# ---------------------------------------------------------------- textos de los párrafos
pon_cabecera(caja_pri, 'SIEMPRE · PÁRRAFO 1: PRINCIPIOS PEDAGÓGICOS (ARTÍCULO 6)')
pon_cabecera(caja_72, 'SIEMPRE · PÁRRAFO 1, SEGUNDA PARTE: ARTÍCULO 7.2 DEL DECRETO 101/2023')
pon_cabecera(caja_met, 'SIEMPRE · PÁRRAFO 2: METODOLOGÍA PRINCIPAL Y TÉCNICAS COOPERATIVAS')

pm = parrafos(caja_met)[1]
rs = runs(pm)
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy([r for r in rs if texto(r) == '[metodología principal]'][0]),
    'k': copy.deepcopy([r for r in rs if es_numero(r)][0]),
}
rehace_parrafo(parrafos(caja_72)[1], [
    ('n', 'Conforme al artículo 7.2 del Decreto 101/2023, la metodología es activa, motivadora y participativa, '
          'parte de los intereses del alumnado y combina el trabajo individual ('),
    ('h', '[ejemplo]'), ('k', '4'),
    ('n', '), el cooperativo ('), ('h', '[ejemplo]'), ('k', '5'),
    ('n', ') y el aprendizaje entre iguales ('), ('h', '[ejemplo]'), ('k', '6'),
    ('n', ').'),
], MOLDE)
rehace_parrafo(pm, [
    ('n', 'La metodología principal es '), ('h', '[metodología principal]'), ('k', '7'),
    ('n', ', que, según '), ('h', '[autor (año)]'), ('n', ', '), ('h', '[rasgo esencial]'),
    ('n', ', y que en esta situación de aprendizaje se materializa en '), ('h', '[despliegue]'),
    ('n', '. Los equipos, heterogéneos y con roles rotativos, emplean técnicas cooperativas (Alonso et al., 2024) como '),
    ('h', '[técnica 1]'), ('k', '8'),
    ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', ', y '), ('h', '[técnica 2]'),
    ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- etiquetas: 4 → 7, 5 → 4, 6 → 5, 7 → 6
NUEVO = {'4': '7', '5': '4', '6': '5', '7': '6'}
seccion = tramo(titulo, fin)
cambiadas = 0
for el in seccion:
    if el.tag == qn('w:p') and runs(el) and es_numero(runs(el)[0]):
        t = texto(runs(el)[0])
        if len(t) == 3 and t.endswith('  ') and t[0] in NUEVO:
            pon_texto(runs(el)[0], NUEVO[t[0]] + '  ')
            cambiadas += 1
assert cambiadas == 4, cambiadas
orden = [texto(runs(el)[0])[0] for el in tramo(titulo, fin)
         if el.tag == qn('w:p') and runs(el) and es_numero(runs(el)[0]) and texto(runs(el)[0]).endswith('  ')]
assert orden == list('123456789'), orden

# ---------------------------------------------------------------- ejemplo del tema 1
pe = parrafos(ej)
p_pri = una([p for p in pe if texto(p).startswith('La propuesta responde a los principios pedagógicos')], 'ej pri')
p_met = una([p for p in pe if texto(p).startswith('Para afrontar el reto de mejorar la salud')], 'ej met')
tm = texto(p_met)
INI = ('Para afrontar el reto de mejorar la salud de los abuelos y la propia a través del juego, '
       'la propuesta se articula mediante el aprendizaje-servicio')
i72 = tm.index(' En consonancia con el artículo 7.2 del Decreto 101/2023, ')
f72 = tm.index(' Los equipos, heterogéneos')
assert tm.startswith(INI)
frase72 = tm[i72:f72].replace(' En consonancia con el artículo 7.2', ' Conforme al artículo 7.2', 1)
nuevo_met = 'La metodología principal es el aprendizaje-servicio' + tm[len(INI):i72] + tm[f72:]
rehace_parrafo(p_pri, [('n', texto(p_pri) + frase72)], {'n': copy.deepcopy(runs(p_pri)[0])})
rehace_parrafo(p_met, [('n', nuevo_met)], {'n': copy.deepcopy(runs(p_met)[0])})

# ---------------------------------------------------------------- regla del 4.2.2, la de la v24_14
cambia('Se empieza, como en tus supuestos, por el artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada '
       'uno con su letra, lo que pide y su ejemplo en la propuesta. Después, la metodología principal, al servicio '
       'del reto, y el artículo 7.2 del Decreto 101/2023 la respalda, con su ejemplo de trabajo individual, '
       'cooperativo y entre iguales.',
       'El artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada uno con su letra, lo que pide y su '
       'ejemplo en la propuesta. En el mismo párrafo, el artículo 7.2 del Decreto 101/2023, encadenado como en tus '
       'supuestos: el trabajo individual, el cooperativo y el aprendizaje entre iguales, cada uno con su ejemplo en '
       'la propuesta.')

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
