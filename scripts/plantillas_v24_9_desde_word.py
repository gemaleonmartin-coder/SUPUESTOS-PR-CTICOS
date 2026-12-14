# -*- coding: utf-8 -*-
"""Plantillas v24_9, hechas sobre el Word v24_8 que editó Gema.

No se regenera desde los motores anteriores: se abre su Word y solo se
cambia lo que pidió, para conservar sus propias ediciones.

  1. Introducción, hueco 4, bloque general: autores de los temas 1, 2 y 3
     (y la frase de James P. Comer, del tema 3, en el hueco 1).
  2. Marco, bloque general, tema 6: los autores del tema 6 v3.
  3. Decreto 101/2023, otras temáticas, y los siete pasos heurísticos:
     resumidos.
  4. 4.2.3, hueco 9: una sola tabla de contextos (contexto y, dentro,
     todos los bloques).
  5. Nombres de bloque con sus temas; sin salto de página por epígrafe;
     margen estrecho (1,27 cm) con las tablas ajustadas al nuevo ancho;
     índice con las páginas nuevas.

Uso: python3 -I plantillas_v24_9_desde_word.py ENTRADA.docx SALIDA.docx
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
from docx.shared import Emu

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def hijos():
    return list(body.iterchildren())


def filas(tbl):
    return tbl.findall(qn('w:tr'))


def cabecera(tbl):
    return texto(filas(tbl)[0]).strip()


def tablas_con(cab, *frases):
    out = []
    for t in body.iter(qn('w:tbl')):
        if cabecera(t) == cab and all(f in texto(t) for f in frases):
            out.append(t)
    return out


def una(lista, que):
    assert len(lista) == 1, (que, len(lista))
    return lista[0]


def parrafo_con(contenedor, frase):
    return una([p for p in contenedor.iter(qn('w:p')) if frase in texto(p)], frase)


def sub(padre, tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn('w:' + k), v)
    padre.append(e)
    return e


def run(txt, b=False, i=False, color=None, fill=None, u=False):
    r = OxmlElement('w:r')
    rp = sub(r, 'w:rPr')
    if b:
        sub(rp, 'w:b')
    if i:
        sub(rp, 'w:i')
    if color:
        sub(rp, 'w:color', val=color)
    if u:
        sub(rp, 'w:u', val='single')
    if fill:
        sub(rp, 'w:shd', val='clear', color='auto', fill=fill)
    sub(rp, 'w:lang', val='es-ES')
    t = sub(r, 'w:t')
    t.text = txt
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return r


def parrafo(runs, before=None, after=None, keep=False, ind=None):
    p = OxmlElement('w:p')
    pp = sub(p, 'w:pPr')
    if keep:
        sub(pp, 'w:keepNext')
    sp = {}
    if before is not None:
        sp['before'] = str(before)
    if after is not None:
        sp['after'] = str(after)
    if sp:
        sub(pp, 'w:spacing', **sp)
    if ind:
        sub(pp, 'w:ind', left=str(ind[0]), hanging=str(ind[1]))
    rp = sub(pp, 'w:rPr')
    sub(rp, 'w:lang', val='es-ES')
    for r in runs:
        p.append(r)
    return p


GRIS = dict(i=True, color='666666')
OPCION = dict(b=True, color='FFFFFF', fill='404040')
COMODIN = dict(b=True, color='000000', fill='D9D9D9')


def insignia(etq, txt, fuente=None):
    estilo = OPCION if etq.startswith('1.') else COMODIN
    rs = [run(' %s ' % etq, **estilo), run('  ' + txt)]
    if fuente:
        rs.append(run(' · ' + fuente, **GRIS))
    return parrafo(rs, after=60)


def subtitulo(txt):
    return parrafo([run(txt, b=True, color='5B3F8C', u=True)], before=60, after=40, keep=True)


def vineta(txt):
    return parrafo([run('•', color='404040'), tab_run(), run(txt)], after=40, ind=(510, 255))


def tab_run():
    r = OxmlElement('w:r')
    rp = sub(r, 'w:rPr')
    sub(rp, 'w:color', val='404040')
    sub(rp, 'w:lang', val='es-ES')
    sub(r, 'w:tab')
    return r


# ---------------------------------------------------------------------------
# 1. Introducción
# ---------------------------------------------------------------------------
# 1a. Hueco 1: la frase del tema 3 (James P. Comer), tras la de Dewey.
t_frase = una(tablas_con('BLOQUE GENERAL', 'Jean-Jacques Rousseau', 'John Dewey'), 'hueco 1')
p_dewey = parrafo_con(t_frase, 'John Dewey')
p_seneca = parrafo_con(t_frase, 'escribió Séneca')
p_comer = copy.deepcopy(p_seneca)
cambios = 0
for t in p_comer.iter(qn('w:t')):
    if t.text == ' COMODÍN 1':
        t.text = ' COMODÍN 4'
        cambios += 1
    elif t.text.startswith('Ningún viento'):
        t.text = ('Ningún aprendizaje significativo puede ocurrir sin una relación significativa», '
                  'escribió James P. Comer. Glosa: «Como sostiene este psiquiatra infantil, la '
                  'relación entre docente y estudiante es la base del aprendizaje y el núcleo de '
                  'la tutoría».')
        cambios += 1
    elif t.text == ' · Tema 2':
        t.text = ' · Tema 3'
        cambios += 1
assert cambios == 3, cambios
p_dewey.addnext(p_comer)

# 1b. Hueco 4: autores de los temas 1, 2 y 3; el de Gómez (2026) queda en el tema 6.
p_h4 = una([p for p in body.iterchildren(qn('w:p'))
            if texto(p) == '4  Autor del tema (de 2018 en adelante) y su idea'], 'hueco 4')
t_aut = p_h4.getnext()
assert t_aut.tag == qn('w:tbl') and cabecera(t_aut) == 'BLOQUE GENERAL'
p_gomez = parrafo_con(t_aut, 'Gómez (2026)')
nuevos = [
    subtitulo('Tema 1'),
    insignia('1.ª OPCIÓN', 'Roman (2025): la plasticidad cerebral hace de estos años un periodo '
             'privilegiado para aprender, en el que la emoción y la curiosidad abren las puertas '
             'de la atención y la memoria.', 'Introducción y apartado 2 del tema'),
    insignia('COMODÍN 1', 'Hernández et al. (2024): las competencias emocionales y sociales son '
             'tan decisivas como las académicas para formar ciudadanos capaces de convivir, '
             'cooperar y afrontar los retos del siglo XXI.', 'Conclusión del tema'),
    subtitulo('Tema 2'),
    insignia('1.ª OPCIÓN', 'Fullan (2020): el propósito moral, la intención de marcar una '
             'diferencia positiva en la vida de las personas, que atañe tanto a los fines como a '
             'los medios.', 'Conclusión del tema; si lo usas aquí, no lo repitas en tu conclusión'),
    insignia('COMODÍN 1', 'Moya y Luengo (2023): sitúan en las situaciones de aprendizaje el punto '
             'donde se integran todos los elementos del currículo.', 'Apartado 2 del tema'),
    subtitulo('Tema 3'),
    insignia('1.ª OPCIÓN', 'Ramírez (2019): la acción tutorial, una responsabilidad de todo el '
             'profesorado, planificada en torno al alumnado, las familias y el equipo docente.',
             'Introducción del tema, tras la frase de Comer'),
    insignia('COMODÍN 1', 'Álvarez-González et al. (2023): la colaboración con las familias exige '
             'comunicación bidireccional y participación real, no solo información.',
             'Apartado 2 del tema'),
    insignia('COMODÍN 2', 'Cobos (2022): la orientación, un proceso continuo, integrado en el '
             'currículo y preventivo.', 'Apartado 2 del tema'),
    subtitulo('Tema 6'),
]
for n in nuevos:
    p_gomez.addprevious(n)
t_fuente = [t for t in p_gomez.iter(qn('w:t')) if t.text == '· Tema 6']
assert len(t_fuente) == 1
t_fuente[0].text = '· Tu supuesto del tema 6'

# ---------------------------------------------------------------------------
# 2. Marco, bloque general, tema 6: los autores del tema 6 v3
# ---------------------------------------------------------------------------
t_marco = una(tablas_con('BLOQUE GENERAL', 'Papalia y Martorell', 'Gómez (2026)'), 'marco general')
p_g = parrafo_con(t_marco, 'Gómez (2026)')
for txt in [
    'Area (2020): la escuela vive un tránsito entre el modelo decimonónico y el de la sociedad '
    'digital, en el que el libro de texto convive con materiales digitales.',
    'Gabelas y Marta (2020): las tecnologías de la relación, la información y la comunicación '
    'suman el factor relacional a las tecnologías de la información y la comunicación.',
    'Gómez (2023): el mero acceso a la tecnología no garantiza un uso eficaz sin las habilidades '
    'necesarias.',
    'Sánchez et al. (2020): incorporar la competencia digital al currículo exige atender a '
    'aspectos pedagógicos, formativos, organizativos, de gestión y de recursos, con un plan '
    'compartido por la comunidad educativa.',
]:
    nuevo = copy.deepcopy(p_g)
    ts = [t for t in nuevo.iter(qn('w:t')) if t.text and t.text != '•']
    ts[0].text = txt
    for t in ts[1:]:
        t.text = ''
    p_g.addprevious(nuevo)
body_rm = p_g.getparent()
body_rm.remove(p_g)

# ---------------------------------------------------------------------------
# 3. Decreto 101/2023, otras temáticas, y los siete pasos: en síntesis
# ---------------------------------------------------------------------------
t_otras = una(tablas_con('OTRAS TEMÁTICAS', 'Artículo 5, letra d'), 'otras temáticas')
RESUMEN = {
    'Igualdad e interculturalidad.':
        ' Artículo 5, letra d: «Conocer, comprender y respetar las diferentes culturas […], la '
        'igualdad de derechos y oportunidades de hombres y mujeres y la no discriminación […], así '
        'como reconocer la interculturalidad existente en Andalucía».',
    'Coeducación y emociones.':
        ' Artículo 5, letra m: «Desarrollar capacidades afectivas […], así como una actitud '
        'contraria a la violencia, a los prejuicios de cualquier tipo y a los estereotipos '
        'sexistas».',
    'Convivencia.':
        ' Artículo 5, letra a: «Conocer y apreciar los valores y las normas de convivencia…»; o '
        'letra c: «Adquirir habilidades para la resolución pacífica de conflictos…».',
    'Salud.':
        ' Artículo 5, letra k: «Valorar la higiene y la salud […] y utilizar la educación física, '
        'el deporte y la alimentación como medios para favorecer el desarrollo personal y social».',
    'Educación vial.':
        ' Artículo 5, letra n: «Desarrollar hábitos cotidianos de movilidad activa, autónoma y '
        'saludable, fomentando la educación vial…».',
    'Inclusión.':
        ' Artículo 4.c: «garantizar la inclusión educativa, la atención personalizada al '
        'alumnado…»; y artículo 17.1: la atención a la diversidad es «el conjunto de actuaciones '
        'y medidas educativas que garantizan la mejor respuesta a las necesidades y diferencias '
        'de todo el alumnado…».',
}
hechos = 0
for p in t_otras.iter(qn('w:p')):
    rs = p.findall(qn('w:r'))
    for k, r in enumerate(rs):
        if texto(r) in RESUMEN and r.find('.//' + qn('w:b')) is not None:
            resto = rs[k + 1:]
            ts = [t for x in resto for t in x.iter(qn('w:t'))]
            ts[0].text = RESUMEN[texto(r)]
            for t in ts[1:]:
                t.text = ''
            hechos += 1
            break
assert hechos == 6, hechos

t_mat = una(tablas_con('BLOQUE DE MATEMÁTICAS', 'Los siete pasos heurísticos'), 'siete pasos')
p_cab = parrafo_con(t_mat, 'Los siete pasos heurísticos')
t_lit = [t for t in p_cab.iter(qn('w:t')) if t.text == ', literales:']
assert len(t_lit) == 1
t_lit[0].text = ', en síntesis:'
PASOS = [
    '1.º Una situación problemática cercana o conocida y el diálogo sobre ella.',
    '2.º Comprender y representar el problema: los datos, sus relaciones y las preguntas.',
    '3.º Elegir estrategias: analogía, ensayo-error, resolución inversa, tanteo o descomposición '
    'en pasos más sencillos.',
    '4.º Aplicar las estrategias y hacer los cálculos.',
    '5.º Los mismos colores en toda la etapa para unidades, decenas, centenas y millares, y para '
    'subrayar los datos, las palabras clave y las preguntas.',
    '6.º Comprobar la solución y si los resultados tienen sentido.',
    '7.º Reflexionar en común y comunicar, oralmente o por escrito, el proceso y el resultado.',
]
pasos = [p for p in t_mat.iter(qn('w:p')) if re.match(r'^•«[1-7]º\.', texto(p))]
assert len(pasos) == 7, len(pasos)
for p, nuevo in zip(pasos, PASOS):
    ts = [t for t in p.iter(qn('w:t')) if t.text != '•']
    grises = [t for t in ts if t.getparent().find('.//' + qn('w:i')) is not None]
    normales = [t for t in ts if t not in grises]
    normales[0].text = nuevo
    for t in normales[1:]:
        t.text = ''

# ---------------------------------------------------------------------------
# 4. 4.2.3, hueco 9: una sola tabla de contextos
# ---------------------------------------------------------------------------
p_h9 = una([p for p in body.iterchildren(qn('w:p'))
            if texto(p) == '9  Los tres contextos, con un ejemplo de cada uno'], 'hueco 9')
viejos = []
e = p_h9.getnext()
for esperado in ('PARA TODOS LOS BLOQUES', None, 'BLOQUE GENERAL', None, 'BLOQUE DE LENGUA'):
    if esperado:
        assert e.tag == qn('w:tbl') and cabecera(e) == esperado, cabecera(e)
    else:
        assert e.tag == qn('w:p') and texto(e) == ''
    viejos.append(e)
    e = e.getnext()

BLOQUES = [
    ('Para todos los bloques (tu programación)', '404040', 'F2F2F2'),
    ('Bloque general (temas 1 a 6)', '5B3F8C', 'EDE7F6'),
    ('Lengua (temas 14 a 19)', '8B2E3C', 'FCE4E4'),
    ('Matemáticas (temas 20 a 25)', '1F4E79', 'E3EEF9'),
    ('Conocimiento del Medio (temas 7 a 11)', '2E6B34', 'E6F2E1'),
    ('Educación Artística (temas 12 y 13)', '9A5410', 'FDEBD8'),
]
CONTEXTOS = [
    ('PRIMARIO O FAMILIAR', 'cuando participan las familias', [
        [('los refranes y las coplas de los abuelos y las abuelas', 'UDP 12')],
        [('las entrevistas y el calendario para moverse en familia', 'Tema 1'),
         ('los juegos en casa y las familias en la ludoteca', 'Tema 2'),
         ('el estreno ante las familias', 'Tema 6')],
        [('el voluntariado de las familias y la lectura en casa', 'Tema 14'),
         ('los objetos de casa, los pregones de los abuelos y las familias en el mercadillo', 'Tema 15'),
         ('los cuentos de los abuelos, las mochilas viajeras y el plan lector de verano', 'Tema 16'),
         ('las entrevistas a los abuelos y el jurado de familias', 'Tema 17'),
         ('la lectura en casa y la tertulia de familiares', 'Tema 18')],
        [('la guía de prevención, con el enlace al simulador, que se entrega a las familias', 'UDP 4'),
         ('las familias, que juegan el escape room y siguen el viaje de la sangre', 'UDP 9')],
        [('la batida de limpieza con las familias', 'UDP 1'),
         ('la receta que se pide a cada familia', 'UDP 5'),
         ('el agua que trae cada familia, que recibe su resultado y un consejo', 'UDP 12')],
        [('el estreno a oscuras de los audiocuentos con las familias', 'UDP 10')],
    ]),
    ('SECUNDARIO O ESCOLAR', 'dentro del centro', [
        [('la radio escolar', 'UDP 10')],
        [('el aula, la pista y el patio', 'Tema 1'),
         ('los demás cursos', 'Tema 2'),
         ('el aula y la biblioteca', 'Tema 6')],
        [('el alumnado de segundo y la biblioteca', 'Tema 14'),
         ('el aula, la radio y el patio', 'Tema 15'),
         ('el aula, la biblioteca escolar y la radio', 'Tema 16'),
         ('el aula y el otro grupo de quinto', 'Tema 17'),
         ('el aula y la biblioteca', 'Tema 18')],
        [('la sala de usos múltiples, donde se monta el escape room', 'UDP 9')],
        [('guiar la ruta al alumnado de cinco años de educación infantil', 'UDP 1'),
         ('el comedor escolar, con el que se diseña cómo pesar las sobras', 'UDP 5')],
        [('grabar los audiocuentos en la radio escolar', 'UDP 10'),
         ('ensayar el recital con el baile de Educación Física', 'UDP 3')],
    ]),
    ('TERCIARIO, INSTITUCIONAL Y SOCIAL',
     'con personas e instituciones externas (institucional) y cuando el producto llega al pueblo '
     '(social); en el supuesto van juntos y en tu programación (5.3), separados', [
        [('el Plan INFOCA y Protección Civil, institucional', 'UDP 4'),
         ('el estreno del vídeo en la plaza, social', 'UDP 8')],
        [('el centro de salud', 'Tema 1'),
         ('la biblioteca municipal', 'Tema 2'),
         ('la salida y el testimonio de la vecina', 'Tema 6')],
        [('la asociación y el blog del centro', 'Tema 14'),
         ('los textos públicos del pueblo', 'Tema 15'),
         ('la biblioteca municipal', 'Tema 16'),
         ('el salón de plenos del Ayuntamiento', 'Tema 17'),
         ('la biblioteca municipal y la Casa Museo', 'Tema 18')],
        [('la guía, para Protección Civil y el Ayuntamiento, y el simulador, para los demás '
          'colegios del pueblo', 'UDP 4'),
         ('la furgoneta de donación de Cruz Roja, a la salida del escape room', 'UDP 9')],
        [('la guía, que se entrega al Ayuntamiento para su difusión', 'UDP 1'),
         ('los puestos de la plaza de abastos', 'UDP 5'),
         ('el manifiesto, para el Ayuntamiento y Aguas del Huesna', 'UDP 12')],
        [('la clase magistral de la Biblioteca Municipal y de la peña flamenca, y el recital del '
          'Día del Flamenco para los mayores', 'UDP 3'),
         ('la Organización Nacional de Ciegos Españoles y Radio Alcores', 'UDP 10')],
    ]),
]
ANCHOS = [2268, 7371]  # 4 cm y 13 cm sobre el ancho antiguo; luego se escalan con el margen


def celda(tr, ancho, fill=None, span=None):
    tc = sub(tr, 'w:tc')
    pr = sub(tc, 'w:tcPr')
    sub(pr, 'w:tcW', w=str(ancho), type='dxa')
    if span:
        sub(pr, 'w:gridSpan', val=str(span))
    if fill:
        sub(pr, 'w:shd', val='clear', color='auto', fill=fill)
    return tc


modelo = una(tablas_con('Proceso cognitivoEn tu programaciónEn tus supuestos · La clasificación es mía'),
             'tabla modelo')
tbl = OxmlElement('w:tbl')
tbl.append(copy.deepcopy(modelo.find(qn('w:tblPr'))))
grid = sub(tbl, 'w:tblGrid')
for a in ANCHOS:
    sub(grid, 'w:gridCol', w=str(a))

tr = sub(tbl, 'w:tr')
trp = sub(tr, 'w:trPr')
sub(trp, 'w:cantSplit')
sub(trp, 'w:tblHeader')
for a, txt, fuente in ((ANCHOS[0], 'Bloque', None),
                       (ANCHOS[1], 'Un ejemplo de cada contexto', 'Tema: tus supuestos · UDP: tu programación')):
    tc = celda(tr, a, fill='D9D9D9')
    rs = [run(txt, b=True)]
    if fuente:
        rs.append(run(' · ' + fuente, **GRIS))
    tc.append(parrafo(rs, after=0))

for nombre, def_, por_bloque in CONTEXTOS:
    tr = sub(tbl, 'w:tr')
    sub(sub(tr, 'w:trPr'), 'w:cantSplit')
    tc = celda(tr, sum(ANCHOS), fill='FFF8E1', span=2)
    tc.append(parrafo([run(nombre, b=True, color='7F6000'), run(' · ' + def_, **GRIS)],
                      before=20, after=20, keep=True))
    assert len(por_bloque) == len(BLOQUES)
    for (bloque, color, fill), ejemplos in zip(BLOQUES, por_bloque):
        tr = sub(tbl, 'w:tr')
        sub(sub(tr, 'w:trPr'), 'w:cantSplit')
        tc = celda(tr, ANCHOS[0], fill=fill)
        tc.append(parrafo([run(bloque, b=True, color=color)], after=20))
        tc = celda(tr, ANCHOS[1])
        for ej, fuente in ejemplos:
            tc.append(parrafo([run(ej), run(' · ' + fuente, **GRIS)], after=20))

p_h9.addnext(tbl)
for v in viejos:
    body.remove(v)

# ---------------------------------------------------------------------------
# 5. Formato
# ---------------------------------------------------------------------------
# 5a. Nombres de bloque con sus temas (cabeceras de las cajas y leyenda).
NOMBRES = {
    'BLOQUE GENERAL': 'BLOQUE GENERAL · TEMAS 1 A 6',
    'BLOQUE DE LENGUA': 'BLOQUE DE LENGUA · TEMAS 14 A 19',
    'BLOQUE DE MATEMÁTICAS': 'BLOQUE DE MATEMÁTICAS · TEMAS 20 A 25',
    'BLOQUE DE CONOCIMIENTO DEL MEDIO': 'BLOQUE DE CONOCIMIENTO DEL MEDIO · TEMAS 7 A 11',
    'BLOQUE DE EDUCACIÓN ARTÍSTICA': 'BLOQUE DE EDUCACIÓN ARTÍSTICA · TEMAS 12 Y 13',
}
renombradas = 0
for t in body.iter(qn('w:tbl')):
    fila = filas(t)[0]
    if len(fila.findall(qn('w:tc'))) == 1 and cabecera(t) in NOMBRES:
        ts = [x for x in fila.iter(qn('w:t'))]
        ts[0].text = NOMBRES[cabecera(t)]
        for x in ts[1:]:
            x.text = ''
        renombradas += 1
leyenda = una([t for t in body.iter(qn('w:tbl')) if cabecera(t).startswith('CÓMO SE LEE')], 'leyenda')
for x in leyenda.iter(qn('w:t')):
    if x.text and x.text.strip() in NOMBRES:
        x.text = ' %s ' % NOMBRES[x.text.strip()]
print('cabeceras renombradas:', renombradas)

# 5b. Sin salto de página por epígrafe: solo se conservan el del índice y el
#     del inicio del contenido (0. Normativa), para no mezclar el índice con el texto.
quitados = 0
for p in body.iterchildren(qn('w:p')):
    pp = p.find(qn('w:pPr'))
    if pp is None or pp.find(qn('w:pageBreakBefore')) is None:
        continue
    if texto(p) in ('Índice', '0. Normativa'):
        continue
    pp.remove(pp.find(qn('w:pageBreakBefore')))
    sp = pp.find(qn('w:spacing'))
    assert sp is not None, texto(p)
    sp.set(qn('w:before'), '360')
    quitados += 1
print('saltos quitados:', quitados)

# 5c. Margen estrecho (1,27 cm) y tablas ajustadas al nuevo ancho de texto.
ESTRECHO = 457200  # EMU, 1,27 cm
EMU_POR_TWIP = 635


def escala_tabla(t, f, maximo):
    pr = t.find(qn('w:tblPr'))
    cols = t.find(qn('w:tblGrid')).findall(qn('w:gridCol'))
    viejo = sum(int(c.get(qn('w:w'))) for c in cols)
    objetivo = min(round(viejo * f), maximo) if maximo else round(viejo * f)
    g = objetivo / viejo
    for c in cols:
        c.set(qn('w:w'), str(round(int(c.get(qn('w:w'))) * g)))
    tw = pr.find(qn('w:tblW'))
    if tw is not None and tw.get(qn('w:type')) == 'dxa':
        tw.set(qn('w:w'), str(objetivo))
    for tc in t.iter(qn('w:tc')):
        if tc.getparent().getparent() is not t:
            continue
        w = tc.find(qn('w:tcPr')).find(qn('w:tcW'))
        if w is not None and w.get(qn('w:type')) == 'dxa':
            w.set(qn('w:w'), str(round(int(w.get(qn('w:w'))) * g)))
    return g


# Cada tabla de primer nivel se escala según la sección en la que está.
secciones = []
actual = []
for e in body.iterchildren():
    actual.append(e)
    if e.tag == qn('w:p') and e.find('.//' + qn('w:sectPr')) is not None:
        secciones.append((actual, e.find('.//' + qn('w:sectPr'))))
        actual = []
secciones.append((actual, body.find(qn('w:sectPr'))))
assert len(secciones) == len(d.sections)

for (els, _), s in zip(secciones, d.sections):
    viejo = (s.page_width - s.left_margin - s.right_margin) / EMU_POR_TWIP
    for attr in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(s, attr, Emu(ESTRECHO))
    nuevo = (s.page_width - s.left_margin - s.right_margin) / EMU_POR_TWIP
    f = nuevo / viejo
    for e in els:
        if e.tag == qn('w:tbl'):
            g = escala_tabla(e, f, int(nuevo))
            for anidada in e.iter(qn('w:tbl')):
                if anidada is not e:
                    escala_tabla(anidada, g, None)
        for tab in e.iter(qn('w:tab')):
            pos = tab.get(qn('w:pos'))
            if pos and abs(int(pos) - viejo) <= 2:
                tab.set(qn('w:pos'), str(int(nuevo)))

# 5d. Versión.
p_ver = una([p for p in body.iterchildren(qn('w:p')) if texto(p).startswith('Versión 24.8')], 'versión')
ts = list(p_ver.iter(qn('w:t')))
ts[0].text = 'Versión 24.9 · 14 de diciembre de 2026'
for x in ts[1:]:
    x.text = ''

d.save(SALIDA)

# ---------------------------------------------------------------------------
# 6. Índice: páginas recalculadas con LibreOffice (pueden variar en Word)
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
desde = 2  # tras la portada y el índice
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
body = d.element.body
for p in body.iterchildren(qn('w:p')):
    t = texto(p)
    for ent in ENTRADAS:
        if re.fullmatch(re.escape(ent) + r'\d+', t):
            ts = list(p.iter(qn('w:t')))
            assert ts[0].text == ent
            ts[-1].text = str(numeros[ent])
print(numeros)
d.save(SALIDA)
