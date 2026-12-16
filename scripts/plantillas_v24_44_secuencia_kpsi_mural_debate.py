# -*- coding: utf-8 -*-
"""Plantillas v24_44, sobre la v24_43: SOLO las fases de la secuencia didáctica (4.2.3):
- evaluación inicial fija: el KPSI de los objetivos y el Q-sort, que se repiten al final (tu
  programación: «al final, el mismo KPSI se repite para comparar»; «el KPSI se completa con un
  Q-sort»); su hueco deja de tener número y su etiqueta queda como consulta («El KPSI y el Q-sort»);
- el debate al principio: con el 1-2-4, el grupo debate hasta llegar a una conclusión común;
- al final, el grupo completa el mural del inicio con los datos obtenidos, debate en asamblea lo
  aprendido con la rutina «Antes pensaba… ahora pienso» y repite el KPSI y el Q-sort;
- los huecos 2 a 10 pasan a 1 a 9.

Uso: python3 -I plantillas_v24_44_secuencia_kpsi_mural_debate.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.43')
pon_texto(runs(p_ver)[0], 'Versión 24.44 · 16 de diciembre de 2026')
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
MAT = caja('SIEMPRE · PÁRRAFO 7: MATERIALES')
FINAL = caja('SIEMPRE · PÁRRAFO FINAL: EN CONJUNTO')
ps = parrafos(FASES)
mot, con = ps[1], ps[5]
assert texto(mot).startswith('Motivación y activación') and texto(con).startswith('Conclusión y difusión')
M = moldes_de(mot)
M['n'] = copy.deepcopy(run_de(mot, ' «'))
M['t'] = copy.deepcopy(runs(mot)[0])
assert M['n'].find(qn('w:rPr')) is None or M['n'].find(qn('w:rPr')).find(qn('w:b')) is None

# motivación: el debate del 1-2-4 hasta una conclusión común y el KPSI y el Q-sort
assert texto(mot) == ('Motivación y activación (sesiones 1 y 2). «[Nombre]»: [qué se hace]. Con un 1-2-4, el grupo '
                      'recoge en un mural lo que ya sabe (pauta 3.1 del Diseño Universal para el Aprendizaje, en '
                      'adelante DUA). Como evaluación inicial, [instrumento]1, que se repetirá al final. Se plantea '
                      'entonces el reto: «[título]».'), texto(mot)
rehace_parrafo(mot, [
    ('t', 'Motivación y activación (sesiones 1 y 2).'), ('n', ' «'), ('h', '[Nombre]'), ('n', '»: '),
    ('h', '[qué se hace]'), ('n', '. Con un 1-2-4, el grupo debate '), ('h', '[qué]'),
    ('n', ' hasta llegar a una conclusión común y recoge en un mural lo que ya sabe (pauta 3.1 del Diseño '
          'Universal para el Aprendizaje, en adelante DUA). Como evaluación inicial, cada estudiante completa un '
          'KPSI de los objetivos y un Q-sort sobre sus ideas, que se repetirán al final. Se plantea entonces el '
          'reto: «'), ('h', '[título]'), ('n', '».'),
], M)

# conclusión: el mural del inicio con los datos obtenidos, el debate en asamblea y el KPSI y el Q-sort
M['t'] = copy.deepcopy(runs(con)[0])
assert texto(con).endswith('Por último, el grupo reflexiona en asamblea con la rutina «Antes pensaba… ahora '
                           'pienso» y repite [la evaluación inicial] para comprobar su progreso.'), texto(con)
rehace_parrafo(con, [
    ('t', 'Conclusión y difusión (sesión 12).'), ('n', ' «'), ('h', '[Nombre]'), ('n', '»: '),
    ('h', '[producto ante el público]'), ('n', ' (DUA, pauta 7.2: un reto real y con público). '),
    ('h', '[El producto]'), ('n', ' es la evidencia final del criterio '), ('h', '[código]'),
    ('n', ', que se valora con la rúbrica analítica de Séneca. Por último, el grupo completa el mural del inicio '
          'con los datos obtenidos, debate en asamblea lo aprendido con la rutina «Antes pensaba… ahora pienso» '
          'y repite el KPSI y el Q-sort para comprobar su progreso.'),
], M)

# los números del texto: 2 a 10 pasan a 1 a 9
for caj in (FASES, MAT, FINAL):
    for p in parrafos(caj)[1:]:
        for r in runs(p):
            if es_numero(r):
                n = int(texto(r))
                assert 2 <= n <= 10, n
                pon_texto(r, str(n - 1))

# las etiquetas: la 1 queda como consulta, sin número; 2 a 10 pasan a 1 a 9
etqs = [x for x in els if x.tag == qn('w:p') and runs(x) and re.fullmatch(r'\d+  ', texto(runs(x)[0]))]
assert [texto(runs(x)[0]).strip() for x in etqs] == [str(n) for n in range(1, 11)], [texto(x)[:20] for x in etqs]
E1 = etqs[0]
assert texto(E1) == '1  Evaluación inicial, que se repite al final para comparar'
rs = runs(E1)
pon_texto(rs[0], '')
pon_texto(rs[1], 'El KPSI y el Q-sort')
pon_texto(rs[2], ', siempre al principio y al final: cómo son')
for x in etqs[1:]:
    r = runs(x)[0]
    pon_texto(r, str(int(texto(r).strip()) - 1) + '  ')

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
