# -*- coding: utf-8 -*-
"""Plantillas v24_10: el apartado 4.2.1 (concreción curricular), encadenado
como en el tema 2, sobre la v24_9.

Solo cambia el 4.2.1:
  - La plantilla del párrafo 1 enlaza los elementos: la competencia
    específica se desarrolla con sus saberes y se evalúa con su criterio; el
    anexo II de la Orden de 30 de mayo de 2023 la conecta con sus
    descriptores, y el anexo III vincula uno de ellos con el objetivo.
  - Los ejemplos de tus supuestos, encadenados del mismo modo.
  - La segunda área: qué competencia específica es y su criterio de quinto,
    parafraseado, con el descriptor que la une al mismo objetivo.

Fuentes de los vínculos: anexo II de la Orden (descriptores de cada
competencia), anexo III (figura 8 de tu programación, objetivos y
descriptores) y tu tabla de elementos curriculares.

Uso: python3 -I plantillas_v24_10_concrecion.py ENTRADA.docx SALIDA.docx
"""
import copy
import os
import re
import subprocess
import sys
import tempfile

import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def cabecera(tbl):
    return texto(tbl.find(qn('w:tr'))).strip()


def una(lista, que):
    assert len(lista) == 1, (que, len(lista))
    return lista[0]


def tabla(cab, frase):
    return una([t for t in body.iter(qn('w:tbl'))
                if cabecera(t).startswith(cab) and frase in texto(t)], cab + ' / ' + frase)


def parrafo_cuerpo(empieza):
    return una([p for p in body.iterchildren(qn('w:p')) if texto(p).startswith(empieza)], empieza)


def celda(tbl):
    return tbl.findall(qn('w:tr'))[1].find(qn('w:tc'))


def parrafos(tc):
    return tc.findall(qn('w:p'))


def sub(padre, tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn('w:' + k), v)
    padre.append(e)
    return e


ESTILOS = {
    'n': {},
    'h': dict(b=True, color='B45309'),   # hueco
    'num': dict(b=True, color='D97706'),  # número del hueco
    'g': dict(i=True, color='666666'),   # fuente, en gris
}


def run(txt, tipo='n'):
    e = ESTILOS[tipo]
    r = OxmlElement('w:r')
    rp = sub(r, 'w:rPr')
    if e.get('b'):
        sub(rp, 'w:b')
    if e.get('i'):
        sub(rp, 'w:i')
    if e.get('color'):
        sub(rp, 'w:color', val=e['color'])
    sub(rp, 'w:lang', val='es-ES')
    t = sub(r, 'w:t')
    t.text = txt
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return r


def runs_de(p):
    return p.findall(qn('w:r'))


def vacia_desde(p, r_ref):
    """Quita todo lo que va detrás del run r_ref (runs y marcas de corrección)."""
    hijos = list(p)
    for e in hijos[hijos.index(r_ref) + 1:]:
        p.remove(e)


def run_con(p, txt):
    return una([r for r in runs_de(p) if texto(r) == txt], txt)


def pon(p, piezas):
    for txt, tipo in piezas:
        p.append(run(txt, tipo))


def h(txt):
    return (txt, 'h')


def n(txt):
    return (txt, 'n')


def num(txt):
    return (txt, 'num')


def g(txt):
    return (txt, 'g')


def cambia_vinetas(tbl, intro, vinetas):
    """Cambia la frase de entrada y sustituye las viñetas por las nuevas,
    copiando el formato de la primera viñeta que había."""
    tc = celda(tbl)
    ps = parrafos(tc)
    ts = list(ps[0].iter(qn('w:t')))
    ts[0].text = intro
    for t in ts[1:]:
        t.text = ''
    viejas = [p for p in ps[1:] if texto(p).startswith('•')]
    assert viejas, 'sin viñetas'
    modelo = viejas[0]
    ancla = viejas[-1]
    for txt, fuente in vinetas:
        nueva = copy.deepcopy(modelo)
        rs = runs_de(nueva)
        assert texto(rs[0]) == '•' and rs[1].find(qn('w:tab')) is not None
        for r in rs[2:]:
            nueva.remove(r)
        nueva.append(run(txt))
        nueva.append(run(' · ' + fuente, 'g'))
        ancla.addnext(nueva)
        ancla = nueva
    for v in viejas:
        tc.remove(v)


