# -*- coding: utf-8 -*-
"""Plantillas v24_13, sobre la v24_12: el Objetivo de Desarrollo Sostenible,
sin tanto bombo.

- Introducción: el ODS va aquí, muy rápido, al final del párrafo 3 y con su
  imagen, como en tu tema 6: «…, en coherencia con el Objetivo de Desarrollo
  Sostenible 5 (en adelante, ODS 5)».
- 4.2: el ODS deja de tener párrafo y hueco propios; queda en una línea al
  final del párrafo 1, como en tus supuestos: «…, en coherencia con el ODS 5,
  Igualdad de género». El párrafo 2 se queda con el contexto.
- Marco normativo (hueco 2, comodín del anexo I): el Real Decreto 157/2022
  incorpora también los Objetivos de Desarrollo Sostenible de la Agenda 2030
  junto a los retos del siglo XXI, y cada reto lleva el ODS que usaste en tus
  supuestos.
- Conclusión: la regla dice que el ODS ya va en la introducción y en el 4.2.

Uso: python3 -I plantillas_v24_13_ods.py ENTRADA.docx SALIDA.docx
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


def run_nuevo(molde, txt):
    r = copy.deepcopy(molde)
    pon_texto(r, txt)
    return r


def siguiente(e):
    return e.getnext()


# ---------------------------------------------------------------- cajas y moldes
caja_intro_reglas = tabla_que_empieza('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIANEpígrafe: 1. INTRODUCCIÓN')
caja_intro_p3 = tabla_que_empieza('PÁRRAFO 3 · LA PROPUESTA')
caja_intro_p4 = tabla_que_empieza('PÁRRAFO 4 · FIJO')
caja_marco_h2 = una([t for t in body.iterchildren(qn('w:tbl'))
                     if 'Anexo I, los retos del siglo XXI' in texto(t)], 'comodín del anexo I')
caja_42_reglas = tabla_que_empieza('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIANEpígrafe: 4.2. A NIVEL DE AULA')
caja_42_p1 = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: LOS DATOS DE LA SITUACIÓN')
caja_42_p2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: OBJETIVO DE DESARROLLO SOSTENIBLE Y CONTEXTO')
et_ods = parrafo_que_empieza('3  Objetivo de Desarrollo Sostenible (número y nombre)')
caja_ods = siguiente(et_ods)
blanco_ods = siguiente(caja_ods)
assert caja_ods.tag == qn('w:tbl') and len(list(caja_ods.iter(qn('w:drawing')))) == 1
assert blanco_ods.tag == qn('w:p') and texto(blanco_ods) == ''

p42 = parrafos(caja_42_p1)[1]
r42 = runs(p42)
MOLDE_N = copy.deepcopy(r42[-1])                                     # texto normal
MOLDE_H = copy.deepcopy(una([r for r in r42 if texto(r) == '[destinatario]'], 'hueco'))
MOLDE_K = copy.deepcopy(una([r for r in r42 if texto(r) == '1'], 'número'))
MOLDE_GRIS = copy.deepcopy(una([r for r in body.iter(qn('w:r'))
                                if texto(r) == '· Decreto 101/2023, artículo 7.2'], 'gris'))

# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.12')
pon_texto(runs(p_ver)[0], 'Versión 24.13 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- introducción: regla
p_fecha = una([p for p in parrafos(caja_intro_reglas)
               if texto(p) == '•La fecha y la efeméride, aquí, muy breves, y otra vez en el 4.2.'], 'regla fecha')
p_regla = copy.deepcopy(p_fecha)
rs = runs(p_regla)
pon_texto(rs[2], 'El Objetivo de Desarrollo Sostenible, aquí y muy rápido: su número al final del '
                 'párrafo 3 y su imagen, y ya. En el 4.2, en una línea; en el marco normativo, si se '
                 'quiere, con los retos del anexo I del Real Decreto 157/2022.')
for r in rs[3:]:
    p_regla.remove(r)
p_fecha.addnext(p_regla)

# ---------------------------------------------------------------- introducción: párrafo 3
p3 = parrafos(caja_intro_p3)[1]
fin = runs(p3)[-1]
assert texto(fin) == '.'
pon_texto(fin, ', en coherencia con el Objetivo de Desarrollo Sostenible ')
nuevos = [run_nuevo(MOLDE_H, '[n.º]'), run_nuevo(MOLDE_K, '6'),
          run_nuevo(MOLDE_N, ' (en adelante, ODS '), run_nuevo(MOLDE_H, '[n.º]'),
          run_nuevo(MOLDE_N, ').')]
for r in reversed(nuevos):
    fin.addnext(r)

# ---------------------------------------------------------------- la imagen, a la introducción (hueco 6)
rs = runs(et_ods)
pon_texto(rs[0], '6  ')
assert texto(rs[2]) == ' de Desarrollo Sostenible (número y nombre)'
pon_texto(rs[2], ' de Desarrollo Sostenible: número y nombre, con su imagen')
for e in (et_ods, caja_ods, blanco_ods):
    body.remove(e)
for e in (et_ods, caja_ods, blanco_ods):
    caja_intro_p4.addprevious(e)

# ---------------------------------------------------------------- 4.2: regla
p = una([p for p in parrafos(caja_42_reglas) if texto(p).startswith('•El Objetivo de Desarrollo Sostenible')],
        'regla 4.2')
rs = runs(p)
assert texto(rs[2]) == ('El Objetivo de Desarrollo Sostenible, con número y nombre, y la línea o el '
                        'objetivo del contexto.')
pon_texto(rs[2], 'El Objetivo de Desarrollo Sostenible, en una línea al final del párrafo 1, porque ya '
                 'se presentó en la introducción. Después, la línea o el objetivo del contexto.')

# ---------------------------------------------------------------- 4.2: párrafo 1
fin = r42[-1]
assert texto(fin) == '.'
pon_texto(fin, ', en coherencia con el ODS ')
nuevos = [run_nuevo(MOLDE_H, '[n.º]'), run_nuevo(MOLDE_N, ', '), run_nuevo(MOLDE_H, '[nombre]'),
          run_nuevo(MOLDE_N, '.')]
for r in reversed(nuevos):
    fin.addnext(r)

# ---------------------------------------------------------------- 4.2: párrafo 2, solo el contexto
ps = parrafos(caja_42_p2)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 2: EL CONTEXTO')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rs = runs(ps[1])
assert [texto(r) for r in rs[:4]] == [
    'La situación conecta con los intereses del alumnado y con el Objetivo de Desarrollo Sostenible (ODS) ',
    '[número y nombre]', '3', ', y da continuidad a ']
pon_texto(rs[0], 'La situación conecta con los intereses del alumnado')
ps[1].remove(rs[1])
ps[1].remove(rs[2])
pon_texto(rs[3], ' y da continuidad a ')

# ---------------------------------------------------------------- marco normativo: anexo I y ODS
p_c2 = una([p for p in parrafos(caja_marco_h2) if 'Anexo I, los retos del siglo XXI' in texto(p)], 'comodín 2')
rs = runs(p_c2)
k = una([i for i, r in enumerate(rs) if texto(r) == '[el reto, literal]'], 'hueco del reto')
assert texto(rs[k + 1]) == '». Según la temática:'
pon_texto(rs[k + 1], ', e incorpora también los Objetivos de Desarrollo Sostenible de la Agenda 2030, como el ODS ')
nuevos = [run_nuevo(rs[k], '[n.º]'), run_nuevo(MOLDE_N, ' de esta propuesta». Según la temática, con el '
                                                       'ODS que usaste en tus supuestos:')]
for r in reversed(nuevos):
    rs[k + 1].addnext(r)

ODS_POR_RETO = {
    'Consumo responsable.': ' · ODS 12, Producción y consumo responsables (tema 15)',
    'Salud.': ' · ODS 3, Salud y bienestar (tema 1)',
    'Inclusión.': ' · ODS 10, Reducción de las desigualdades (tema 17)',
    'Convivencia.': ' · ODS 16, Paz, justicia e instituciones sólidas (tema 2)',
}
hechos = 0
for p in parrafos(caja_marco_h2):
    rs = runs(p)
    if len(rs) > 2 and texto(rs[2]) in ODS_POR_RETO:
        p.append(run_nuevo(MOLDE_GRIS, ODS_POR_RETO[texto(rs[2])]))
        hechos += 1
assert hechos == len(ODS_POR_RETO), hechos

# ---------------------------------------------------------------- conclusión: regla
r = una([r for r in body.iter(qn('w:r'))
         if 'ni Objetivos de Desarrollo Sostenible, que ya van en el 4.2,' in texto(r)], 'regla conclusión')
pon_texto(r, texto(r).replace('que ya van en el 4.2,', 'que ya van en la introducción y en el 4.2,'))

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
