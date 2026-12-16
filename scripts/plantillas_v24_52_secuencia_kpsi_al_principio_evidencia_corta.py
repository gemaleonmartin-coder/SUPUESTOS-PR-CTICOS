# -*- coding: utf-8 -*-
"""Plantillas v24_52, sobre la v24_51: la secuencia didáctica (4.2.3).
- El KPSI o el Q-sort, solo al principio y sin llamarlo evaluación inicial; al final, en su lugar, el mural.
- La evidencia, corta: «(Evidencia: decálogo, LCL3.1.a)», el ejercicio y el código del criterio.
- En la estructuración, más apoyo de la tutoría, no de profesorado externo al aula.
Se ajustan la regla y la etiqueta del KPSI y el Q-sort.

Uso: python3 -I plantillas_v24_52_secuencia_kpsi_al_principio_evidencia_corta.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.51')
pon_texto(runs(p_ver)[0], 'Versión 24.52 · 16 de diciembre de 2026')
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


def run_de(p, empieza):
    return una([r for r in runs(p) if texto(r).startswith(empieza)], empieza)


FASES = caja('SIEMPRE · PÁRRAFOS 2 A 6')
REG = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
ps = parrafos(FASES)
mot, exp_, est, apl, con = ps[1:6]
M = moldes_de(exp_)
M['n'] = copy.deepcopy(run_de(mot, ' «'))
assert M['n'].find(qn('w:rPr')) is None or M['n'].find(qn('w:rPr')).find(qn('w:b')) is None


def fase(p, titulo, piezas):
    M['t'] = copy.deepcopy(runs(p)[0])
    assert texto(runs(p)[0]) == titulo, texto(runs(p)[0])
    rehace_parrafo(p, [('t', titulo), ('n', ' «'), ('h', '[Nombre]'), ('n', '»: ')] + piezas, M)


assert '. Como evaluación inicial, cada estudiante completa [un KPSI de los objetivos o un Q-sort sobre sus ideas], que ' \
       'se repetirá al final. Después, con un 1-2-4' in texto(mot)
fase(mot, 'Motivación y activación (sesiones 1 y 2).', [
    ('h', '[qué se hace]'), ('n', '. Primero, cada estudiante completa '),
    ('h', '[un KPSI de los objetivos o un Q-sort sobre sus ideas]'),
    ('n', '. Después, con un 1-2-4, el grupo debate '), ('h', '[qué]'),
    ('n', ' hasta llegar a una conclusión común, que recoge en '), ('h', '[la pizarra digital o un Padlet]'),
    ('n', ' (DUA: principio de representación, pauta 3.1). Se plantea entonces el reto: «'), ('h', '[título]'),
    ('n', '».')])

assert '(Evidencia: [ejercicio], criterio [código]1 de [área], con [instrumento] para retroalimentar).' in texto(exp_)
fase(exp_, 'Exploración (sesiones 3 a 5).', [
    ('h', '[qué se hace]'), ('n', '. Con los lápices al centro, cada equipo explora e investiga '), ('h', '[qué]'),
    ('n', ' en '), ('h', '[libros de la biblioteca, textos variados o recursos digitales, como vídeos o páginas web]'),
    ('n', ' (Evidencia: '), ('h', '[ejercicio]'), ('n', ', '), ('h', '[código]'), ('k', '1'),
    ('n', '). Con la actividad complementaria «'), ('h', '[nombre]'), ('n', '», '),
    ('h', '[salida o visita]'), ('n', ', el grupo obtiene lo que el aula no tiene: '), ('h', '[aportación]'),
    ('k', '2'), ('n', '. En casa, con la actividad «'), ('h', '[nombre]'), ('n', '»'), ('k', '3'),
    ('n', ', cada estudiante '), ('h', '[qué hace con su familia]'), ('n', '.')])

assert '(DUA: principio de compromiso, pauta 8.2) y el apoyo del profesorado de Pedagogía Terapéutica dentro del ' \
       'aula.' in texto(est)
fase(est, 'Estructuración (sesiones 6 a 8).', [
    ('h', '[qué se hace]'),
    ('n', ', con una plantilla en tres niveles de ayuda (DUA: principio de compromiso, pauta 8.2) y más apoyo de la '
          'tutoría. Con un folio giratorio, los borradores pasan por los demás equipos, que los revisan (Evidencia: '),
    ('h', '[ejercicio]'), ('n', ', '), ('h', '[código]'), ('n', ').')])

assert texto(con).endswith('debate en asamblea lo aprendido con la rutina «Antes pensaba… ahora pienso» y repite '
                           '[el KPSI o el Q-sort] para comprobar su progreso.'), texto(con)
fase(con, 'Conclusión y difusión (sesión 12).', [
    ('h', '[producto ante el público]'), ('n', ' (Evidencia: '), ('h', '[el producto]'), ('n', ', '),
    ('h', '[código]'),
    ('n', '), un reto real y con público (DUA: principio de compromiso, pauta 7.2). Por último, el grupo debate en '
          'asamblea lo aprendido con la rutina «Antes pensaba… ahora pienso» y recoge en un mural los datos '
          'obtenidos.')])

# ---------------------------------------------------------------- la etiqueta del KPSI y el Q-sort
EK = una([x for x in els if x.tag == qn('w:p') and texto(x).startswith('El KPSI o el Q-sort, uno de los dos')], 'KPSI')
rs = runs(EK)
assert texto(rs[2]) == ', uno de los dos, al principio y al final: cómo son'
pon_texto(rs[2], ', uno de los dos y solo al principio: cómo son')

# ---------------------------------------------------------------- la regla
q = una([q for q in parrafos(REG) if texto(q).startswith('•Cinco fases con nombre')], 'regla fases')
r = runs(q)[-1]
t = texto(r)
VIEJO = ('Cada evidencia, con el criterio, el ejercicio y el instrumento de tu programación, así: «(Evidencia: …)». En '
         'la motivación, primero el KPSI o el Q-sort, uno de los dos, y después el debate; el mural, al final, con los '
         'datos obtenidos.')
assert t.endswith(VIEJO), t
pon_texto(r, t.replace(VIEJO, 'Cada evidencia, corta, con el ejercicio y el código del criterio: «(Evidencia: decálogo, '
                              'LCL3.1.a)». En la motivación, primero el KPSI o el Q-sort, uno de los dos y solo al '
                              'principio, sin llamarlo evaluación inicial, y después el debate; al final, el mural con '
                              'los datos obtenidos. En la estructuración, más apoyo de la tutoría, no de profesorado '
                              'de fuera del aula.'))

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