# ---------------------------------------------------------------------------
# Versión
# ---------------------------------------------------------------------------
p_ver = parrafo_cuerpo('Versión 24.9')
ts = list(p_ver.iter(qn('w:t')))
ts[0].text = 'Versión 24.10 · 15 de diciembre de 2026'
for t in ts[1:]:
    t.text = ''

# ---------------------------------------------------------------------------
# Reglas del epígrafe
# ---------------------------------------------------------------------------
t_reg = tabla('EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN', '4.2.1. CONCRECIÓN CURRICULAR')
p_poco = una([p for p in parrafos(celda(t_reg)) if texto(p).startswith('•Poco texto')], 'poco texto')
r_poco = runs_de(p_poco)[2]
assert texto(r_poco).endswith('y una sola competencia de la segunda área.')
vacia_desde(p_poco, runs_de(p_poco)[1])
p_poco.append(run('Poco texto: un objetivo de etapa; la competencia del área eje, con su criterio, '
                  'su saber y dos descriptores; y de la segunda área, qué competencia específica es '
                  'y su criterio, parafraseado.'))
p_cadena = copy.deepcopy(p_poco)
vacia_desde(p_cadena, runs_de(p_cadena)[1])
p_cadena.append(run('Todo encadenado, como en tu tema 2: la competencia se desarrolla con sus saberes '
                    'y se evalúa con su criterio; el anexo II de la Orden la conecta con sus '
                    'descriptores, y el anexo III vincula uno de ellos con tu objetivo. La segunda área '
                    'se engancha al mismo objetivo por otro descriptor. Si no comparten ninguno, cambia '
                    'el objetivo.'))
p_poco.addnext(p_cadena)

# ---------------------------------------------------------------------------
# Plantilla del párrafo 1
# ---------------------------------------------------------------------------
t_p1 = tabla('SIEMPRE · PÁRRAFO 1: OBJETIVO DE ETAPA', 'La situación de aprendizaje contribuye')
p1 = una([p for p in parrafos(celda(t_p1)) if texto(p).startswith('La situación de aprendizaje')], 'p1')
r2 = [r for r in runs_de(p1) if texto(r) == '2']
assert len(r2) == 1
vacia_desde(p1, r2[0])
pon(p1, [
    n(', referida a '), h('[idea central]'),
    n(', que se desarrolla con saberes básicos del bloque '), h('[descrito, sin código]'),
    n(', en particular '), h('[saber]'),
    n(', y se valorará mediante el criterio de evaluación '), h('[código]'), n(', '), h('[parafraseado]'),
    n('. Este anexo conecta la competencia con los descriptores operativos '), h('[código 1]'),
    n(' y '), h('[código 2]'), n(', que concretan la '), h('[competencia clave]'),
    n(', y el anexo III de la misma Orden vincula el '), h('[código 1]'), n(' con el objetivo '),
    h('[letra]'),
    n('; así, al evaluar la competencia específica, se conoce también el grado de adquisición de la '
      'competencia clave y la consecución del objetivo de etapa.'),
])

# ---------------------------------------------------------------------------
# Hueco 1: el objetivo, elegido por el descriptor
# ---------------------------------------------------------------------------
p_h1 = parrafo_cuerpo('1  Objetivo de etapa, desarrollado y con su letra')
r_ult = runs_de(p_h1)[-1]
assert '(los quince, literales, en la tabla de abajo)' in texto(r_ult)
list(r_ult.iter(qn('w:t')))[0].text = (' de etapa, desarrollado y con su letra, elegido por el '
                                       'descriptor que comparte con tu competencia (anexo III)')

t_h1 = tabla('PARA TODOS LOS BLOQUES', 'Para cualquier propuesta: b)')
ps = parrafos(celda(t_h1))
p_b = una([p for p in ps if 'Para cualquier propuesta: b)' in texto(p)], 'b')
p_b.append(run(' · Su puente: STEM1 (Matemáticas 1 y 2) o CPSAA3 (Matemáticas 8)', 'g'))
p_no = una([p for p in ps if 'Los dos propios de Andalucía' in texto(p)], 'ñ y o')
p_no.append(run(' · Su puente: con el ñ), cualquier descriptor de comunicación lingüística de Lengua; '
                'con el o), CCL4 (Lengua 7), CCEC3 (Educación Artística 3) o CPSAA3 y CC2 '
                '(Matemáticas 8)', 'g'))

