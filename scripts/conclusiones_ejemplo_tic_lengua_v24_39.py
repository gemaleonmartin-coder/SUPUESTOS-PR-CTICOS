# -*- coding: utf-8 -*-
"""Conclusiones de ejemplo para el examen (TIC y lengua), con la plantilla de la
conclusión de la versión 24.39. Se parte de una copia de las plantillas para
heredar su formato (cajas de ejemplo y tabla); las plantillas no se tocan.

Autores y normas del párrafo 2, de sus temas y sin repetir los de sus supuestos:
- TIC: Sánchez et al. (2020), tema 6, y el artículo 1.e) de la LOE, tema 2.
- Lengua: Rose y Martin (2018), tema 14, y el Plan de Fomento de la Lectura
  2026-2030, tema 15; oralidad: Fallarino et al. (2025) y el artículo 19.2 de
  la LOE, tema 17.

Uso: python3 -I conclusiones_ejemplo_tic_lengua_v24_39.py PLANTILLAS_v24_39.docx SALIDA.docx
"""
import sys
import re
from copy import deepcopy
import docx
from docx.oxml.ns import qn

ENTRADA, SALIDA = sys.argv[1], sys.argv[2]
d = docx.Document(ENTRADA)
body = d.element.body


def texto(e):
    return ''.join(t.text or '' for t in e.iter(qn('w:t')))


def palabras(s):
    return len(re.findall(r"[\wÁÉÍÓÚáéíóúÑñÜü]+(?:[.,'’-][\wÁÉÍÓÚáéíóúÑñÜü]+)*", s))


def pon(p, piezas):
    """Deja en el párrafo p las piezas [(texto, negrita)], con el formato de su primer run."""
    rs = p.findall(qn('w:r'))
    molde = deepcopy(rs[0])
    for r in rs:
        p.remove(r)
    for t, negrita in piezas:
        r = deepcopy(molde)
        for x in list(r):
            if x.tag != qn('w:rPr'):
                r.remove(x)
        rpr = r.find(qn('w:rPr'))
        if rpr is None:
            rpr = r.makeelement(qn('w:rPr'), {})
            r.insert(0, rpr)
        for b in rpr.findall(qn('w:b')) + rpr.findall(qn('w:bCs')):
            rpr.remove(b)
        if negrita:
            rpr.insert(0, rpr.makeelement(qn('w:b'), {}))
        wt = r.makeelement(qn('w:t'), {})
        wt.text = t
        wt.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        r.append(wt)
        p.append(r)


def trozos(s):
    """«**negrita**» -> piezas."""
    out = []
    for i, t in enumerate(s.split('**')):
        if t:
            out.append((t, i % 2 == 1))
    return out


hijos = [e for e in body.iterchildren() if e.tag != qn('w:sectPr')]
cabecera, titulo_doc, version = hijos[0], hijos[1], hijos[2]
assert texto(titulo_doc) == 'Plantillas por importancia'
assert texto(version).startswith('Versión 24.39')

i_conc = [i for i, e in enumerate(hijos) if e.tag == qn('w:p') and texto(e) == '5. Conclusión'][-1]
tit_seccion = hijos[i_conc]


def busca_tabla(primera, desde):
    for e in hijos[desde:]:
        if e.tag == qn('w:tbl') and texto(e.findall(qn('w:tr'))[0]).startswith(primera):
            return e
    raise SystemExit('no encuentro la tabla ' + primera)


def busca_parrafo(empieza, desde):
    for e in hijos[desde:]:
        if e.tag == qn('w:p') and texto(e).startswith(empieza):
            return e
    raise SystemExit('no encuentro el párrafo ' + empieza)


sub = busca_parrafo('La conclusión entera', i_conc)
caja_general = busca_tabla('BLOQUE GENERAL · TEMAS 1 A 6', hijos.index(sub))
caja_lengua = busca_tabla('BLOQUE DE LENGUA · TEMAS 14 A 19', hijos.index(caja_general))
tabla_piezas = busca_tabla('Párrafo', i_conc)
nota = busca_parrafo('Por qué esta estructura', i_conc)
blanco = deepcopy(hijos[i_conc + 2])
assert texto(blanco) == '' and blanco.tag == qn('w:p')

