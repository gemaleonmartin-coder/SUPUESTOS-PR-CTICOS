# -*- coding: utf-8 -*-
"""Plantillas v24_15, sobre la v24_14: la metodología (4.2.2) con otro
comienzo y en dos párrafos que se encadenan.

Antes, el párrafo 1 abría con la lista del artículo 6 y el 7.2 (no aportaba
nada) y el 2 entraba a saco con «La metodología principal es…». Ahora:

- Párrafo 1: se empieza por la metodología principal, al servicio del reto;
  el artículo 7.2 del Decreto 101/2023 la respalda, con su ejemplo de trabajo
  individual, cooperativo y entre iguales, y los equipos con sus técnicas.
- Párrafo 2: «Esta forma de trabajar concreta, además, los principios
  pedagógicos del artículo 6 del Decreto 101/2023…», con sus tres ejemplos.
- Párrafo 3: la orientación del anexo II, igual.
- Debajo del párrafo 1, los dos párrafos montados con los datos de tu tema 1.
- Huecos en el orden de lectura: 1 metodología principal, 2 individual,
  3 cooperativo, 4 entre iguales, 5 técnicas, 6 DUA, 7 Andalucía, 8 digital,
  9 anexo II. Se corrigen las remisiones (hueco 5 en el comodín del
  aprendizaje cooperativo, hueco 7 en el 4.2.3 y «párrafo 1» en el comodín
  de la perspectiva de género).
- Gamificación: fuera lo de «envoltorio». Se define con tu libreta definitiva
  (mecánicas de juego al proceso de enseñanza) y Prieto-Andreu et al. (2022).
  En el ejemplo del tema 17, «con una gamificación» en vez de «envuelto en».

Uso: python3 -I plantillas_v24_15_metodologia.py ENTRADA.docx SALIDA.docx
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
    hs = hijos()
    return hs[hs.index(desde):hs.index(hasta)]


def rehace_parrafo(p, piezas, moldes):
    for r in runs(p):
        p.remove(r)
    for tipo, txt in piezas:
        r = copy.deepcopy(moldes[tipo])
        pon_texto(r, txt)
        p.append(r)


def cambia_run(contiene, viejo, nuevo):
    r = una([r for r in body.iter(qn('w:r')) if contiene in texto(r)], contiene[:40])
    assert viejo in texto(r), viejo
    pon_texto(r, texto(r).replace(viejo, nuevo))


# ---------------------------------------------------------------- piezas
B = tabla_que_empieza('SIEMPRE · PÁRRAFO 1: PRINCIPIOS PEDAGÓGICOS (ARTÍCULO 6)')
C = parrafo_que_empieza('1  Ejemplo del Diseño Universal')
D = parrafo_que_empieza('2  Ejemplo de Andalucía')
E = parrafo_que_empieza('3  Ejemplo de lo digital')
F = parrafo_que_empieza('Si el supuesto pide otro principio')
G = tabla_que_empieza('SIEMPRE · PÁRRAFO 1, SEGUNDA PARTE: ARTÍCULO 7.2')
H = parrafo_que_empieza('El artículo 7.2 del Decreto 101/2023, literal')
I = parrafo_que_empieza('4  Ejemplo de trabajo individual')
J = parrafo_que_empieza('5  Ejemplo de trabajo cooperativo')
K = parrafo_que_empieza('6  Ejemplo de aprendizaje entre iguales')
L = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: METODOLOGÍA PRINCIPAL')
M = parrafo_que_empieza('7  Metodología principal')
N = parrafo_que_empieza('8  Aprendizaje cooperativo y sus técnicas')
O = tabla_que_empieza('SIEMPRE · PÁRRAFO 3: LA ORIENTACIÓN METODOLÓGICA')
hs = hijos()
assert hs.index(B) < hs.index(C) < hs.index(D) < hs.index(E) < hs.index(F) < hs.index(G) < hs.index(H) \
    < hs.index(I) < hs.index(J) < hs.index(K) < hs.index(L) < hs.index(M) < hs.index(N) < hs.index(O)

segB, segC, segD, segE, segF = tramo(B, C), tramo(C, D), tramo(D, E), tramo(E, F), tramo(F, G)
segG, segH, segI, segJ, segK = tramo(G, H), tramo(H, I), tramo(I, J), tramo(J, K), tramo(K, L)
segL, segM, segN = tramo(L, M), tramo(M, N), tramo(N, O)
for seg in (segB, segG, segL):
    assert len(seg) == 2 and texto(seg[1]) == '', [texto(e)[:30] for e in seg]

# Moldes de la plantilla (de la caja del 7.2)
rs = runs(parrafos(G)[1])
MOLDE = {
    'n': copy.deepcopy(rs[0]),
    'h': copy.deepcopy([r for r in rs if texto(r) == '[ejemplo]'][0]),
    'k': copy.deepcopy(una([r for r in rs if texto(r) == '4'], 'número')),
}

# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.14')
pon_texto(runs(p_ver)[0], 'Versión 24.15 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- regla del epígrafe
cambia_run('El artículo 6 del Decreto 101/2023, solo aquí: tres principios',
           texto(una([r for r in body.iter(qn('w:r'))
                      if texto(r).startswith('El artículo 6 del Decreto 101/2023, solo aquí')], 'regla')),
           'Se empieza por la metodología principal, al servicio del reto, y el artículo 7.2 del '
           'Decreto 101/2023 la respalda, con su ejemplo de trabajo individual, cooperativo y entre '
           'iguales. Después, el artículo 6 del Decreto 101/2023, solo aquí: tres principios, cada uno '
           'con su ejemplo en la propuesta.')

# ---------------------------------------------------------------- párrafo 1 (caja G)
ps = parrafos(G)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 1: LA METODOLOGÍA PRINCIPAL, AL SERVICIO DEL RETO, Y EL '
                          'ARTÍCULO 7.2')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rehace_parrafo(ps[1], [
    ('n', 'Para afrontar el reto de '), ('h', '[reto]'),
    ('n', ', la propuesta se articula mediante '), ('h', '[metodología principal]'), ('k', '1'),
    ('n', ', que según '), ('h', '[autor (año)]'), ('n', ' '), ('h', '[rasgo esencial]'),
    ('n', ' y que aquí se concreta en '), ('h', '[despliegue]'),
    ('n', '. Así, como pide el artículo 7.2 del Decreto 101/2023, la metodología es activa, motivadora '
          'y participativa, parte de los intereses del alumnado y combina el trabajo individual ('),
    ('h', '[ejemplo]'), ('k', '2'),
    ('n', '), el cooperativo ('), ('h', '[ejemplo]'), ('k', '3'),
    ('n', ') y el aprendizaje entre iguales ('), ('h', '[ejemplo]'), ('k', '4'),
    ('n', '). Los equipos, heterogéneos y con roles rotativos, emplean técnicas cooperativas '
          '(Alonso et al., 2024) como '),
    ('h', '[técnica 1]'), ('k', '5'), ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', ', y '), ('h', '[técnica 2]'), ('n', ', en la que '), ('h', '[cómo funciona]'),
    ('n', '.'),
], MOLDE)

# ---------------------------------------------------------------- párrafo 2 (caja B)
ps = parrafos(B)
pon_texto(runs(ps[0])[0], 'SIEMPRE · PÁRRAFO 2: LOS PRINCIPIOS DEL ARTÍCULO 6, EN LA PROPUESTA')
for r in runs(ps[0])[1:]:
    pon_texto(r, '')
rehace_parrafo(ps[1], [
    ('n', 'Esta forma de trabajar concreta, además, los principios pedagógicos del artículo 6 del '
          'Decreto 101/2023, en especial el Diseño Universal para el Aprendizaje ('),
    ('h', '[ejemplo]'), ('k', '6'),
    ('n', '), el conocimiento del patrimonio cultural y natural de Andalucía ('),
    ('h', '[ejemplo]'), ('k', '7'),
    ('n', ') y la integración de las tecnologías de la información y la comunicación ('),
    ('h', '[ejemplo]'), ('k', '8'),
    ('n', ').'),
], MOLDE)

# ---------------------------------------------------------------- ejemplo con tu tema 1
molde_ej = una([t for t in body.iterchildren(qn('w:tbl'))
                if texto(t).startswith('BLOQUE GENERAL · TEMAS 1 A 6Tema 2 · «Aquí nadie pierde»')],
               'ejemplo de la conclusión')
caja_ej = copy.deepcopy(molde_ej)
ps = parrafos(caja_ej)
pon_texto(runs(ps[1])[0], 'Con los datos de tu tema 1 · «Abuelos en juego» (párrafos 1 y 2)')
for r in runs(ps[1])[1:]:
    pon_texto(r, '')
EJ = [
    'Para afrontar el reto de mejorar la salud de los abuelos y la propia a través del juego, la '
    'propuesta se articula mediante el aprendizaje-servicio, que integra en un mismo proyecto el '
    'aprendizaje curricular y un servicio a la comunidad (Batlle, 2020). Aquí, la necesidad es el '
    'sedentarismo de los abuelos y del propio alumnado; el servicio, una mañana activa y una guía de '
    'juegos; y la entidad aliada, el centro de salud. Así, como pide el artículo 7.2 del Decreto '
    '101/2023, la metodología es activa, motivadora y participativa, parte de los intereses del '
    'alumnado y combina el trabajo individual (cada estudiante entrevista a un abuelo o una abuela), el '
    'cooperativo (cada equipo adapta un juego) y el aprendizaje entre iguales (los ensayos en pareja '
    'como monitores). Los equipos, heterogéneos y con roles rotativos, emplean técnicas cooperativas '
    '(Alonso et al., 2024) como el 1-2-4, en el que cada estudiante piensa su respuesta, la contrasta '
    'en pareja y el equipo acuerda la mejor, y el folio giratorio, en el que cada miembro redacta una '
    'parte de la ficha y pasa el folio al siguiente.',
    'Esta forma de trabajar concreta, además, los principios pedagógicos del artículo 6 del Decreto '
    '101/2023, en especial la realización de proyectos significativos para el alumnado (letra i), con '
    'el servicio a los abuelos, y el patrimonio cultural de Andalucía y su folclore (letra g), con los '
    'juegos populares.',
]
for p, txt in zip(ps[2:4], EJ):
    rs = runs(p)
    pon_texto(rs[0], txt)
    for r in rs[1:]:
        p.remove(r)
for p in ps[4:]:
    p.getparent().remove(p)
blanco = copy.deepcopy(segG[1])

# ---------------------------------------------------------------- huecos renumerados
for et, num in ((M, '1  '), (I, '2  '), (J, '3  '), (K, '4  '), (N, '5  '), (C, '6  '), (D, '7  '),
                (E, '8  ')):
    pon_texto(runs(et)[0], num)

# ---------------------------------------------------------------- remisiones
cambia_run('Sus técnicas, en el hueco 8', 'Sus técnicas, en el hueco 8', 'Sus técnicas, en el hueco 5')
cambia_run('principio g) de la metodología (hueco 2 del 4.2.2)', 'hueco 2 del 4.2.2', 'hueco 7 del 4.2.2')
cambia_run('en los roles rotativos del párrafo 2', 'del párrafo 2', 'del párrafo 1')

# ---------------------------------------------------------------- gamificación, sin «envoltorio»
p = una([p for p in body.iter(qn('w:p')) if 'envoltorio narrativo y lúdico de la metodología' in texto(p)],
        'gamificación')
rs = runs(p)
k = una([i for i, r in enumerate(rs) if 'envoltorio narrativo' in texto(r)], 'run gamificación')
pon_texto(rs[k], ' Incorpora mecánicas de juego (narrativa, puntos, insignias y clasificaciones) al '
                 'proceso de enseñanza y, según Prieto-Andreu et al. (2022), mejora la motivación y el '
                 'rendimiento. Acompaña a la metodología principal, por ejemplo, con una misión que da una '
                 'insignia por cada reto superado. Los puntos nunca cuentan en la nota.')
assert texto(rs[k + 1]).strip() == '' and len(rs) == k + 2
pon_texto(rs[k + 1], ' · Tu libreta definitiva y tu programación')

p = una([p for p in body.iter(qn('w:p')) if 'envuelto en una gamificación' in texto(p)], 'tema 17')
rs = runs(p)
assert texto(rs[-1]) == ' · Tema 17'
pon_texto(rs[2], 'El eje es el juego de rol del juicio simulado, con una gamificación (citación, '
                 'expediente, pruebas y veredicto) que, según Prieto-Andreu et al. (2022), mejora la '
                 'motivación y el rendimiento.')
pon_texto(rs[-1], ' · Tema 17, sin «envuelto»')

# ---------------------------------------------------------------- nuevo orden
for e in segB + segC + segD + segE + segF + segG + segH + segI + segJ + segK + segL + segM + segN:
    body.remove(e)
orden = (segG + [caja_ej, blanco] + segH + segM + segI + segJ + segK + segN
         + segB + segC + segD + segE + segF)
for e in orden:
    O.addprevious(e)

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