# ---------------------------------------------------------------------------
# Hueco 2: tus supuestos, encadenados
# ---------------------------------------------------------------------------
INTRO2 = ('Así lo escribiste en tus supuestos, ya encadenado: competencia, saberes, criterio '
          'parafraseado y los descriptores que comparte con el objetivo:')
cambia_vinetas(tabla('BLOQUE GENERAL', 'Lengua 6, buscar, seleccionar'), INTRO2, [
    ('Educación Física 1, adoptar un estilo de vida activo y saludable, con saberes del bloque de vida '
     'activa y saludable, como los efectos beneficiosos de un estilo de vida activo; criterio 1.1.a, '
     'reconocer los beneficios físicos y mentales de la actividad física, lúdica y deportiva para '
     'incorporarla a su vida diaria; descriptores STEM5 y CPSAA2, los dos vinculados también con el '
     'objetivo k).', 'Tema 1'),
    ('Lengua 5, producir textos escritos y multimodales, con saberes del bloque de comunicación, como '
     'el texto instructivo y su planificación, redacción y revisión; criterio 5.1.a, escribir textos '
     'coherentes, en distintos soportes, eligiendo el modelo que mejor responde a cada situación, como '
     'el reglamento del juego; descriptores CCL1 y CD2, y el CCL1 es el que comparte con el objetivo c).',
     'Tema 2'),
    ('Lengua 6, buscar, seleccionar y contrastar información evaluando su fiabilidad, con saberes del '
     'bloque de comunicación, como la alfabetización mediática e informacional; criterio 6.1.a, buscar '
     'y contrastar información de distintas fuentes, también digitales, citándolas y empezando a valorar '
     'su fiabilidad; descriptores CCL3 y CD1, los dos vinculados también con el objetivo i).', 'Tema 6'),
])
cambia_vinetas(tabla('BLOQUE DE LENGUA', 'Lengua 7, leer de manera autónoma para disfrutar'), INTRO2, [
    ('Lengua 4, comprender e interpretar textos escritos y multimodales, con saberes del bloque de '
     'comunicación, como las estrategias de comprensión lectora; criterio 4.1.a, leer en silencio y en '
     'voz alta textos sencillos, captando el sentido global y la información relevante y haciendo, con '
     'acompañamiento, inferencias que superan lo literal; descriptores CCL2 y CCL3, los dos vinculados '
     'también con el objetivo e).', 'Temas 14 y 18'),
    ('Lengua 5, producir textos escritos y multimodales, con saberes del bloque de comunicación, como '
     'los géneros discursivos y su planificación, redacción y revisión; criterio 5.1.a, escribir textos '
     'coherentes eligiendo el modelo que mejor responde a cada situación, como el anuncio, el cartel o '
     'la invitación; descriptores CCL1 y CD2, los dos vinculados también con el objetivo e).', 'Tema 15'),
    ('Lengua 7, leer de manera autónoma para disfrutar de la lectura, con saberes del bloque de '
     'educación literaria, como la identidad lectora y la biblioteca; criterio 7.1.a, leer por su '
     'cuenta textos de autores y autoras diversos elegidos según sus gustos, construyendo una identidad '
     'lectora que haga de la lectura una fuente de placer; descriptores CCL1 y CCL4, los dos vinculados '
     'también con el objetivo e).', 'Tema 16'),
    ('Lengua 3, producir textos orales y participar en interacciones orales, con saberes del bloque de '
     'comunicación, como la producción oral, la prosodia y la comunicación no verbal; criterio 3.1.a, '
     'hablar con creciente autonomía, coherencia y fluidez en contextos formales sencillos, usando bien '
     'los recursos verbales y no verbales; descriptores CCL1 y CD2, los dos vinculados también con el '
     'objetivo e) y con el ñ), si el supuesto trabaja el habla andaluza.', 'Tema 17'),
])