# ----------------------------------------------------------------- textos
TIC = [
    'La intervención presentada muestra que la escuela puede no dar la espalda a la inteligencia artificial y, '
    'a la vez, enseñar un uso adecuado de internet, si con ella se entrevista a personajes históricos '
    'y se contrastan sus respuestas. Para ello, la propuesta combina, a nivel de centro, '
    'la coordinación docente en torno a «Mujeres que hicieron historia» y, a nivel de aula, la situación de '
    'aprendizaje «Las que la IA olvidó», en la que el alumnado de quinto rescata en un pódcast, mediante '
    'técnicas cooperativas, a las mujeres que la inteligencia artificial olvida, con medidas que garantizan la participación de todo el grupo y una evaluación formativa '
    'referida a criterios. De este modo, el alumnado se prepara para retos y profesiones que quizá aún ni '
    'siquiera existen.',
    'Este planteamiento responde a la tesis de **Sánchez et al. (2020)**, para quienes incorporar la competencia '
    'digital al currículo exige un plan compartido por la comunidad educativa. '
    'A su vez, adecua la educación a los cambios que la inteligencia artificial trae a la sociedad, como exige **el principio de flexibilidad del artículo 1.e) de la LOE**.',
    'En definitiva, la inteligencia artificial devuelve una realidad en la que apenas aparecen las mujeres, '
    'pero el alumnado ha aprendido a detectar ese sesgo y a rescatarlas. Cada estudiante que le pregunta, '
    'decide si su respuesta es un dato o un bulo o pone voz a una mujer olvidada aprende a contrastar antes '
    'de creer. Por eso, la escuela ha de enseñar a usarla con espíritu crítico, convencida, como John Culkin, '
    'de que «damos forma a nuestras herramientas y, después, ellas nos dan forma a nosotros».',
]
LENGUA = [
    'La intervención presentada muestra que los textos cotidianos permiten desarrollar la competencia en '
    'comunicación lingüística de manera funcional y motivante, desde el enfoque comunicativo integral del área '
    'de Lengua Castellana y Literatura. Para ello, la propuesta combina, a nivel de centro, la coordinación '
    'docente en torno a «Dale una segunda vida» y, a nivel de aula, la situación de aprendizaje «¡Se cambia! '
    'Textos para un mercadillo del trueque», en la que el alumnado de quinto escribe los anuncios, las '
    'etiquetas y los carteles mediante el aprendizaje basado en proyectos, con medidas que garantizan la participación de todo el grupo y una '
    'evaluación formativa referida a criterios. De este modo, el alumnado gana una competencia de la que '
    'dependen el éxito en todas las áreas, la mirada crítica sobre la sociedad y la igualdad de oportunidades.',
    'Este planteamiento responde a la tesis de **Rose y Martin (2018)**, para quienes los géneros discursivos '
    'deben enseñarse de forma explícita, como en el taller de textos. A su vez, hace de la lectura un derecho llave, cuyo '
    'reto no es leer más, sino leer mejor, en la línea del **Plan de Fomento de la Lectura 2026-2030 '
    '(Ministerio de Cultura, 2026)**.',
    'En definitiva, el lenguaje, como todo vestido, se ajusta a cada ocasión, y el alumnado ha aprendido a '
    'ajustarlo en cada texto. Cada estudiante que caza los textos de su calle, escribe la '
    'etiqueta de un objeto o lanza un pregón descubre que la lengua sirve para la vida. Por eso, la escuela ha '
    'de enseñar a escoger las palabras adecuadas, convencida, como Samuel Johnson, de que «el lenguaje es el '
    'vestido del pensamiento».',
]
ORAL = (
    'Este planteamiento responde a la advertencia de **Fallarino et al. (2025)**, quienes comprobaron que la '
    'oralidad no siempre se enseña de forma sistemática: el profesorado reconoce falta de formación y '
    'dificultad para evaluarla, y el alumnado, miedo escénico. A su vez, lleva la expresión oral más allá del '
    'área de Lengua Castellana y Literatura, como pide **el artículo 19.2 de la LOE**, que la sitúa en todas '
    'las áreas.'
)
n_tic = sum(palabras(t.replace('**', '')) for t in TIC)
n_len = sum(palabras(t.replace('**', '')) for t in LENGUA)

