# -*- coding: utf-8 -*-
"""Plantillas v24_11, sobre la v24_10: en el 4.2.1, el criterio del área eje
vuelve a ir literal y entre comillas, como en tus supuestos; el de la segunda
área sigue parafraseado.

Los criterios literales son los que citas en tus supuestos (temas 1, 2, 6 y
14 a 18), que coinciden con el anexo II de la Orden de 30 de mayo de 2023.

Uso: python3 -I plantillas_v24_11_criterios.py ENTRADA.docx SALIDA.docx
"""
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
    for t in ts[1:]:
        t.text = ''


def parrafos_con(frase):
    return [p for p in body.iter(qn('w:p')) if frase in texto(p)]


# Versión
p_ver = una([p for p in body.iterchildren(qn('w:p')) if texto(p).startswith('Versión 24.10')], 'versión')
pon_texto(p_ver.findall(qn('w:r'))[0], 'Versión 24.11 · 15 de diciembre de 2026')
for r in p_ver.findall(qn('w:r'))[1:]:
    pon_texto(r, '')

# Regla del epígrafe
p = una(parrafos_con('El criterio, parafraseado; el bloque de saberes, descrito y sin código.'), 'regla')
r = una([r for r in p.findall(qn('w:r')) if texto(r).startswith('El criterio, parafraseado')], 'regla run')
pon_texto(r, 'El criterio del área eje, literal y entre comillas, como en tus supuestos; el de la '
             'segunda área, parafraseado. El bloque de saberes, descrito y sin código.')

# Plantilla del párrafo 1: «[literal, de tu tabla]»
p1 = una(parrafos_con('La situación de aprendizaje contribuye al objetivo de etapa'), 'párrafo 1')
rs = p1.findall(qn('w:r'))
k = una([i for i, r in enumerate(rs) if texto(r) == '[parafraseado]'], '[parafraseado]')
assert texto(rs[k - 1]) == ', ' and texto(rs[k + 1]).startswith('. Este anexo')
pon_texto(rs[k - 1], ', «')
pon_texto(rs[k], '[literal, de tu tabla]')
pon_texto(rs[k + 1], '»' + texto(rs[k + 1]))

# Hueco 2: los criterios de tus supuestos, literales
INTRO_VIEJA = ('Así lo escribiste en tus supuestos, ya encadenado: competencia, saberes, criterio '
               'parafraseado y los descriptores que comparte con el objetivo:')
INTRO_NUEVA = ('Así lo escribiste en tus supuestos, ya encadenado: competencia, saberes, criterio '
               'literal y los descriptores que comparte con el objetivo:')
intros = [p for p in body.iter(qn('w:p')) if texto(p) == INTRO_VIEJA]
assert len(intros) == 2
for p in intros:
    rs = p.findall(qn('w:r'))
    pon_texto(rs[0], INTRO_NUEVA)
    for r in rs[1:]:
        pon_texto(r, '')

L_511 = ('«producir textos escritos y multimodales coherentes, en distintos soportes, seleccionando el '
         'modelo discursivo que mejor responda a cada situación comunicativa»')
CRITERIOS = [
    ('criterio 1.1.a, reconocer los beneficios físicos y mentales de la actividad física, lúdica y '
     'deportiva para incorporarla a su vida diaria;',
     'criterio 1.1.a, «identificar los efectos beneficiosos a nivel físico y mental de la actividad '
     'física, lúdica y deportiva como paso previo para su integración en la vida diaria, analizando '
     'situaciones cotidianas»;'),
    ('criterio 5.1.a, escribir textos coherentes, en distintos soportes, eligiendo el modelo que mejor '
     'responde a cada situación, como el reglamento del juego;',
     'criterio 5.1.a, ' + L_511 + ', como el reglamento del juego;'),
    ('criterio 6.1.a, buscar y contrastar información de distintas fuentes, también digitales, '
     'citándolas y empezando a valorar su fiabilidad;',
     'criterio 6.1.a, «localizar, seleccionar y contrastar información de distintas fuentes, incluidas '
     'las digitales, citándolas, iniciándose en la evaluación de su fiabilidad y recreándolas mediante '
     'la adaptación creativa de modelos dados»;'),
    ('criterio 4.1.a, leer en silencio y en voz alta textos sencillos, captando el sentido global y la '
     'información relevante y haciendo, con acompañamiento, inferencias que superan lo literal;',
     'criterio 4.1.a, «leer de manera silenciosa y en voz alta textos escritos y multimodales sencillos, '
     'identificando el sentido global y la información relevante, realizando inferencias directas de '
     'manera acompañada y superando la interpretación literal para construir conocimiento»;'),
    ('criterio 5.1.a, escribir textos coherentes eligiendo el modelo que mejor responde a cada '
     'situación, como el anuncio, el cartel o la invitación;',
     'criterio 5.1.a, ' + L_511 + ', como el anuncio, el cartel o la invitación;'),
    ('criterio 7.1.a, leer por su cuenta textos de autores y autoras diversos elegidos según sus '
     'gustos, construyendo una identidad lectora que haga de la lectura una fuente de placer;',
     'criterio 7.1.a, «leer de manera autónoma textos de diversos autores y autoras ajustados a sus '
     'gustos e intereses, seleccionados de manera puntualmente acompañada, progresando en la '
     'construcción de su identidad lectora para conseguir que sea una fuente de placer»;'),
    ('criterio 3.1.a, hablar con creciente autonomía, coherencia y fluidez en contextos formales '
     'sencillos, usando bien los recursos verbales y no verbales;',
     'criterio 3.1.a, «producir textos orales y multimodales de manera progresivamente autónoma, '
     'coherente y fluida, en contextos formales sencillos y utilizando correctamente recursos verbales '
     'y no verbales básicos»;'),
]
for viejo, nuevo in CRITERIOS:
    rs = [r for r in body.iter(qn('w:r')) if viejo in texto(r)]
    assert len(rs) == 1, (viejo[:40], len(rs))
    pon_texto(rs[0], texto(rs[0]).replace(viejo, nuevo))

d.save(SALIDA)

# Índice: páginas recalculadas con LibreOffice (pueden variar en Word)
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