# ---------------------------------------------------------------------------
# Plantilla del párrafo 2: la segunda área
# ---------------------------------------------------------------------------
t_p2 = tabla('SIEMPRE · PÁRRAFO 2: LA SEGUNDA ÁREA', 'Asimismo, desde')
p2 = una([p for p in parrafos(celda(t_p2)) if texto(p).startswith('Asimismo, desde')], 'p2')
r3 = [r for r in runs_de(p2) if texto(r) == '3']
assert len(r3) == 1
vacia_desde(p2, r3[0])
pon(p2, [
    n(' se desarrolla la competencia específica '), h('[n.º]'), n(', '), h('[qué es]'),
    n(', cuyo criterio '), h('[código]'), n(' comprueba si el alumnado '), h('[criterio parafraseado]'),
    n('. A través del descriptor '), h('[código]'),
    n(', contribuye también al mismo objetivo de etapa. Estos elementos se movilizan en la secuencia '
      'que se describe más adelante.'),
])

p_h3 = parrafo_cuerpo('3  Segunda área')
r_ult = runs_de(p_h3)[-1]
assert 'solo su competencia específica más importante' in texto(r_ult)
list(r_ult.iter(qn('w:t')))[0].text = (' área: qué competencia específica es y su criterio de quinto, '
                                       'parafraseado, con el descriptor que la une al mismo objetivo')


def cambia_comodin(tbl, empieza, nuevo, fuente=None, quita_gris=False):
    p = una([p for p in parrafos(celda(tbl)) if empieza in texto(p)], empieza)
    rs = runs_de(p)
    blancos = [r for r in rs if r.find('.//' + qn('w:shd')) is None]
    texto_rs = [r for r in blancos if r.find('.//' + qn('w:i')) is None]
    grises = [r for r in blancos if r.find('.//' + qn('w:i')) is not None]
    principal = una([r for r in texto_rs if empieza in texto(r)], 'run ' + empieza)
    for r in texto_rs:
        if r is not principal and texto(r) != '  «':
            p.remove(r)
    list(principal.iter(qn('w:t')))[0].text = nuevo
    for t in list(principal.iter(qn('w:t')))[1:]:
        t.text = ''
    if quita_gris:
        for r in grises:
            p.remove(r)
    if fuente:
        p.append(run(' · ' + fuente, 'g'))


cambia_comodin(
    tabla('PARA TODOS LOS BLOQUES', 'que casi siempre están'), 'Lengua o Matemáticas',
    '  Lengua o Matemáticas, que casi siempre están: «Asimismo, desde Lengua Castellana y Literatura se '
    'desarrolla la competencia específica 5, producir textos escritos y multimodales, cuyo criterio 5.1.a '
    'comprueba si el alumnado escribe textos coherentes eligiendo el modelo que mejor responde a cada '
    'situación. A través del descriptor CCL1, contribuye también al mismo objetivo de etapa».',
    'CCL1 está en los objetivos c), e), j), k) y ñ); si tu objetivo es otro, usa el CD2 (objetivos a), '
    'e), h), i), j) y ñ))')

# Hueco 3 de tus supuestos: qué competencia es y su criterio, parafraseado
INTRO3 = 'En tus supuestos, con su criterio de quinto parafraseado y el descriptor que la une al objetivo:'
cambia_vinetas(tabla('BLOQUE GENERAL', 'Conocimiento del Medio 4: conocer'), INTRO3, [
    ('Conocimiento del Medio 4, conocer el propio cuerpo y desarrollar hábitos saludables; criterio '
     '4.2.a, si valora hábitos de vida saludables a partir de conocer los aparatos y sistemas que '
     'intervienen en las funciones vitales; con el objetivo k), por STEM5 o CPSAA2.', 'Tema 1'),
    ('Matemáticas 8, desarrollar destrezas sociales en equipos heterogéneos con roles asignados; '
     'criterio 8.1.a, si participa, colabora y ayuda en el trabajo colectivo, valorando la diversidad '
     'y con relaciones basadas en el respeto y la igualdad; con el objetivo c), por CC2.', 'Tema 2'),
    ('Conocimiento del Medio 8, reconocer y valorar la diversidad y la igualdad de género; criterio '
     '8.2.a, si reconoce y respeta actitudes de igualdad y conductas no sexistas, contrastando modelos '
     'de nuestra sociedad; con el objetivo i), por CC3.',
     'Tema 6; no está en tu tabla: criterio y descriptores del anexo II'),
])
cambia_vinetas(tabla('BLOQUE DE LENGUA', 'Educación Artística 3: expresar'), INTRO3, [
    ('Educación Artística 3, expresar y comunicar de manera creativa ideas, sentimientos y emociones; '
     'criterio 3.1.a, si produce obras propias sencillas con el cuerpo, el sonido, la imagen y los '
     'medios digitales, mostrando confianza en sus capacidades; con el objetivo e), por CCL1 o CCEC3.',
     'Temas 14, 16 y 18'),
    ('Lengua 4, comprender e interpretar textos escritos y multimodales; criterio 4.1.a, si lee en '
     'silencio y en voz alta captando el sentido global y haciendo inferencias que superan lo literal; '
     'con el objetivo e), por CCL2 o CCL3.', 'Tema 15'),
    ('Lengua 1, reconocer la diversidad lingüística y rechazar los prejuicios lingüísticos; criterio '
     '1.2.a, si detecta prejuicios y estereotipos lingüísticos frecuentes, aporta alternativas y valora '
     'la diversidad lingüística como riqueza cultural; con el objetivo e), por CCL1.',
     'Tema 17; no está en tu tabla: criterio y descriptores del anexo II'),
])

