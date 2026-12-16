# -*- coding: utf-8 -*-
"""Plantillas v24_51, sobre la v24_50: la secuencia didáctica (4.2.3).
- Motivación: primero el KPSI o el Q-sort (uno de los dos) y después el debate del 1-2-4, que se recoge en
  la pizarra digital o en un Padlet; el mural queda para el final, con los datos obtenidos.
- Exploración: los equipos exploran e investigan con libros, textos o recursos digitales; aquí van, como en
  los supuestos, la actividad complementaria (sale de la aplicación) y la actividad de las familias en casa
  (sale del párrafo 7, que queda en materiales y cultura andaluza, y su grupo de huecos sube con ella).
- El DUA, como «(DUA: principio de …, pauta …)», y las evidencias, como «(Evidencia: …)». Para usar la
  sigla, el 4.2.2 nombra el Diseño Universal para el Aprendizaje con «(en adelante, DUA)».
Se renumeran los huecos del 4.2.3 y se ajustan sus reglas.

Uso: python3 -I plantillas_v24_51_secuencia_kpsi_o_qsort_exploracion_formatos.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.50')
pon_texto(runs(p_ver)[0], 'Versión 24.51 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')


def en_run(p, viejo, nuevo):
    r = una([r for r in runs(p) if viejo in texto(r)], viejo[:40])
    t = texto(r)
    assert t.count(viejo) == 1, t
    pon_texto(r, t.replace(viejo, nuevo))


# ---------------------------------------------------------------- 4.2.2: la sigla DUA
p422 = una([p for p in body.iter(qn('w:p')) if texto(p).startswith('La propuesta responde a los principios pedagógicos')
            and '[ejemplo]' in texto(p)], '4.2.2')
en_run(p422, 'se potencia el Diseño Universal para el Aprendizaje, recogido en su letra e)',
       'se potencia el Diseño Universal para el Aprendizaje (en adelante, DUA), recogido en su letra e)')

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
MAT = caja('SIEMPRE · PÁRRAFO 7: MATERIALES, CULTURA ANDALUZA Y FAMILIAS')
REG = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
ps = parrafos(FASES)
mot, exp_, est, apl, con = ps[1:6]
assert [texto(p).split(' (')[0] for p in (mot, exp_, est, apl, con)] == [
    'Motivación y activación', 'Exploración', 'Estructuración', 'Aplicación', 'Conclusión y difusión']
M = moldes_de(exp_)
M['n'] = copy.deepcopy(run_de(mot, ' «'))
assert M['n'].find(qn('w:rPr')) is None or M['n'].find(qn('w:rPr')).find(qn('w:b')) is None


def fase(p, titulo, piezas):
    M['t'] = copy.deepcopy(runs(p)[0])
    assert texto(runs(p)[0]) == titulo, texto(runs(p)[0])
    rehace_parrafo(p, [('t', titulo), ('n', ' «'), ('h', '[Nombre]'), ('n', '»: ')] + piezas, M)


assert 'Como evaluación inicial, cada estudiante completa un KPSI de los objetivos y un Q-sort' in texto(mot)
fase(mot, 'Motivación y activación (sesiones 1 y 2).', [
    ('h', '[qué se hace]'), ('n', '. Como evaluación inicial, cada estudiante completa '),
    ('h', '[un KPSI de los objetivos o un Q-sort sobre sus ideas]'),
    ('n', ', que se repetirá al final. Después, con un 1-2-4, el grupo debate '), ('h', '[qué]'),
    ('n', ' hasta llegar a una conclusión común, que recoge en '), ('h', '[la pizarra digital o un Padlet]'),
    ('n', ' (DUA: principio de representación, pauta 3.1). Se plantea entonces el reto: «'), ('h', '[título]'),
    ('n', '».')])

assert 'Con los lápices al centro, cada equipo analiza [qué]. Como evidencia del criterio' in texto(exp_)
fase(exp_, 'Exploración (sesiones 3 a 5).', [
    ('h', '[qué se hace]'), ('n', '. Con los lápices al centro, cada equipo explora e investiga '), ('h', '[qué]'),
    ('n', ' en '), ('h', '[libros de la biblioteca, textos variados o recursos digitales, como vídeos o páginas web]'),
    ('n', ' (Evidencia: '), ('h', '[ejercicio]'), ('n', ', criterio '), ('h', '[código]'), ('k', '1'), ('n', ' de '),
    ('h', '[área]'), ('n', ', con '), ('h', '[instrumento]'),
    ('n', ' para retroalimentar). Con la actividad complementaria «'), ('h', '[nombre]'), ('n', '», '),
    ('h', '[salida o visita]'), ('n', ', el grupo obtiene lo que el aula no tiene: '), ('h', '[aportación]'),
    ('k', '2'), ('n', '. En casa, con la actividad «'), ('h', '[nombre]'), ('n', '»'), ('k', '3'),
    ('n', ', cada estudiante '), ('h', '[qué hace con su familia]'), ('n', '.')])

assert texto(est).endswith('[El ejercicio] es la evidencia del criterio [código], que se valora con [instrumento].')
assert '(DUA, pauta 8.2) y el apoyo del profesorado de Pedagogía Terapéutica dentro del aula.' in texto(est)
fase(est, 'Estructuración (sesiones 6 a 8).', [
    ('h', '[qué se hace]'),
    ('n', ', con una plantilla en tres niveles de ayuda (DUA: principio de compromiso, pauta 8.2) y el apoyo del '
          'profesorado de Pedagogía Terapéutica dentro del aula. Con un folio giratorio, los borradores pasan por '
          'los demás equipos, que los revisan (Evidencia: '), ('h', '[ejercicio]'), ('n', ', criterio '),
    ('h', '[código]'), ('n', ', con '), ('h', '[instrumento]'), ('n', ').')])

assert 'y la actividad complementaria «[nombre]», que aporta lo que el aula no tiene: [aportación]2.' in texto(apl)
fase(apl, 'Aplicación (sesiones 9 a 11).', [('h', '[qué se hace]'), ('n', '.')])

assert 'repite el KPSI y el Q-sort para comprobar su progreso.' in texto(con)
fase(con, 'Conclusión y difusión (sesión 12).', [
    ('h', '[producto ante el público]'), ('n', ' (Evidencia: '), ('h', '[el producto]'), ('n', ', criterio '),
    ('h', '[código]'),
    ('n', ', con la rúbrica analítica de Séneca), un reto real y con público (DUA: principio de compromiso, '
          'pauta 7.2). Por último, el grupo recoge en un mural los datos obtenidos, debate en asamblea lo '
          'aprendido con la rutina «Antes pensaba… ahora pienso» y repite '), ('h', '[el KPSI o el Q-sort]'),
    ('n', ' para comprobar su progreso.')])

# ---------------------------------------------------------------- párrafo 7: sin las familias
pt = parrafos(MAT)[0]
pon_texto(runs(pt)[0], 'SIEMPRE · PÁRRAFO 7: MATERIALES Y CULTURA ANDALUZA')
for r in runs(pt)[1:]:
    pon_texto(r, '')
p7 = parrafos(MAT)[1]
assert texto(p7).endswith('y cuenta con las familias, que participan desde casa con la actividad «[nombre]6», en la '
                          'que [qué hace cada estudiante].'), texto(p7)
rehace_parrafo(p7, [
    ('n', 'En las actividades se emplean materiales variados ('), ('h', '[manipulativos, impresos, del entorno]'),
    ('k', '4'), ('n', ') y recursos tecnológicos con finalidad didáctica, como '), ('h', '[herramienta]'), ('k', '5'),
    ('n', ' para '), ('h', '[función]'), ('n', ', y la información se presenta en distintos formatos ('),
    ('h', '[visual, oral, manipulativo]'),
    ('n', ') para atender a los diferentes ritmos y estilos. Además, la secuencia integra la cultura andaluza a '
          'través de '), ('h', '[elemento andaluz]'), ('k', '6'), ('n', '.'),
], moldes_de(p7))

# ---------------------------------------------------------------- huecos: las familias suben detrás de la actividad complementaria
def etq(n, empieza):
    return una([x for x in els if x.tag == qn('w:p') and texto(x).startswith(f'{n}  {empieza}')], f'{n} {empieza}')


E2 = etq(2, 'Actividad complementaria: lo que aporta')
E6 = etq(6, 'Cómo participan las familias')
DUA_E = una([x for x in els if x.tag == qn('w:p') and texto(x).startswith('El DUA fase a fase')], 'DUA fase a fase')
PF = caja('SIEMPRE · PÁRRAFO FINAL: EN CONJUNTO')
grupo = []
x = E6
while x is not PF:
    grupo.append(x)
    x = x.getnext()
assert texto(grupo[-1]) == '' and len(grupo) == 7, len(grupo)
hueco_antes = DUA_E.getprevious()
assert texto(hueco_antes) == '' and texto(hueco_antes.getprevious()) == ''
for g in grupo:
    hueco_antes.addprevious(g)
for viejo, nuevo, empieza in [(6, 3, 'Cómo participan las familias'), (3, 4, 'Materiales variados'),
                              (4, 5, 'Herramienta digital y para qué'), (5, 6, 'Elemento andaluz')]:
    e = etq(viejo, empieza)
    pon_texto(runs(e)[0], f'{nuevo}  ')

# la etiqueta del KPSI y el Q-sort
EK = una([x for x in els if x.tag == qn('w:p') and texto(x) == 'El KPSI y el Q-sort, siempre al principio y al final: '
          'cómo son'], 'KPSI')
rs = runs(EK)
assert texto(rs[1]) == 'El KPSI y el Q-sort'
pon_texto(rs[1], 'El KPSI o el Q-sort')
pon_texto(rs[2], ', uno de los dos, al principio y al final: cómo son')

# ---------------------------------------------------------------- reglas del 4.2.3
def regla(empieza):
    return una([q for q in parrafos(REG) if texto(q).startswith('•' + empieza)], empieza)


en_run(regla('Se abre con una mini introducción'),
       'Los materiales, la cultura andaluza y las familias van abajo, antes del párrafo final.',
       'Los materiales y la cultura andaluza van abajo, antes del párrafo final; la actividad complementaria y las '
       'familias, en la exploración, como en tus supuestos.')
en_run(regla('Cinco fases con nombre'),
       'Cada evidencia, con el criterio, el ejercicio y el instrumento de tu programación.',
       'Cada evidencia, con el criterio, el ejercicio y el instrumento de tu programación, así: «(Evidencia: …)». En '
       'la motivación, primero el KPSI o el Q-sort, uno de los dos, y después el debate; el mural, al final, con los '
       'datos obtenidos.')
q = regla('El DUA para todo el grupo')
assert texto(runs(q)[-1]).startswith('El DUA para todo el grupo va aquí, no en el 4.2.4: la 3.1, fija en la motivación')
pon_texto(runs(q)[-1], 'El DUA para todo el grupo va aquí, no en el 4.2.4, siempre así: «(DUA: principio …, pauta …)». '
          'La 3.1, del principio de representación, fija en la motivación; la 8.2 y la 7.2, del principio de '
          'compromiso, a lo largo del desarrollo. El nombre completo, con «(en adelante, DUA)», va antes, en el 4.2.2.')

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