FILAS = [
    ('TIC\n(tema 6)',
     '**Sánchez et al. (2020)**: incorporar la competencia digital al currículo exige atender a aspectos '
     'pedagógicos, formativos, organizativos, de gestión y de recursos, con un plan compartido por la comunidad '
     'educativa. · Tu tema 6, apartado 3.1\n'
     'Comodín, si el enunciado pone el foco en la inclusión: **Latorre y Quintas (2021)**: la unión del diseño '
     'universal para el aprendizaje con las tecnologías digitales resulta clave, porque los contenidos digitales '
     'son especialmente versátiles y transformables. · Tu tema 6, apartado 3.3',
     '**Artículo 1.e) de la LOE**, el principio de flexibilidad: adecuar la educación a la diversidad del '
     'alumnado y a los cambios de la sociedad, como los que trae la inteligencia artificial. · Tu tema 2, '
     'conclusión\n'
     'No el artículo 17.i) de la LOE: repite el objetivo i) de tu 4.2.1. Tampoco la Ley Orgánica 3/2018: ya va '
     'en el 4.1.'),
    ('Lengua: lectura y escritura\n(temas 14, 15, 16 y 18)',
     '**Rose y Martin (2018)**: dominar los géneros discursivos exige enseñar de forma explícita su vocabulario '
     'y sus razonamientos. · Tu tema 14; si no lo has usado en el marco\n'
     'Comodín, si la lectura se comparte con las familias o la comunidad (temas 16 y 18): **Fullan (2020)**: '
     'el propósito moral, la intención de marcar una diferencia positiva en la vida de las personas. · Tu tema 2',
     '**Plan de Fomento de la Lectura 2026-2030 (Ministerio de Cultura, 2026)**: la lectura, un derecho llave, '
     'cuyo reto no es leer más, sino leer mejor. · Tu tema 15, conclusión\n'
     'No las Instrucciones de 21 de junio de 2023: ya van en tu marco.'),
    ('Lengua: oralidad\n(tema 17)',
     '**Fallarino et al. (2025)**: la oralidad no siempre se enseña de forma sistemática; el profesorado '
     'reconoce falta de formación y dificultad para evaluarla, y el alumnado, miedo escénico. · Tu tema 17',
     '**Artículo 19.2 de la LOE**: la expresión oral se trabaja en todas las áreas. · Tu tema 17; distinto del '
     '16.2 de tu introducción'),
]

# ------------------------------------------------------------- montaje
nuevos = []


def parrafo_como(modelo, s):
    p = deepcopy(modelo)
    pon(p, trozos(s))
    return p


def caja(modelo, titulo, parrafos):
    t = deepcopy(modelo)
    fila = t.findall(qn('w:tr'))[1]
    tc = fila.find(qn('w:tc'))
    ps = tc.findall(qn('w:p'))
    pon(ps[0], [(titulo, False)])
    # el título conserva su formato: se rehace con el run original
    cuerpo = ps[1:]
    while len(cuerpo) < len(parrafos):
        nuevo = deepcopy(cuerpo[-1])
        cuerpo[-1].addnext(nuevo)
        cuerpo.append(nuevo)
    for p, s in zip(cuerpo, parrafos):
        pon(p, trozos(s))
    for p in cuerpo[len(parrafos):]:
        tc.remove(p)
    return t


# título del Word
pon(titulo_doc, [('Conclusiones de ejemplo: TIC y lengua', False)])
for r in titulo_doc.findall(qn('w:r')):
    rpr = r.find(qn('w:rPr'))
    if rpr is not None and rpr.find(qn('w:b')) is None:
        rpr.insert(0, rpr.makeelement(qn('w:b'), {}))
pon(version, [('Para el examen del jueves · Con la plantilla de la conclusión de la versión 24.39', False)])

nuevos += [cabecera, titulo_doc, version, deepcopy(blanco)]

nuevos.append(parrafo_como(tit_seccion, '1. El párrafo 2: qué autor y qué norma, según lo que caiga'))
nuevos.append(parrafo_como(nota,
    'Ni autores ni normas repetidos. Fuera, porque ya están en tus supuestos: Cassany et al. (2019), '
    'Fabregat et al. (2023), Gómez (2023 y 2026), Area (2020), Moya y Luengo (2023) y Sánchez y Ariza (2026). '
    'Tampoco Álvarez-González et al. (2023): su idea ya va en tu 4.1. La frase de la introducción solo vuelve '
    'en la última línea, como pide la plantilla.'))
nuevos.append(deepcopy(blanco))

tabla = deepcopy(tabla_piezas)
filas = tabla.findall(qn('w:tr'))
cab, molde_fila = filas[0], filas[1]
for f in filas[1:]:
    tabla.remove(f)