t_mat = tabla('BLOQUE DE MATEMÁTICAS', 'competencia específica 2, que persigue resolver')
cambia_comodin(
    t_mat, '…desde Matemáticas se desarrolla la competencia específica 2',
    '…desde Matemáticas se desarrolla la competencia específica 2, resolver situaciones problematizadas '
    'con distintas estrategias, cuyo criterio 2.2.a comprueba si el alumnado obtiene soluciones eligiendo '
    'entre varias estrategias, tanteando, haciendo analogías o descomponiendo el problema en partes. A '
    'través del descriptor STEM1, contribuye también al mismo objetivo de etapa».',
    'STEM1 está en los objetivos b), g) y h), y STEM2, en g), h) y k)')
cambia_comodin(
    t_mat, 'Matemáticas 8, la socioafectiva',
    '  Matemáticas 8, la socioafectiva, para supuestos de emociones o de trabajo en equipo: «…la '
    'competencia específica 8, desarrollar destrezas sociales participando en equipos heterogéneos, cuyo '
    'criterio 8.1.a comprueba si el alumnado participa, colabora y ayuda en el trabajo colectivo, '
    'valorando la diversidad y con relaciones basadas en el respeto y la igualdad. A través del '
    'descriptor CC2, contribuye también al mismo objetivo de etapa».',
    'Tu tabla de elementos; CC2 está en los objetivos a), c), d), m) y o), y CPSAA3, en a), b), d), m) y o)',
    quita_gris=True)
cambia_comodin(
    tabla('BLOQUE DE CONOCIMIENTO DEL MEDIO', 'competencia específica 6, que persigue'),
    '…desde Conocimiento del Medio',
    '…desde Conocimiento del Medio Natural, Social y Cultural se desarrolla la competencia específica 6, '
    'identificar las causas y consecuencias de la intervención humana para actuar de forma sostenible, '
    'cuyo criterio 6.2.a comprueba si el alumnado busca y valora, con actitud emprendedora, propuestas '
    'ante problemas ecosociales a partir del análisis crítico de la intervención humana. A través del '
    'descriptor STEM5, contribuye también al mismo objetivo de etapa».',
    'STEM5 está en los objetivos h), k), l) y n), y STEM2, en g), h) y k)')
cambia_comodin(
    tabla('BLOQUE DE EDUCACIÓN ARTÍSTICA', 'competencia específica 3, que persigue expresar'),
    'Si el producto es artístico',
    '  Si el producto es artístico: «…desde Educación Artística se desarrolla la competencia específica '
    '3, expresar y comunicar de manera creativa ideas, sentimientos y emociones, cuyo criterio 3.1.a '
    'comprueba si el alumnado produce obras propias sencillas con el cuerpo, el sonido, la imagen y los '
    'medios digitales, mostrando confianza en sus capacidades. A través del descriptor CCEC3, contribuye '
    'también al mismo objetivo de etapa».',
    'CCEC3 está en los objetivos c), d), e), j), k), m), ñ) y o), y CCL1, en c), e), j), k) y ñ)')

d.save(SALIDA)

# ---------------------------------------------------------------------------
# Índice: páginas recalculadas con LibreOffice (pueden variar en Word)
# ---------------------------------------------------------------------------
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
