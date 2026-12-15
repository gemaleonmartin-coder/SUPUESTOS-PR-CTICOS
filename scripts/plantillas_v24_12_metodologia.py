# -*- coding: utf-8 -*-
"""Plantillas v24_12, sobre la v24_11: en el 4.2.2, el artículo 7.2 va con su
norma (Decreto 101/2023) y encadenado, como en tus ocho supuestos:

    «Conforme a su artículo 7.2, la metodología es activa, motivadora y
    participativa, parte de los intereses del alumnado y combina el trabajo
    individual (…), el cooperativo (…) y el aprendizaje entre iguales (…)».

Así, lo que pide el artículo va pegado a su ejemplo en la propuesta. Después,
en el párrafo 2, la metodología principal y las técnicas cooperativas, y en
el 3, la orientación del anexo II, como en tus supuestos.

Cambios:
- La plantilla del 7.2 nombra la norma y lleva sus tres ejemplos (huecos 4 a 6).
- El artículo 7.2, literal, como NORMA, y dos comodines de tus temas 15 y 6.
- Los huecos se reordenan: 4 individual, 5 cooperativo (nuevo), 6 entre
  iguales, 7 metodología principal, 8 técnicas cooperativas, 9 anexo II.
- Ejemplos de tus supuestos para el trabajo individual y el cooperativo.
- La regla del epígrafe y el título de la tabla del artículo 6 nombran el
  Decreto 101/2023.

Uso: python3 -I plantillas_v24_12_metodologia.py ENTRADA.docx SALIDA.docx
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


def hijos():
    return list(body.iterchildren())


def tabla_que_empieza(cabecera):
    return una([t for t in body.iterchildren(qn('w:tbl')) if texto(t).startswith(cabecera)], cabecera)


def parrafo_que_empieza(inicio):
    return una([p for p in body.iterchildren(qn('w:p')) if texto(p).startswith(inicio)], inicio)


def tramo(desde, hasta):
    """Elementos del cuerpo desde «desde» (incluido) hasta «hasta» (excluido)."""
    hs = hijos()
    return hs[hs.index(desde):hs.index(hasta)]


def rehace_parrafo(p, piezas, moldes):
    """Deja en p solo las piezas [(tipo, texto)], cada una con el formato de su molde."""
    for r in runs(p):
        p.remove(r)
    for tipo, txt in piezas:
        r = copy.deepcopy(moldes[tipo])
        pon_texto(r, txt)
        p.append(r)


# ---------------------------------------------------------------- moldes
caja_p2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: ARTÍCULO 7.2')
p_plantilla = parrafos(caja_p2)[1]
rs = runs(p_plantilla)
MOLDE = {
    'n': copy.deepcopy(rs[0]),                                                   # texto normal
    'h': copy.deepcopy(una([r for r in rs if texto(r) == '[metodología principal]'], 'h')),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '4'], 'k')),          # número del hueco
}
caja_dua = una([t for t in body.iterchildren(qn('w:tbl'))
                if texto(t).startswith('PARA TODOS LOS BLOQUES NORMA')
                and 'e) Se potenciará el Diseño Universal' in texto(t)], 'caja del DUA')
p_norma = parrafos(caja_dua)[1]
rs = runs(p_norma)
MOLDE['norma'] = copy.deepcopy(rs[0])
MOLDE['sep'] = copy.deepcopy(rs[1])
MOLDE['cursiva'] = copy.deepcopy(rs[2])
MOLDE['gris'] = copy.deepcopy(rs[3])
assert texto(MOLDE['norma']) == ' NORMA ' and texto(MOLDE['gris']).startswith('· Decreto')

# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.11')
pon_texto(runs(p_ver)[0], 'Versión 24.12 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- regla del epígrafe
REGLA_VIEJA = ('El artículo 6, solo aquí: tres principios, cada uno con su ejemplo en la propuesta. '
               'Después, el 7.2.')
REGLA_NUEVA = ('El artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada uno con su '
               'ejemplo en la propuesta. En el mismo párrafo, el artículo 7.2 del Decreto 101/2023, '
               'encadenado como en tus supuestos: el trabajo individual, el cooperativo y el '
               'aprendizaje entre iguales, cada uno con su ejemplo en la propuesta.')
r = una([r for r in body.iter(qn('w:r')) if texto(r) == REGLA_VIEJA], 'regla')
pon_texto(r, REGLA_NUEVA)

# ---------------------------------------------------------------- título de la tabla del artículo 6
p_t6 = parrafo_que_empieza('Si el supuesto pide otro principio: el artículo 6 por bloques')
r = una([r for r in runs(p_t6) if 'el artículo 6 por bloques' in texto(r)], 'título art. 6')
pon_texto(r, texto(r).replace('el artículo 6 por bloques', 'el artículo 6 del Decreto 101/2023 por bloques'))

# ---------------------------------------------------------------- piezas que se mueven
et_met = parrafo_que_empieza('4  Metodología principal')
et_ind = parrafo_que_empieza('5  Ejemplo de trabajo individual')
et_coo = parrafo_que_empieza('6  Aprendizaje cooperativo y sus técnicas')
et_igu = parrafo_que_empieza('7  Ejemplo de aprendizaje entre iguales')
caja_p3 = tabla_que_empieza('SIEMPRE · PÁRRAFO 3: LA ORIENTACIÓN METODOLÓGICA')
hs = hijos()
blanco_p2 = hs[hs.index(caja_p2) + 1]
assert blanco_p2.tag == qn('w:p') and texto(blanco_p2) == ''
assert hs[hs.index(caja_p2) + 2] is et_met

seg_met = tramo(et_met, et_ind)
seg_ind = tramo(et_ind, et_coo)
seg_coo = tramo(et_coo, et_igu)
seg_igu = tramo(et_igu, caja_p3)
blanco = copy.deepcopy(blanco_p2)

# Cajas de ejemplo que se copian
caja_igu_todos = seg_igu[1]
caja_igu_gen = una([e for e in seg_igu if texto(e).startswith('BLOQUE GENERAL')], 'igu general')
caja_igu_len = una([e for e in seg_igu if texto(e).startswith('BLOQUE DE LENGUA')], 'igu lengua')
assert texto(caja_igu_todos).startswith('PARA TODOS LOS BLOQUES')


def caja_supuestos(molde, ejemplos):
    """Copia de una caja «En tus supuestos:» con otras viñetas [(texto, tema)].
    Si las viñetas van en dos columnas (tabla interior), se reparten igual."""
    t = copy.deepcopy(molde)
    ps = parrafos(t)
    assert texto(ps[1]) == 'En tus supuestos:'
    vinetas = [p for p in ps if texto(p).startswith('•')]
    vineta = vinetas[0]
    columnas = []
    for p in vinetas:
        if p.getparent() not in columnas:
            columnas.append(p.getparent())
    for p in vinetas:
        p.getparent().remove(p)
    nuevas = []
    for txt, tema in ejemplos:
        v = copy.deepcopy(vineta)
        rs = runs(v)
        assert texto(rs[0]) == '•' and texto(rs[-1]).startswith(' · Tema')
        pon_texto(rs[2], txt)
        pon_texto(rs[-1], ' · ' + tema)
        for r in rs[3:-1]:
            v.remove(r)
        nuevas.append(v)
    if len(columnas) == 1:
        reparto = [nuevas]
    else:
        assert len(columnas) == 2
        mitad = (len(nuevas) + 1) // 2
        reparto = [nuevas[:mitad], nuevas[mitad:]]
    for col, grupo in zip(columnas, reparto):
        assert grupo
        for v in grupo:
            col.append(v)
    return t


IND_GEN = [('cada estudiante entrevista a un abuelo o una abuela', 'Tema 1'),
           ('cada estudiante redacta una parte del reglamento', 'Tema 2'),
           ('cada estudiante redacta sus preguntas', 'Tema 6')]
IND_LEN = [('cada estudiante redacta una parte de la adaptación', 'Tema 14'),
           ('cada estudiante escribe el anuncio de su objeto', 'Tema 15'),
           ('cada estudiante escribe su receta lectora', 'Tema 16'),
           ('cada estudiante prepara su intervención', 'Tema 17'),
           ('la lectura previa en casa', 'Tema 18')]
COO_GEN = [('cada equipo adapta un juego', 'Tema 1'),
           ('cada equipo diseña un juego', 'Tema 2'),
           ('el episodio de cada equipo', 'Tema 6')]
COO_LEN = [('cada equipo adapta una leyenda', 'Tema 14'),
           ('cada equipo se encarga de un tipo de texto', 'Tema 15'),
           ('cada equipo prepara una mochila viajera', 'Tema 16'),
           ('cada equipo construye una defensa', 'Tema 17'),
           ('los equipos de los grupos interactivos', 'Tema 18')]

# ---------------------------------------------------------------- caja del 7.2 (párrafo 1, segunda parte)
caja_72 = copy.deepcopy(caja_p2)
ps = parrafos(caja_72)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 1, SEGUNDA PARTE: ARTÍCULO 7.2 DEL DECRETO 101/2023')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rehace_parrafo(ps[1], [
    ('n', 'Conforme al artículo 7.2 del Decreto 101/2023, la metodología es activa, motivadora y '
          'participativa, parte de los intereses del alumnado y combina el trabajo individual ('),
    ('h', '[ejemplo]'), ('k', '4'),
    ('n', '), el cooperativo ('),
    ('h', '[ejemplo]'), ('k', '5'),
    ('n', ') y el aprendizaje entre iguales ('),
    ('h', '[ejemplo]'), ('k', '6'),
    ('n', ').'),
], MOLDE)

# La norma, literal, con dos comodines de tus supuestos
et_norma = copy.deepcopy(p_t6)
rs = runs(et_norma)
pon_texto(rs[0], 'El artículo 7.2 del Decreto 101/2023, literal, y cómo lo encadenaste')
for r in rs[1:]:
    et_norma.remove(r)

caja_norma = copy.deepcopy(caja_igu_todos)
ps = parrafos(caja_norma)
assert texto(ps[0]) == 'PARA TODOS LOS BLOQUES' and texto(ps[1]).startswith(' 1.ª OPCIÓN')
p_com = una([p for p in ps if texto(p).startswith(' COMODÍN 1 ')], 'comodín')
molde_comodin = copy.deepcopy(runs(p_com)[0])
p_n, p_c1 = ps[1], p_com
celda = p_n.getparent()
for p in ps[2:]:
    celda.remove(p)
p_c2 = copy.deepcopy(p_c1)
celda.append(p_c1)
celda.append(p_c2)
rehace_parrafo(p_n, [
    ('norma', ' NORMA '), ('sep', '  '),
    ('cursiva', '2. La metodología tendrá un carácter fundamentalmente activo, motivador y '
                'participativo, partirá de los intereses del alumnado, favorecerá el trabajo '
                'individual, cooperativo y el aprendizaje entre iguales mediante la utilización de '
                'enfoques orientados desde una perspectiva de género, al respeto a las diferencias '
                'individuales, a la inclusión y al trato no discriminatorio, e integrará en todas las '
                'áreas referencias a la vida cotidiana y al entorno inmediato. '),
    ('gris', '· Decreto 101/2023, artículo 7.2'),
], MOLDE)
MOLDE['comodin'] = molde_comodin
rehace_parrafo(p_c1, [
    ('comodin', ' COMODÍN 1 '),
    ('n', '  La vida cotidiana y el entorno, como en tu tema 15: «Conforme al artículo 7.2 del '
          'Decreto 101/2023, que pide integrar “referencias a la vida cotidiana y al entorno '
          'inmediato”, la metodología es…».'),
    ('gris', ' · Tema 15'),
], MOLDE)
rehace_parrafo(p_c2, [
    ('comodin', ' COMODÍN 2 '),
    ('n', '  La perspectiva de género del mismo artículo, en los roles rotativos del párrafo 2: '
          '«para que ellas también manejen los dispositivos y ellos también escriban».'),
    ('gris', ' · Tema 6'),
], MOLDE)

# ---------------------------------------------------------------- hueco 4: trabajo individual
pon_texto(runs(et_ind)[0], '4  ')
nuevo_ind = seg_ind + [caja_supuestos(caja_igu_gen, IND_GEN), copy.deepcopy(blanco),
                       caja_supuestos(caja_igu_len, IND_LEN), copy.deepcopy(blanco)]

# ---------------------------------------------------------------- hueco 5: trabajo cooperativo (nuevo)
et_coo_ej = copy.deepcopy(et_ind)
rs = runs(et_coo_ej)
pon_texto(rs[0], '5  ')
pon_texto(rs[1], 'Ejemplo de trabajo cooperativo: qué hace cada equipo')
for r in rs[2:]:
    et_coo_ej.remove(r)
caja_coo_todos = copy.deepcopy(caja_igu_todos)
ps = parrafos(caja_coo_todos)
celda = ps[1].getparent()
for p in ps[2:]:
    celda.remove(p)
rs = runs(ps[1])
assert texto(rs[0]) == ' 1.ª OPCIÓN '
pon_texto(rs[1], '  cada equipo elabora una parte del producto final.')
for r in rs[2:]:
    ps[1].remove(r)
nuevo_coo_ej = [et_coo_ej, caja_coo_todos, copy.deepcopy(blanco),
                caja_supuestos(caja_igu_gen, COO_GEN), copy.deepcopy(blanco),
                caja_supuestos(caja_igu_len, COO_LEN), copy.deepcopy(blanco)]

# ---------------------------------------------------------------- hueco 6: entre iguales
pon_texto(runs(et_igu)[0], '6  ')

# ---------------------------------------------------------------- párrafo 2: metodología principal y técnicas
ps = parrafos(caja_p2)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 2: METODOLOGÍA PRINCIPAL Y TÉCNICAS COOPERATIVAS')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rehace_parrafo(ps[1], [
    ('n', 'La metodología principal es '),
    ('h', '[metodología principal]'), ('k', '7'),
    ('n', ', que según '), ('h', '[autor (año)]'), ('n', ' '), ('h', '[rasgo esencial]'),
    ('n', ' y que aquí se concreta en '), ('h', '[despliegue]'),
    ('n', '. Se trabaja en equipos heterogéneos con roles rotativos y técnicas cooperativas '
          '(Alonso et al., 2024) como '),
    ('h', '[técnica 1]'), ('k', '8'),
    ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', ', y '), ('h', '[técnica 2]'),
    ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- hueco 7: metodología principal
pon_texto(runs(et_met)[0], '7  ')
r = una([r for e in seg_met for r in e.iter(qn('w:r')) if 'Sus técnicas, en el hueco 6' in texto(r)],
        'hueco 6 → 8')
pon_texto(r, texto(r).replace('Sus técnicas, en el hueco 6', 'Sus técnicas, en el hueco 8'))

# ---------------------------------------------------------------- hueco 8: técnicas cooperativas
pon_texto(runs(et_coo)[0], '8  ')

# ---------------------------------------------------------------- hueco 9: anexo II
p3 = parrafos(caja_p3)[1]
k8 = una([r for r in runs(p3) if texto(r) == '8'], 'número 8 del párrafo 3')
pon_texto(k8, '9')
et_anexo = parrafo_que_empieza('8  Idea clave de la orientación')
pon_texto(runs(et_anexo)[0], '9  ')

# ---------------------------------------------------------------- nuevo orden
for e in [caja_p2, blanco_p2] + seg_met + seg_ind + seg_coo + seg_igu:
    body.remove(e)
orden = ([caja_72, copy.deepcopy(blanco), et_norma, caja_norma, copy.deepcopy(blanco)]
         + nuevo_ind + nuevo_coo_ej + seg_igu
         + [caja_p2, blanco_p2] + seg_met + seg_coo)
for e in orden:
    caja_p3.addprevious(e)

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
