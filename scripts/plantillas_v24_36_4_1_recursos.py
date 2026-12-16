# -*- coding: utf-8 -*-
"""Plantillas v24_36, sobre la v24_35: SOLO el 4.1, con lo que pediste.

- Inicio: «La intervención se articula en dos niveles.» y la caja del decreto empieza «El primero
  es el de centro, en el que, de acuerdo con el Decreto 328/2010…».
- Fuera «tras analizar [los resultados de la evaluación inicial de octubre]» (y su hueco): la
  evaluación inicial ya sale en la contextualización; queda «Precisamente para avanzar en esa
  mejora, el equipo técnico… acordó…».
- Bloque nuevo, siempre: recursos materiales y digitales (cuadrante del reglamento de organización
  y funcionamiento, carro de portátiles, biblioteca, Google Classroom y Drive, herramienta),
  información a las familias y protección de datos, todo junto, como en tu programación.
- Por eso salen de su sitio los espacios (caja del equipo de ciclo), el cauce de información
  (caja de familias) y la protección de datos (bloque según el supuesto). Huecos renumerados.

Uso: python3 -I plantillas_v24_36_4_1_recursos.py ENTRADA.docx SALIDA.docx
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


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.35')
pon_texto(runs(p_ver)[0], 'Versión 24.36 · 16 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')


def moldes_de(p):
    rs = runs(p)
    return {'n': copy.deepcopy([r for r in rs if not es_numero(r) and not texto(r).startswith('[')][0]),
            'h': copy.deepcopy([r for r in rs if texto(r).startswith('[')][0]),
            'k': copy.deepcopy([r for r in rs if es_numero(r)][0])}


def tiene_fondo(r):
    rp = r.find(qn('w:rPr'))
    return rp is not None and rp.find(qn('w:shd')) is not None


def pon_cabecera(caja, nuevo):
    rs = runs(parrafos(caja)[0])
    pon_texto(rs[0], nuevo)
    for r in rs[1:]:
        pon_texto(r, '')


# ---------------------------------------------------------------- el tramo del 4.1
h41 = una([p for p in body.iterchildren(qn('w:p'))
           if texto(p) == '4.1. Intervención a nivel de centro: coordinación docente'], '4.1')
h42 = una([p for p in body.iterchildren(qn('w:p'))
           if texto(p) == '4.2. Intervención a nivel de aula: situación de aprendizaje'], '4.2')
els = []
e = h41.getnext()
while e is not h42:
    els.append(e)
    e = e.getnext()
assert len(els) == 138, len(els)


def caja(cabecera):
    return una([x for x in els if x.tag == qn('w:tbl') and texto(x).startswith(cabecera)], cabecera)


def etq(n, empieza):
    return una([x for x in els if x.tag == qn('w:p') and runs(x) and texto(runs(x)[0]) == n + '  '
                and texto(x)[len(n) + 2:].startswith(empieza)], n + ' ' + empieza)


REGLAS = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
A = caja('SIEMPRE · LOS DOS NIVELES')
B = caja('SIEMPRE · EL DECRETO Y EL PROYECTO EDUCATIVO')
NORMA = caja('PARA TODOS LOS BLOQUES NORMA')
C = caja('SIEMPRE · EL EQUIPO DE CICLO Y EL PRODUCTO FINAL')
D = caja('SIEMPRE · ORIENTACIÓN Y ESPECIALISTAS')
F = caja('SIEMPRE · FAMILIAS Y ENTORNO')
PE = caja('SEGÚN EL SUPUESTO · 1.º (EL MÁS FRECUENTE): LO QUE MARCA EL PROYECTO EDUCATIVO')
PD = caja('SEGÚN EL SUPUESTO · 2.º: PROTECCIÓN DE DATOS')
SC = caja('SEGÚN EL SUPUESTO · 3.º: SERVICIOS COMPLEMENTARIOS')
PI = caja('SEGÚN EL SUPUESTO · 4.º: PROYECTO INTERDISCIPLINAR')
CI = caja('CIERRE (SIEMPRE): PROYECTO DE GESTIÓN Y MEMORIA DE AUTOEVALUACIÓN')
E1 = etq('1', 'Lo que analiza el equipo técnico')
E2 = etq('2', 'Acuerdo del equipo técnico')
E3 = etq('3', 'Criterios pedagógicos: la actividad complementaria')
E4 = etq('4', 'El producto final que presentan')
E5 = etq('5', 'Espacios del centro')
E6 = etq('6', 'El plan o programa')
E7 = etq('7', 'Reunión con el equipo de orientación')
E8 = etq('8', 'Especialista o maestro')
E9 = etq('9', 'Cauce para informar')
E10 = etq('10', 'En qué participan')
E11 = etq('11', 'Con quién se colabora')
E12 = etq('12', 'Lo que marca el proyecto')
E13 = etq('13', 'Grabaciones o imágenes')
E14 = etq('14', 'Servicio complementario')
E15 = etq('15', 'Actividad o material')

orden_viejo = [REGLAS, A, B, NORMA, E1, E2, E3, C, E4, E5, E6, D, E7, E8, F, E9, E10, E11, PE, E12, PD, E13,
               SC, E14, PI, CI, E15]
pos = [els.index(x) for x in orden_viejo]
assert pos == sorted(pos) and pos[0] == 0, pos
grupo = {}
for a, (x, ini) in enumerate(zip(orden_viejo, pos)):
    fin = pos[a + 1] if a + 1 < len(pos) else len(els)
    grupo[id(x)] = els[ini:fin]
G = lambda x: grupo[id(x)]
BLANCO = G(REGLAS)[1]
assert BLANCO.tag == qn('w:p') and texto(BLANCO) == ''

T15 = una([x for x in G(E15) if x.tag == qn('w:tbl')], 't15')
p1 = parrafos(T15)[1]
M_N, M_S = copy.deepcopy(runs(p1)[1]), copy.deepcopy(runs(p1)[-1])
assert texto(M_S).startswith(' · Programación')
MOLDE_TABLA = copy.deepcopy(T15)
MOLDE_ETQ = copy.deepcopy(E15)


def opcion(p, texto_nuevo, fuente=None):
    for r in runs(p):
        if not tiene_fondo(r):
            p.remove(r)
    r = copy.deepcopy(M_N)
    pon_texto(r, texto_nuevo)
    p.append(r)
    if fuente:
        r = copy.deepcopy(M_S)
        pon_texto(r, ' · ' + fuente)
        p.append(r)


def pon_etiqueta(p, n, primera=None, resto=None):
    rs = runs(p)
    pon_texto(rs[0], n + '  ')
    if primera is not None:
        pon_texto(rs[1], primera)
        pon_texto(rs[2], resto)
        for r in rs[3:]:
            pon_texto(r, '')


def renumera_caja(cj, cambios):
    ks = [r for r in runs(parrafos(cj)[1]) if es_numero(r)]
    assert [texto(r) for r in ks] == [v for v, _ in cambios], [texto(r) for r in ks]
    for r, (_, nuevo) in zip(ks, cambios):
        pon_texto(r, nuevo)


# ---------------------------------------------------------------- reglas
pr = parrafos(REGLAS)
NUEVAS = {2: 'Se abre con «La intervención se articula en dos niveles.» y enlaza con el decreto: «El primero es '
             'el de centro, en el que, de acuerdo con…». Las líneas generales y los objetivos de mejora solo se '
             'citan, no se explican.',
          6: 'Recursos, información a las familias y protección de datos, siempre y en un mismo bloque; en el de '
             'familias, su participación y el entorno. Se dice «el alumnado», no «sus hijos e hijas».'}
VIEJAS = {2: 'Se abre solo con los dos niveles', 6: 'Familias: siempre, con la frase'}
for i, txt in NUEVAS.items():
    rs = runs(pr[i])
    assert texto(rs[0]) == '•' and texto(rs[2]).startswith(VIEJAS[i]), texto(pr[i])
    pon_texto(rs[2], txt)
    for r in rs[3:]:
        pon_texto(r, '')

# ---------------------------------------------------------------- caja A
pa = parrafos(A)[1]
assert texto(pa) == 'La intervención se articula en dos niveles: el de centro, de carácter organizativo, y el de aula.'
rehace_parrafo(pa, [('n', 'La intervención se articula en dos niveles.')], moldes_de(parrafos(B)[1]))

# ---------------------------------------------------------------- caja B
pb = parrafos(B)[1]
viejo = texto(pb)
i = viejo.index(' Precisamente para avanzar en esa mejora')
decreto = viejo[:i]
assert decreto.startswith('A nivel de centro, de acuerdo con el Decreto 328/2010, de 13 de julio') and \
    decreto.endswith('(artículo 21.3, letras a, b y c).')
resto = viejo[viejo.index(' y cada ciclo lo adapta'):]
rehace_parrafo(pb, [
    ('n', 'El primero es el de centro, en el que, d' + decreto[len('A nivel de centro, d'):] +
          ' Precisamente para avanzar en esa mejora, el equipo técnico de coordinación pedagógica acordó '
          'trabajar en todo el centro '),
    ('h', '[centro de interés]'), ('k', '1'),
    ('n', ' y cada ciclo lo adapta a su alumnado. A su vez, los criterios pedagógicos sirven de base para '
          'planificar el tiempo escolar y extraescolar y para asignar los agrupamientos, de ahí que el equipo de '
          'ciclo incluya en la programación didáctica una actividad complementaria, '),
    ('h', '[salida o visita]'), ('k', '2'),
    ('n', ', y que los equipos de trabajo se formen a partir del sociograma de cada grupo.'),
], moldes_de(pb))
assert resto.startswith(' y cada ciclo lo adapta a su alumnado. A su vez, los criterios pedagógicos')
assert texto(pb).endswith(resto[resto.index(', y que los equipos'):])

# ---------------------------------------------------------------- caja C: sin los espacios
pc = parrafos(C)[1]
assert 'Para elaborarlo, se reservan' in texto(pc)
rehace_parrafo(pc, [
    ('n', 'En el equipo de ciclo se acuerdan el producto final común, el reparto de las sesiones entre áreas y '
          'una rúbrica compartida, de modo que ambos grupos presentan '),
    ('h', '[producto final]'), ('k', '3'),
    ('n', '. A su elaboración contribuye, además, la coordinación de '),
    ('h', '[plan o programa]'), ('k', '4'),
    ('n', ', que '), ('h', '[qué aporta al producto]'), ('n', '.'),
], moldes_de(pc))

# ---------------------------------------------------------------- caja D: números
renumera_caja(D, [('7', '5'), ('8', '6')])

# ---------------------------------------------------------------- bloque nuevo: recursos, familias y datos
R = copy.deepcopy(C)
pon_cabecera(R, 'SIEMPRE · RECURSOS, INFORMACIÓN A LAS FAMILIAS Y PROTECCIÓN DE DATOS')
ppd = parrafos(PD)[1]
v = texto(ppd)
ley = v[v.index('conforme a ') + len('conforme a '):v.index(', al ser el alumnado')]
assert ley.startswith('la Ley Orgánica 3/2018, de 5 de diciembre') and ley.endswith('derechos digitales')
pr_ = parrafos(R)[1]
rehace_parrafo(pr_, [
    ('n', 'Los recursos materiales y digitales se organizan según el cuadrante de uso compartido del reglamento de '
          'organización y funcionamiento, de modo que el grupo utilizará el carro de 25 portátiles del tercer '
          'ciclo los martes y jueves de 10:00 a 11:00 y acudirá a '),
    ('h', '[la biblioteca escolar los viernes]'), ('k', '7'),
    ('n', ', días en los que la secuencia didáctica sitúa las actividades que los necesitan. Los trabajos se '
          'alojarán en Google Classroom y Drive, con licencia de la Consejería, y se elaborarán con '),
    ('h', '[herramienta digital]'), ('k', '8'),
    ('n', '. Las familias, por su parte, son informadas mediante '),
    ('h', '[cauce]'), ('k', '9'),
    ('n', ', y por iPasen se recaba su autorización antes de difundir '),
    ('h', '[grabaciones o imágenes del alumnado]'), ('k', '10'),
    ('n', ', conforme a ' + ley + ', al ser el alumnado menor de catorce años.'),
], moldes_de(parrafos(C)[1]))

# ---------------------------------------------------------------- familias: la participación y el entorno
pf = parrafos(F)[1]
assert texto(pf) == ('Las familias son informadas mediante [cauce]9 y participan en [actividad]10; con el '
                     'entorno, se colabora con [entidad]11 para [función].')
rehace_parrafo(pf, [
    ('n', 'Más allá de la información, las familias participan en '), ('h', '[actividad]'), ('k', '11'),
    ('n', '; con el entorno, se colabora con '), ('h', '[entidad]'), ('k', '12'),
    ('n', ' para '), ('h', '[función]'), ('n', '.'),
], moldes_de(pf))

# ---------------------------------------------------------------- según el supuesto
renumera_caja(PE, [('12', '13')])
pon_cabecera(SC, 'SEGÚN EL SUPUESTO · 2.º: SERVICIOS COMPLEMENTARIOS')
pon_cabecera(PI, 'SEGÚN EL SUPUESTO · 3.º: PROYECTO INTERDISCIPLINAR')

# ---------------------------------------------------------------- etiquetas renumeradas
for et, n in ((E2, '1'), (E3, '2'), (E4, '3'), (E6, '4'), (E7, '5'), (E8, '6'), (E5, '7'), (E9, '9'),
              (E13, '10'), (E10, '11'), (E11, '12'), (E12, '13')):
    pon_etiqueta(et, n)

# espacios: fuera el carro, que ya va fijo en la frase
T5 = una([x for x in G(E5) if x.tag == qn('w:tbl') and texto(x).startswith('PARA TODOS')], 't5')
q = parrafos(T5)
assert texto(q[7]).startswith('•carro de portátiles, que reserva la coordinación')
assert texto(q[21]).strip().startswith('COMODÍN 4 ◆   la persona coordinadora del Plan de Actuación Digital reserva '
                                       'el carro de 25 portátiles')
for p in (q[7], q[21]):
    p.getparent().remove(p)

# ---------------------------------------------------------------- hueco 8 (nuevo): herramienta digital
H8_ETQ = copy.deepcopy(MOLDE_ETQ)
pon_etiqueta(H8_ETQ, '8', 'Herramienta', ' digital con la que se elaboran los trabajos')
H8_TAB = copy.deepcopy(MOLDE_TABLA)
q = parrafos(H8_TAB)
opcion(q[1], '  Canva.', 'Programación')
opcion(q[2], '  Book Creator, Scratch o micro:bit, según el producto.', 'Programación')

# ---------------------------------------------------------------- nuevo orden
nuevo = (G(REGLAS) + G(A) + G(B) + G(NORMA)
         + G(E2) + G(E3)
         + G(C) + G(E4) + G(E6)
         + G(D) + G(E7) + G(E8)
         + [R, copy.deepcopy(BLANCO)] + G(E5) + [H8_ETQ, H8_TAB, copy.deepcopy(BLANCO)] + G(E9) + G(E13)
         + G(F) + G(E10) + G(E11)
         + G(PE) + G(E12) + G(SC) + G(E14) + G(PI)
         + G(CI) + G(E15))
fuera = G(E1) + G(PD)
viejos = [x for x in nuevo if any(x is y for y in els)]
assert len(viejos) + len(fuera) == len(els), (len(viejos), len(fuera), len(els))
for x in els:
    x.getparent().remove(x)
ancla = h41
for x in nuevo:
    ancla.addnext(x)
    ancla = x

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
