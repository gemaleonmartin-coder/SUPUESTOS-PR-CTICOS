# -*- coding: utf-8 -*-
"""Plantillas v24_30, sobre la v24_29: se adapta al párrafo 1 y 2 nuevos del
4.2.2 (tu hoja) todo lo que ya no casaba, como pediste:

- Reglas del epígrafe: la metodología principal, solo nombrada; los equipos y
  dos técnicas, solo nombradas; los demás agrupamientos con su ejemplo. Fuera
  el artículo 7.2.
- Cabecera de la caja del párrafo 2: sin «CON EL ARTÍCULO 7.2».
- Ejemplo del tema 1, con la redacción nueva y los datos de tu supuesto.
- Hueco 4: «Metodología principal». Hueco 5: «…: dos», sin «cada una explicada».
- Fuera la caja del artículo 7.2 (etiqueta y norma).
- Hueco 7, «Ejemplo de trabajo en parejas»: los ejemplos del antiguo hueco 8
  (aprendizaje entre iguales), sin los que no son en pareja.
- Hueco 8, «Ejemplo de trabajo en gran grupo»: la asamblea y la mesa de debate
  de tu programación (figura 22) y ejemplos de tus supuestos.
- Fuera los ejemplos de «qué hace cada equipo» (antiguo hueco 7).

Uso: python3 -I plantillas_v24_30_metodologia_adaptada.py ENTRADA.docx SALIDA.docx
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


def es_blanco(e):
    return e is not None and e.tag == qn('w:p') and texto(e) == ''


def pon_cabecera(caja, nuevo):
    rs = runs(parrafos(caja)[0])
    pon_texto(rs[0], nuevo)
    for r in rs[1:]:
        pon_texto(r, '')


def etiqueta(n, empieza):
    ps = [p for p in body.iterchildren(qn('w:p'))
          if runs(p) and texto(runs(p)[0]) == n + '  ' and texto(p)[len(n) + 2:].startswith(empieza)]
    return una(ps, n + ' ' + empieza)


def pon_runs(p, desde, textos):
    """Pone textos en los runs de p a partir de desde y vacía los siguientes."""
    rs = runs(p)[desde:]
    assert len(rs) >= len(textos)
    for r, t in zip(rs, textos):
        pon_texto(r, t)
    for r in rs[len(textos):]:
        pon_texto(r, '')


def vineta(p, txt, tema=None):
    """Párrafo de viñeta: «•», tabulador, texto y, si hay, « · Tema n» en gris."""
    rs = runs(p)
    assert texto(rs[0]) == '•'
    pon_texto(rs[2], txt)
    if tema is None:
        for r in rs[3:]:
            pon_texto(r, '')
    else:
        assert len(rs) == 4 and texto(rs[3]).startswith(' · Tema')
        pon_texto(rs[3], ' · ' + tema)


def siguiente(e):
    return e.getnext()


# ---------------------------------------------------------------- versión
p_ver = parrafo_que_empieza('Versión 24.29')
pon_texto(runs(p_ver)[0], 'Versión 24.30 · 15 de diciembre de 2026')
for r in runs(p_ver)[1:]:
    pon_texto(r, '')

# ---------------------------------------------------------------- 1. reglas del epígrafe
reglas = una([t for t in body.iterchildren(qn('w:tbl')) if texto(t).startswith('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN')
                and 'Epígrafe: 4.2.2. METODOLOGÍA' in texto(t)], 'reglas del 4.2.2')
ps = [p for p in parrafos(reglas) if texto(p).startswith('•')]
assert texto(ps[1]).startswith('•\tLa metodología principal, con su autor:') or texto(ps[1]).startswith('•La metodología principal, con su autor:'), texto(ps[1])
pon_runs(ps[1], 2, ['La metodología principal, solo nombrada.'])
assert 'Dentro del aprendizaje cooperativo' in texto(ps[2])
pon_runs(ps[2], 2, ['Los equipos heterogéneos con roles rotativos y dos técnicas cooperativas (Alonso et al., '
                    '2024), solo nombradas. Después, los otros agrupamientos, según la finalidad de cada '
                    'actividad: el individual, las parejas y el gran grupo, cada uno con su ejemplo en la '
                    'propuesta.'])

# ---------------------------------------------------------------- 2. cabecera del párrafo 2
caja2 = tabla_que_empieza('SIEMPRE · PÁRRAFO 2: METODOLOGÍA PRINCIPAL Y TÉCNICAS COOPERATIVAS, CON EL ARTÍCULO 7.2')
pon_cabecera(caja2, 'SIEMPRE · PÁRRAFO 2: METODOLOGÍA PRINCIPAL, TÉCNICAS COOPERATIVAS Y AGRUPAMIENTOS')

# ---------------------------------------------------------------- 3. ejemplo del tema 1
ej = siguiente(siguiente(caja2))
assert ej.tag == qn('w:tbl') and 'Con los datos de tu tema 1' in texto(ej)
pe = parrafos(ej)
assert texto(pe[2]).startswith('La propuesta responde') and texto(pe[3]).startswith('La metodología principal es')
pon_runs(pe[2], 0, [
    'La propuesta responde a los principios pedagógicos del artículo 6 del Decreto 101/2023, en especial tres '
    'principios fundamentales: para garantizar una educación inclusiva, se potencia el Diseño Universal para el '
    'Aprendizaje, recogido en su letra e), mediante adaptaciones en el tiempo de las actividades o apoyo del '
    'alumnado; así como acercar al alumnado al conocimiento del patrimonio natural y cultural de la comunidad '
    '(letra g), con los juegos populares de su folclore y buscar que desde las distintas áreas se favorezca la '
    'integración de las tecnologías de la información y la comunicación (letra c) a través de recursos como la '
    'proyección de fotografías antiguas y el Lector inmersivo.'])
pon_runs(pe[3], 0, [
    'El reto se aborda a través del aprendizaje-servicio. Para ello, el alumnado trabaja sobre todo en pequeños '
    'grupos, en equipos heterogéneos con roles rotativos, que ponen en marcha técnicas cooperativas (Alonso et '
    'al., 2024), como el 1-2-4 y el folio giratorio. Estos equipos se alternan con otros agrupamientos, el '
    'individual (cada estudiante entrevista a un abuelo o una abuela), parejas (los ensayos en pareja como '
    'monitores) y gran grupo (la gráfica de clase con los minutos de actividad física), según la finalidad de '
    'cada actividad.'])

# ---------------------------------------------------------------- 4. etiquetas de los huecos 4 y 5
e4 = etiqueta('4', 'Metodología principal: qué es, su autor y cómo se materializa')
pon_runs(e4, 1, ['Metodología', ' principal'])
e5 = etiqueta('5', 'Aprendizaje cooperativo y sus técnicas cooperativas (Alonso et al., 2024): dos, cada una explicada')
pon_runs(e5, 1, ['Aprendizaje', ' cooperativo y sus técnicas cooperativas (Alonso et al., 2024): dos'])

# ---------------------------------------------------------------- 5. fuera la caja del artículo 7.2
e72 = parrafo_que_empieza('El artículo 7.2 del Decreto 101/2023, literal, y cómo lo encadenaste')
t72 = siguiente(e72)
b72 = siguiente(t72)
assert t72.tag == qn('w:tbl') and texto(t72).startswith('PARA TODOS LOS BLOQUES') and 'Decreto 101/2023, artículo 7.2' in texto(t72)
assert es_blanco(b72) and es_blanco(e72.getprevious())
e6 = siguiente(b72)
assert texto(e6) == '6  Ejemplo de trabajo individual', texto(e6)
for x in (e72, t72, b72):
    body.remove(x)

# ---------------------------------------------------------------- 6. huecos 7 y 8
e7 = etiqueta('7', 'Ejemplo de trabajo cooperativo: qué hace cada equipo')
e8 = etiqueta('8', 'Ejemplo de aprendizaje entre iguales')
bloque7 = []                       # etiqueta 7 y sus cajas, hasta la etiqueta 8
x = e7
while x is not e8:
    bloque7.append(x)
    x = siguiente(x)
assert len(bloque7) == 7, len(bloque7)
fin8 = e8                          # última pieza del hueco 8: el blanco antes del párrafo 3
while not texto(siguiente(fin8)).startswith('SIEMPRE · PÁRRAFO 3'):
    fin8 = siguiente(fin8)
assert es_blanco(fin8)

# el antiguo 8 pasa a ser el 7, trabajo en parejas
pon_runs(e8, 0, ['7  ', 'Ejemplo', ' de ', 'trabajo', ' en parejas'])
t8 = [siguiente(e8)]
for _ in range(2):
    t8.append(siguiente(siguiente(t8[-1])))
assert [texto(parrafos(t)[0]) for t in t8] == ['PARA TODOS LOS BLOQUES', 'BLOQUE GENERAL · TEMAS 1 A 6',
                                               'BLOQUE DE LENGUA · TEMAS 14 A 19']
quita = [p for p in parrafos(t8[0]) if texto(p).endswith('preguntar a tres antes que al docente')]
assert len(quita) == 1
quita[0].getparent().remove(quita[0])
p6 = [p for p in parrafos(t8[1]) if 'quien verifica enseña a su equipo lo aprendido' in texto(p)]
assert len(p6) == 1
vineta(p6[0], 'la corrección por parejas del guion', 'Tema 6')
p18 = [p for p in parrafos(t8[2]) if 'quien termina antes ayuda a quien lo necesita' in texto(p)]
assert len(p18) == 1
vineta(p18[0], 'la lectura repetida en pareja, para la fluidez', 'Tema 18')

# el antiguo 7 pasa detrás, como hueco 8, trabajo en gran grupo
for y in reversed(bloque7):
    fin8.addnext(y)
pon_runs(e7, 0, ['8  ', 'Ejemplo de trabajo en gran grupo'])
c_todos, c_gen, c_len = bloque7[1], bloque7[3], bloque7[5]
assert texto(parrafos(c_todos)[0]) == 'PARA TODOS LOS BLOQUES'
assert texto(parrafos(c_gen)[0]) == 'BLOQUE GENERAL · TEMAS 1 A 6'
assert texto(parrafos(c_len)[0]) == 'BLOQUE DE LENGUA · TEMAS 14 A 19'

# para todos: la asamblea (1.ª opción) y la mesa de debate (comodín 1), de la figura 22
pt = parrafos(c_todos)
assert len(pt) == 2 and texto(pt[1]).startswith(' 1.ª OPCIÓN   cada equipo elabora una parte del producto final')
gris = copy.deepcopy([r for r in runs(p6[0]) if texto(r).startswith(' · Tema')][0])
pon_runs(pt[1], 1, ['  la asamblea, para compartir, debatir y celebrar.'])
r = copy.deepcopy(gris); pon_texto(r, ' · Tu programación, figura 22'); pt[1].append(r)
modelo_comodin = [p for p in parrafos(t8[0]) if texto(p).startswith(' COMODÍN 1 ')][0]
pc = copy.deepcopy(modelo_comodin)
pon_runs(pc, 1, ['  la mesa de debate.'])
r = copy.deepcopy(gris); pon_texto(r, ' · Tu programación, figura 22'); pc.append(r)
pt[1].addnext(pc)

# bloque general: tus supuestos
pg = [p for p in parrafos(c_gen) if texto(p).startswith('•')]
assert len(pg) == 3
for p, (t, tema) in zip(pg, [('la gráfica de clase con los minutos de actividad física', 'Tema 1'),
                             ('la partida a la oca y al juego cooperativo de «¿Quién ha ganado?»', 'Tema 2'),
                             ('el comentario del relato del avatar con la rutina «Veo, pienso, me pregunto»', 'Tema 6')]):
    vineta(p, t, tema)

# bloque de lengua: tus supuestos
pl = [p for p in parrafos(c_len) if texto(p).startswith('•')]
assert len(pl) == 5
for p, (t, tema) in zip(pl, [('la presentación de la biblioteca digital a las familias', 'Tema 14'),
                             ('el inventario de los objetos del mercadillo', 'Tema 15'),
                             ('el inventario de lecturas a partir de la frase de Pennac', 'Tema 16'),
                             ('el juicio de prueba con el otro grupo de quinto', 'Tema 17'),
                             ('la tertulia literaria dialógica', 'Tema 18')]):
    vineta(p, t, tema)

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