for c, s in zip(cab.findall(qn('w:tc')), ['Si cae…', 'Autor de tus temas', 'Norma distinta de la de la introducción']):
    pon(c.find(qn('w:p')), [(s, False)])
for fila in FILAS:
    f = deepcopy(molde_fila)
    for c, s in zip(f.findall(qn('w:tc')), fila):
        ps = c.findall(qn('w:p'))
        for p in ps[1:]:
            c.remove(p)
        partes = s.split('\n')
        p0 = ps[0]
        pon(p0, trozos(partes[0]))
        ult = p0
        for parte in partes[1:]:
            p = parrafo_como(p0, parte)
            ult.addnext(p)
            ult = p
    tabla.append(f)
# que la tabla pueda empezar en la primera página y partirse entre páginas
for x in list(tabla.iter(qn('w:keepNext'))) + list(tabla.iter(qn('w:cantSplit'))):
    x.getparent().remove(x)
nuevos += [tabla, deepcopy(blanco)]

t2 = parrafo_como(tit_seccion, '2. Ejemplo de TIC: tema 6, «Las que la IA olvidó»')
ppr = t2.find(qn('w:pPr'))
ppr.insert(0, ppr.makeelement(qn('w:pageBreakBefore'), {}))   # cada ejemplo, en su página
nuevos.append(t2)
nuevos.append(parrafo_como(sub, f'La conclusión entera, de {n_tic} palabras, unos 12 minutos. En negrita, lo nuevo del párrafo 2.'))
nuevos.append(caja(caja_general, 'Tema 6 · «Las que la IA olvidó»', TIC))
nuevos.append(deepcopy(blanco))
nuevos.append(parrafo_como(nota,
    'Si en la introducción abres con la frase de César Bona, como en tu tema 6, el cierre cambia así: «Por eso, '
    'la escuela ha de enseñar a usarla con espíritu crítico, convencida, como César Bona, de que “un buen '
    'docente sabe mirar alrededor y prestar atención a los continuos cambios del mundo”».'))
nuevos.append(deepcopy(blanco))

t3 = parrafo_como(tit_seccion, '3. Ejemplo de lengua: tema 15, «¡Se cambia!»')
ppr = t3.find(qn('w:pPr'))
ppr.insert(0, ppr.makeelement(qn('w:pageBreakBefore'), {}))   # el ejemplo de lengua, en página nueva
nuevos.append(t3)
nuevos.append(parrafo_como(sub, f'La conclusión entera, de {n_len} palabras, unos 12 minutos. En negrita, lo nuevo del párrafo 2.'))
nuevos.append(caja(caja_lengua, 'Tema 15 · «¡Se cambia! Textos para un mercadillo del trueque»', LENGUA))
nuevos.append(deepcopy(blanco))
nuevos.append(parrafo_como(sub, 'Si cae oralidad, solo cambia el párrafo 2'))
nuevos.append(caja(caja_lengua, 'Tema 17 · «¡Con la venia! El habla andaluza, a juicio» · Párrafo 2', [ORAL]))
nuevos.append(deepcopy(blanco))
nuevos.append(parrafo_como(nota,
    'Retoques sobre la plantilla, para no repetir palabras y no pasar de 270: en el de TIC, «se prepara para '
    'retos y profesiones que quizá aún ni siquiera existen», sin «podrá participar en una sociedad cambiante», '
    'porque «participación» y «sociedad» ya salen cerca; en el de lengua, «la mirada crítica sobre la sociedad» '
    'en lugar de «la participación crítica en la sociedad», «las palabras adecuadas» en lugar de «las de cada '
    'ocasión», que ya sale en la primera frase, y «en cada texto», sin «del mercadillo», que ya está en el título. '
    'Lo demás es tu plantilla, con los huecos rellenos con tus supuestos.'))

for e in list(body.iterchildren()):
    if e.tag != qn('w:sectPr'):
        body.remove(e)
sect = body.find(qn('w:sectPr'))
for e in nuevos:
    sect.addprevious(e)

d.save(SALIDA)
print('TIC:', n_tic, 'palabras · lengua:', n_len, 'palabras · oral P2:', palabras(ORAL.replace('**', '')))
for e in body.iterchildren():
    print(' ', 'T' if e.tag == qn('w:tbl') else 'P', texto(e)[:90])
