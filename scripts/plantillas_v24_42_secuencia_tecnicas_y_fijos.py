# -*- coding: utf-8 -*-
"""Plantillas v24_42, sobre la v24_41: SOLO la secuencia didáctica (4.2.3):
- párrafo final: el contexto secundario o escolar queda en «la presentación del producto final», sin
  «junto al otro grupo del curso»;
- las tres técnicas cooperativas, repartidas en las fases como en tus supuestos: el 1-2-4 en la
  motivación (temas 1, 2, 6, 14, 15 y 17), los lápices al centro en la exploración (temas 1, 2, 6,
  14, 15 y 17) y el folio giratorio en la estructuración, para revisar los borradores (temas 1, 2,
  14 y 15); con ello, la regla de las cinco fases;
- lo que va siempre: la rutina «Antes pensaba… ahora pienso», en asamblea (tus ocho supuestos; la
  asamblea, la del proceso reflexivo del párrafo final), y la rúbrica analítica de Séneca para la
  evidencia final (tu programación, figura 27, y la regla del 4.2.5);
- fuera el hueco 8 (la reflexión final): su etiqueta y sus opciones; su tabla de lengua (repetir la
  grabación o la prueba inicial) pasa al hueco 5, la evaluación inicial que se repite; los huecos 9,
  10 y 11 pasan a 8, 9 y 10.

Uso: python3 -I plantillas_v24_42_secuencia_tecnicas_y_fijos.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.41')
pon_texto(runs(p_ver)[0], 'Versión 24.42 · 16 de diciembre de 2026')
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


def run_de(p, empieza):
    return una([r for r in runs(p) if texto(r).startswith(empieza)], empieza)


# reglas: las técnicas, en la regla de las cinco fases
REGLAS = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
pr = una([p for p in parrafos(REGLAS) if texto(p).startswith('•Cinco fases con nombre.')], 'regla fases')
r = run_de(pr, 'Cinco fases con nombre.')
pon_texto(r, texto(r).replace(
    'Cinco fases con nombre.',
    'Cinco fases con nombre y las tres técnicas cooperativas repartidas: el 1-2-4, en la motivación; '
    'los lápices al centro, en la exploración, y el folio giratorio, en la estructuración.', 1))

# las cinco fases
FASES = caja('SIEMPRE · PÁRRAFOS 2 A 6')
ps = parrafos(FASES)
mot, exp_, est, apl, con = ps[1:6]
assert texto(mot).startswith('Motivación y activación') and texto(exp_).startswith('Exploración')
assert texto(est).startswith('Estructuración') and texto(apl).startswith('Aplicación')
assert texto(con).startswith('Conclusión y difusión')
M = moldes_de(mot)
M['n'] = copy.deepcopy(run_de(mot, ' «'))          # el normal, no el título en negrita
assert M['n'].find(qn('w:rPr')) is None or M['n'].find(qn('w:rPr')).find(qn('w:b')) is None

# motivación: el 1-2-4
r = run_de(mot, ', que activa lo que ya sabe (pauta 3.1')
pon_texto(r, texto(r).replace(', que activa lo que ya sabe',
                              '. Con un 1-2-4, el grupo recoge en un mural lo que ya sabe', 1))

# exploración: los lápices al centro
M['t'] = copy.deepcopy(runs(exp_)[0])
rehace_parrafo(exp_, [
    ('t', 'Exploración (sesiones 3 a 5).'), ('n', ' «'), ('h', '[Nombre]'), ('n', '»: '), ('h', '[qué se hace]'),
    ('n', '. Con los lápices al centro, cada equipo analiza '), ('h', '[qué]'),
    ('n', '. Como evidencia del criterio '), ('h', '[código]'), ('k', '6'), ('n', ' de '), ('h', '[área]'),
    ('n', ', '), ('h', '[ejercicio]'), ('n', ', que se valora con '), ('h', '[instrumento]'),
    ('n', ' para retroalimentar.'),
], M)

# estructuración: el folio giratorio, para revisar los borradores
r = run_de(est, ', con una plantilla en tres niveles de ayuda')
assert texto(r).endswith('dentro del aula. '), texto(r)
pon_texto(r, texto(r) + 'Con un folio giratorio, los borradores pasan por los demás equipos, que los revisan. ')

# conclusión: la rúbrica analítica de Séneca y la rutina «Antes pensaba… ahora pienso», en asamblea
M['t'] = copy.deepcopy(runs(con)[0])
rehace_parrafo(con, [
    ('t', 'Conclusión y difusión (sesión 12).'), ('n', ' «'), ('h', '[Nombre]'), ('n', '»: '),
    ('h', '[producto ante el público]'), ('n', ' (DUA, pauta 7.2: un reto real y con público). '),
    ('h', '[El producto]'),
    ('n', ' es la evidencia final del criterio '), ('h', '[código]'),
    ('n', ', que se valora con la rúbrica analítica de Séneca. Por último, el grupo reflexiona en asamblea '
          'con la rutina «Antes pensaba… ahora pienso» y repite '), ('h', '[la evaluación inicial]'),
    ('n', ' para comprobar su progreso.'),
], M)

# párrafo final: el contexto secundario, sin «junto al otro grupo del curso»
FINAL = caja('SIEMPRE · PÁRRAFO FINAL: EN CONJUNTO')
pf = parrafos(FINAL)[1]
r = run_de(pf, '; el secundario o escolar, con la presentación del producto final junto al otro grupo')
pon_texto(r, texto(r).replace(' junto al otro grupo del curso;', ';', 1))
nums = [r for r in runs(pf) if es_numero(r)]
assert [texto(r) for r in nums] == ['9', '10', '11'], [texto(r) for r in nums]
for r, n in zip(nums, ['8', '9', '10']):
    pon_texto(r, n)

# hueco 8 (la reflexión final): fuera su etiqueta y sus opciones; su tabla de lengua, al hueco 5
E8 = etq('8', 'Reflexión final')
t8 = E8.getnext()
b1 = t8.getnext()
tl = b1.getnext()
b2 = tl.getnext()
assert texto(t8).startswith('PARA TODOS LOS BLOQUES') and 'Antes pensaba' in texto(t8)
assert texto(b1) == '' and texto(b2) == '' and b1.tag == b2.tag == qn('w:p')
assert texto(tl).startswith('BLOQUE DE LENGUA · TEMAS 14 A 19') and 'repetir la grabación inicial' in texto(tl)
assert texto(b2.getnext()).startswith('El DUA fase a fase')
for q in (E8, t8, b1, b2):
    body.remove(q)
E5 = etq('5', 'Evaluación inicial')
t5 = E5.getnext()
b5 = t5.getnext()
assert texto(t5).startswith('PARA TODOS LOS BLOQUES') and 'KPSI' in texto(t5) and texto(b5) == ''
b5.addnext(tl)

# 9, 10 y 11 pasan a 8, 9 y 10
for viejo, nuevo, empieza in [('9', '8', 'Los tres contextos'), ('10', '9', 'Escenarios'),
                              ('11', '10', 'Actividad complementaria')]:
    pon_texto(runs(etq(viejo, empieza))[0], nuevo + '  ')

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
