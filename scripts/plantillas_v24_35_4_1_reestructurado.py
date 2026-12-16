# -*- coding: utf-8 -*-
"""Plantillas v24_35, sobre la v24_34: SOLO el 4.1, con lo que pediste.

- «Los dos niveles»: solo la frase de los dos niveles (fuera la necesidad y la repetición de
  líneas generales y objetivos de mejora).
- «El decreto y el proyecto educativo»: el equipo técnico, tras analizar la evaluación inicial
  de octubre, acordó trabajar en todo el centro [centro de interés] y cada ciclo lo adapta; los
  criterios pedagógicos, nombrados una sola vez, con dos ejemplos del artículo 21.3.c (2.º tiempo
  escolar y extraescolar: la actividad complementaria; 3.º agrupamientos: el sociograma).
- Nueva caja «El equipo de ciclo y el producto final»: producto común, reparto de sesiones,
  rúbrica compartida, «de modo que ambos grupos presentan…», espacios y el plan o programa que
  contribuye al producto.
- «Orientación y especialistas»: orientación, Pedagogía Terapéutica, Audición y Lenguaje y, como
  tutora, el acuerdo con el especialista de otra área para su aportación al producto final.
- Familias: siempre. Protección de datos: con el producto o la actividad que la motiva.
- Cierre: proyecto de gestión (presupuesto anual) y memoria de autoevaluación con contenido.
- Fuera la caja de criterios pedagógicos y sus huecos de recurso digital y cultura andaluza
  (ya están en el 4.2.3, párrafo 1). Huecos y bloques «según el supuesto» renumerados.

Uso: python3 -I plantillas_v24_35_4_1_reestructurado.py ENTRADA.docx SALIDA.docx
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
p_ver = parrafo_que_empieza('Versión 24.34')
pon_texto(runs(p_ver)[0], 'Versión 24.35 · 16 de diciembre de 2026')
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
assert len(els) == 156, len(els)


def caja(cabecera):
    return una([x for x in els if x.tag == qn('w:tbl') and texto(x).startswith(cabecera)], cabecera)


def etq(n, empieza):
    return una([x for x in els if x.tag == qn('w:p') and runs(x) and texto(runs(x)[0]) == n + '  '
                and texto(x)[len(n) + 2:].startswith(empieza)], n + ' ' + empieza)


REGLAS = caja('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
A = caja('SIEMPRE · LOS DOS NIVELES Y LA NECESIDAD')
B = caja('SIEMPRE · EL DECRETO Y EL PROYECTO EDUCATIVO')
NORMA = caja('PARA TODOS LOS BLOQUES NORMA')
D = caja('SIEMPRE · ORIENTACIÓN Y ESPECIALISTAS')
CP = caja('SIEMPRE · LOS CRITERIOS PEDAGÓGICOS')
F = caja('SEGÚN EL SUPUESTO · 1.º (EL MÁS FRECUENTE): FAMILIAS Y ENTORNO')
PP = caja('SEGÚN EL SUPUESTO · 2.º: PLANES Y PROGRAMAS')
ES = caja('SEGÚN EL SUPUESTO · 3.º: ESPECIALISTAS DEL EQUIPO DOCENTE')
PE = caja('SEGÚN EL SUPUESTO · 4.º: LO QUE MARCA EL PROYECTO EDUCATIVO')
PD = caja('SEGÚN EL SUPUESTO · 5.º: PROTECCIÓN DE DATOS')
SC = caja('SEGÚN EL SUPUESTO · 6.º: SERVICIOS COMPLEMENTARIOS')
PI = caja('SEGÚN EL SUPUESTO · 7.º: PROYECTO INTERDISCIPLINAR')
CI = caja('CIERRE (SIEMPRE)')
E2 = etq('2', 'Acuerdo del equipo técnico')
E3 = etq('3', 'Lo que concreta el equipo de ciclo')
E4 = etq('4', 'Reunión con el equipo de orientación')
E5 = etq('5', 'Espacios del centro')
E6 = etq('6', 'Uso 1 de los criterios pedagógicos')
E7 = etq('7', 'Uso 2 de los criterios pedagógicos')
E8 = etq('8', 'Uso 3 de los criterios pedagógicos')
E9 = etq('9', 'Cauce para informar')
E10 = etq('10', 'En qué participan')
E11 = etq('11', 'Con quién se colabora')
E12 = etq('12', 'La coordinación de un plan')
E13 = etq('13', 'Aportación de los especialistas')
E14 = etq('14', 'Lo que marca el proyecto')
E15 = etq('15', 'Grabaciones o imágenes')
E16 = etq('16', 'Servicio complementario')

orden_viejo = [REGLAS, A, B, NORMA, E2, E3, D, E4, CP, E5, E6, E7, E8, F, E9, E10, E11, PP, E12, ES, E13,
               PE, E14, PD, E15, SC, E16, PI, CI]
pos = [els.index(x) for x in orden_viejo]
assert pos == sorted(pos) and pos[0] == 0, pos
grupo = {}
for a, (x, ini) in enumerate(zip(orden_viejo, pos)):
    fin = pos[a + 1] if a + 1 < len(pos) else len(els)
    grupo[id(x)] = els[ini:fin]
G = lambda x: grupo[id(x)]
assert [texto(x) for x in G(CI)[1:]][1].startswith('PARA TODOS LOS BLOQUES COMODÍN 1')
BLANCO = G(REGLAS)[1]
assert BLANCO.tag == qn('w:p') and texto(BLANCO) == ''

# moldes de las opciones
T2 = una([x for x in G(E2) if x.tag == qn('w:tbl') and texto(x).startswith('PARA TODOS LOS BLOQUES')], 't2')
p1 = parrafos(T2)[1]
M_N, M_H, M_S = (copy.deepcopy(runs(p1)[1]), copy.deepcopy(runs(p1)[2]), copy.deepcopy(runs(p1)[-1]))
assert texto(M_H) == '[centro de interés]' and texto(M_S).startswith(' · Tu libreta')
MOLDE_TABLA = copy.deepcopy(T2)
MOLDE_ETQ = copy.deepcopy(E2)


def opcion(p, piezas, fuente=None):
    """Deja la etiqueta (1.ª OPCIÓN, COMODÍN…) y pone el texto nuevo."""
    for r in runs(p):
        if not tiene_fondo(r):
            p.remove(r)
    for tipo, txt in piezas:
        r = copy.deepcopy(M_N if tipo == 'n' else M_H)
        pon_texto(r, txt)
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


def renombra_comodin(p, nuevo):
    r = [r for r in runs(p) if tiene_fondo(r) and texto(r).strip()][0]
    assert texto(r).strip().startswith('COMODÍN'), texto(r)
    pon_texto(r, nuevo)


def tabla_de(et, empieza='PARA TODOS LOS BLOQUES'):
    return una([x for x in G(et) if x.tag == qn('w:tbl') and texto(x).startswith(empieza)], empieza)


# ---------------------------------------------------------------- reglas
pr = parrafos(REGLAS)
assert texto(pr[2]).startswith('•\tSe abre con los dos niveles') or texto(pr[2]).startswith('•Se abre')
NUEVAS = {2: 'Se abre solo con los dos niveles («La intervención se articula en dos niveles…»). Las líneas '
             'generales y los objetivos de mejora no se explican: se citan una vez, con el decreto.',
          5: 'Los criterios pedagógicos (artículo 21.3.c) se nombran una sola vez, en el párrafo del decreto, '
             'con sus dos ejemplos: la actividad complementaria y los equipos formados a partir del sociograma.',
          6: 'Familias: siempre, con la frase de la plantilla. Se dice «el alumnado», no «sus hijos e hijas».',
          8: 'Se cierra siempre con el proyecto de gestión y la memoria de autoevaluación.'}
VIEJAS = {2: 'Se abre con los dos niveles', 5: 'La frase de los criterios pedagógicos',
          6: 'Familias: solo la frase', 8: 'Se cierra siempre con la memoria'}
for i, txt in NUEVAS.items():
    rs = runs(pr[i])
    assert texto(rs[0]) == '•' and texto(rs[2]).startswith(VIEJAS[i]), texto(pr[i])
    pon_texto(rs[2], txt)
    for r in rs[3:]:
        pon_texto(r, '')

# ---------------------------------------------------------------- caja A: solo los dos niveles
pon_cabecera(A, 'SIEMPRE · LOS DOS NIVELES')
pa = parrafos(A)[1]
rehace_parrafo(pa, [('n', 'La intervención se articula en dos niveles: el de centro, de carácter organizativo, '
                          'y el de aula.')], moldes_de(pa))

# ---------------------------------------------------------------- caja C (nueva), copia de B antes de tocarla
C = copy.deepcopy(B)

# ---------------------------------------------------------------- caja B: decreto, equipo técnico y criterios
pb = parrafos(B)[1]
viejo = texto(pb)
i = viejo.index(' Conforme a ellos, el equipo técnico')
decreto = viejo[:i]
assert decreto.startswith('De acuerdo con el Decreto 328/2010, de 13 de julio') and \
    decreto.endswith('(artículo 21.3, letras a, b y c).')
rehace_parrafo(pb, [
    ('n', 'A nivel de centro, d' + decreto[1:] + ' Precisamente para avanzar en esa mejora, el equipo técnico de '
          'coordinación pedagógica, tras analizar '),
    ('h', '[los resultados de la evaluación inicial de octubre]'), ('k', '1'),
    ('n', ', acordó trabajar en todo el centro '),
    ('h', '[centro de interés]'), ('k', '2'),
    ('n', ' y cada ciclo lo adapta a su alumnado. A su vez, los criterios pedagógicos sirven de base para '
          'planificar el tiempo escolar y extraescolar y para asignar los agrupamientos, de ahí que el equipo de '
          'ciclo incluya en la programación didáctica una actividad complementaria, '),
    ('h', '[salida o visita]'), ('k', '3'),
    ('n', ', y que los equipos de trabajo se formen a partir del sociograma de cada grupo.'),
], moldes_de(pb))

# ---------------------------------------------------------------- caja C: equipo de ciclo y producto final
pon_cabecera(C, 'SIEMPRE · EL EQUIPO DE CICLO Y EL PRODUCTO FINAL')
pc = parrafos(C)[1]
rehace_parrafo(pc, [
    ('n', 'En el equipo de ciclo se acuerdan el producto final común, el reparto de las sesiones entre áreas y '
          'una rúbrica compartida, de modo que ambos grupos presentan '),
    ('h', '[producto final]'), ('k', '4'),
    ('n', '. Para elaborarlo, se reservan '),
    ('h', '[espacios del centro y del entorno]'), ('k', '5'),
    ('n', ' conforme al reglamento de organización y funcionamiento. A él contribuye también la coordinación de '),
    ('h', '[plan o programa]'), ('k', '6'),
    ('n', ', que '), ('h', '[qué aporta al producto]'), ('n', '.'),
], moldes_de(pc))

# ---------------------------------------------------------------- caja D: orientación y especialistas
pd = parrafos(D)[1]
assert texto(pd).startswith('Antes del inicio, la tutoría se reúne con el equipo de orientación')
rehace_parrafo(pd, [
    ('n', 'Antes del inicio, como tutora, me reúno con el equipo de orientación y con el profesorado de '
          'Pedagogía Terapéutica y de Audición y Lenguaje para '),
    ('h', '[ajustar las medidas de …]'), ('k', '7'),
    ('n', '. Acordamos que este profesorado intervenga dentro del aula en '),
    ('h', '[sesiones]'),
    ('n', ' y fijamos un seguimiento '),
    ('h', '[periodicidad]'),
    ('n', ', con indicadores para valorar al cierre si las medidas han servido. Del mismo modo, en la reunión '
          'del equipo docente acuerdo con '),
    ('h', '[especialista o maestro de otra área]'), ('k', '8'),
    ('n', ' su aportación al producto final.'),
], moldes_de(pd))

# ---------------------------------------------------------------- familias: siempre
pon_cabecera(F, 'SIEMPRE · FAMILIAS Y ENTORNO')

# ---------------------------------------------------------------- según el supuesto, renumerados
pon_cabecera(PE, 'SEGÚN EL SUPUESTO · 1.º (EL MÁS FRECUENTE): LO QUE MARCA EL PROYECTO EDUCATIVO')
pon_cabecera(PD, 'SEGÚN EL SUPUESTO · 2.º: PROTECCIÓN DE DATOS')
pon_cabecera(SC, 'SEGÚN EL SUPUESTO · 3.º: SERVICIOS COMPLEMENTARIOS')
pon_cabecera(PI, 'SEGÚN EL SUPUESTO · 4.º: PROYECTO INTERDISCIPLINAR')
for cj, viejo_n, nuevo_n in ((PE, '14', '12'), (SC, '16', '14')):
    k = una([r for r in runs(parrafos(cj)[1]) if es_numero(r)], viejo_n)
    assert texto(k) == viejo_n
    pon_texto(k, nuevo_n)

ppd = parrafos(PD)[1]
viejo = texto(ppd)
ley = viejo[len('Conforme a '):viejo.index(', al ser el alumnado')]
assert ley.startswith('la Ley Orgánica 3/2018, de 5 de diciembre') and ley.endswith('derechos digitales')
rehace_parrafo(ppd, [
    ('n', 'Dado que '), ('h', '[el producto final o la actividad]'), ('n', ' incluye '),
    ('h', '[grabaciones o imágenes del alumnado]'), ('k', '13'),
    ('n', ', se recaba por '), ('h', '[iPasen]'),
    ('n', ' la autorización de las familias antes de difundirlas, conforme a ' + ley +
          ', al ser el alumnado menor de catorce años.'),
], moldes_de(ppd))

# ---------------------------------------------------------------- cierre
pon_cabecera(CI, 'CIERRE (SIEMPRE): PROYECTO DE GESTIÓN Y MEMORIA DE AUTOEVALUACIÓN')
pci = parrafos(CI)[1]
assert texto(pci) == 'Las conclusiones se trasladarán a la memoria de autoevaluación.'
mol = moldes_de(parrafos(PE)[1])
rehace_parrafo(pci, [
    ('n', 'En virtud del proyecto de gestión, se tendrá en cuenta el presupuesto anual en el desarrollo de '
          'determinadas actividades que precisen de una pequeña partida económica, entre ellas '),
    ('h', '[actividad o material]'), ('k', '15'),
    ('n', '. Al cierre, el equipo de ciclo valora la propuesta con los indicadores acordados y traslada sus '
          'conclusiones a la memoria de autoevaluación en forma de logros, dificultades y propuestas de mejora, '
          'con lo que culmina el ciclo de mejora que abrió el equipo técnico de coordinación pedagógica.'),
], mol)
TCI = una([x for x in G(CI) if x.tag == qn('w:tbl') and texto(x).startswith('PARA TODOS')], 'tci')
pp = parrafos(TCI)
assert texto(pp[2]).strip().startswith('COMODÍN 2 ◆   Proyecto de gestión')
pp[2].getparent().remove(pp[2])
opcion(pp[1], [('n', '  Las reuniones de ciclo y de equipo docente se celebran '),
               ('h', '[los lunes por la tarde, de forma telemática, salvo las sesiones de evaluación]'),
               ('n', '.')], 'Tu libreta definitiva')

# ---------------------------------------------------------------- hueco 1 (nuevo): lo que analiza el equipo técnico
H1_ETQ = copy.deepcopy(MOLDE_ETQ)
pon_etiqueta(H1_ETQ, '1', 'Lo', ' que analiza el equipo técnico de coordinación pedagógica')
H1_TAB = copy.deepcopy(MOLDE_TABLA)
q = parrafos(H1_TAB)
opcion(q[1], [('n', '  los resultados de la evaluación inicial de octubre.')], 'Tu libreta definitiva')
opcion(q[2], [('n', '  la memoria de autoevaluación y sus propuestas de mejora.')],
       'Decreto 328/2010, artículo 26.4')
opcion(q[3], [('n', '  la evaluación de diagnóstico de cuarto, que señala como debilidades la comprensión '
                    'inferencial y la resolución de problemas.')], 'Programación')

# ---------------------------------------------------------------- hueco 2: el centro de interés
q = parrafos(T2)
opcion(q[1], [('n', '  '), ('h', '[centro de interés]'), ('n', ' en torno a '), ('h', '[efeméride]'), ('n', '.')],
       'Tu libreta: el ahorro de agua, en torno al Día del Medio Ambiente')
for p, viejo, nuevo in ((q[2], '  acordó organizar una semana', '  una semana'),
                        (q[3], '  acordó celebrar la efeméride con todo el centro, con', '  la efeméride, con')):
    r = runs(p)[1]
    assert texto(r).startswith(viejo), texto(r)
    pon_texto(r, texto(r).replace(viejo, nuevo, 1))
for empieza in ('BLOQUE DE LENGUA', 'BLOQUE DE MATEMÁTICAS'):
    r = runs(parrafos(tabla_de(E2, empieza))[1])[1]
    assert texto(r).startswith('  acordó incorporar un itinerario común'), texto(r)
    pon_texto(r, texto(r).replace('  acordó incorporar un', '  un', 1))

# ---------------------------------------------------------------- hueco 3 (era el 6): la actividad complementaria
pon_etiqueta(E6, '3', 'Criterios', ' pedagógicos: la actividad complementaria (planificación del tiempo '
                                   'escolar y extraescolar)')
p = parrafos(tabla_de(E6))[1]
assert texto(p).strip().startswith('1.ª OPCIÓN   Visita a la biblioteca municipal')
opcion(p, [('n', '  la visita a la biblioteca municipal, con autorización de las familias por iPasen.')])

# ---------------------------------------------------------------- hueco 4 (era el 3): el producto final
pon_etiqueta(E3, '4', 'El', ' producto final que presentan ambos grupos y otros acuerdos del equipo de ciclo')
q = parrafos(tabla_de(E3))
assert texto(q[2]).strip().startswith('COMODÍN 1   la misma situación en las dos líneas')
opcion(q[1], [('n', '  juntos la campaña en la sala de usos múltiples.')], 'Tu libreta definitiva')
q[2].getparent().remove(q[2])
renombra_comodin(q[3], ' COMODÍN 1 ')
renombra_comodin(q[4], ' COMODÍN 2 ◆ ')
renombra_comodin(q[5], ' COMODÍN 3 ◆ ')

# ---------------------------------------------------------------- hueco 5 (espacios): mismo número
pon_etiqueta(E5, '5')

# ---------------------------------------------------------------- hueco 6 (era el 12): plan o programa
pon_etiqueta(E12, '6', 'El', ' plan o programa que contribuye al producto y qué aporta su coordinación (los '
                             'programas, con su área, están en la tabla del apartado 2)')

# ---------------------------------------------------------------- hueco 7 (era el 4): reunión con orientación
pon_etiqueta(E4, '7')
q = parrafos(tabla_de(E4))
assert texto(q[22]).strip().startswith('COMODÍN 5 ◆   Los equipos se forman de manera heterogénea')
q[22].getparent().remove(q[22])

# ---------------------------------------------------------------- hueco 8 (era el 13): especialista de otra área
pon_etiqueta(E13, '8', 'Especialista', ' o maestro de otra área y su aportación al producto final')
p = parrafos(tabla_de(E13))[1]
r = runs(p)[1]
assert texto(r).startswith('  con la especialista de Música'), texto(r)
pon_texto(r, texto(r).replace('  con la especialista', '  la especialista', 1))

# ---------------------------------------------------------------- huecos 12, 13 y 14 (eran 14, 15 y 16)
pon_etiqueta(E14, '12')
pon_etiqueta(E15, '13')
pon_etiqueta(E16, '14')

# ---------------------------------------------------------------- hueco 15 (nuevo): proyecto de gestión
H15_ETQ = copy.deepcopy(MOLDE_ETQ)
pon_etiqueta(H15_ETQ, '15', 'Actividad', ' o material que precisa una pequeña partida económica')
H15_TAB = copy.deepcopy(MOLDE_TABLA)
q = parrafos(H15_TAB)
opcion(q[1], [('n', '  los materiales del producto final.')], 'Programación')
opcion(q[2], [('n', '  el transporte de la actividad complementaria.')],
       'Tu libreta: pequeña partida para materiales o transporte')
q[3].getparent().remove(q[3])

# ---------------------------------------------------------------- nuevo orden
nuevo = (G(REGLAS) + G(A) + G(B) + G(NORMA)
         + [H1_ETQ, H1_TAB, copy.deepcopy(BLANCO)]
         + G(E2) + G(E6)
         + [C, copy.deepcopy(BLANCO)]
         + G(E3) + G(E5) + G(E12)
         + G(D) + G(E4) + G(E13)
         + G(F) + G(E9) + G(E10) + G(E11)
         + G(PE) + G(E14) + G(PD) + G(E15) + G(SC) + G(E16) + G(PI)
         + G(CI) + [H15_ETQ, H15_TAB, copy.deepcopy(BLANCO)])
fuera = G(CP) + G(E7) + G(E8) + G(PP) + G(ES)
assert len(set(map(id, nuevo)) & set(map(id, fuera))) == 0
assert set(map(id, els)) == (set(map(id, nuevo)) | set(map(id, fuera))) - {id(x) for x in
                                                                          (H1_ETQ, H1_TAB, C, H15_ETQ, H15_TAB)} \
    - {id(x) for x in nuevo if x.tag == qn('w:p') and texto(x) == '' and x not in els}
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
