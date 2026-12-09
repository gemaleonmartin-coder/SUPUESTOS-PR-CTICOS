# -*- coding: utf-8 -*-
"""Libreta mágica 2.3 (9 de diciembre de 2026).

Parte de libreta-magica/Libreta_magica_v22_2.docx (no se toca) y da Libreta_magica_v23.docx con lo que pidió Gem:
  1. números correlativos al índice del supuesto: los apartados generales de la Parte I pasan a letras (A a G) y el
     manual, el banco y la lista final usan los números y los títulos del supuesto (1, 2, 3, 4.1, 4.2, 4.2.1…);
  2. una sección nueva, «Novedades 2.3. Lo aprendido en los supuestos», antes de la Parte I, con las reglas de cada
     apartado, las plantillas de introducción y de marco para el bloque de Lengua y el bloque general, el marco
     normativo de tres normas según el supuesto, el reparto medido y el banco de autores por bloque (2018 en adelante);
  3. las plantillas del manual, sustituidas por las de la versión 2.3 (las mismas del Word de plantillas v23);
  4. lo que contradecía las correcciones (línea en infinitivo, objetivo de etapa literal, artículo 10.2 en el marco,
     2.600 palabras en todo el supuesto, autores anteriores a 2018 en la chuleta, «segundo ciclo»), corregido;
  5. el índice, con las páginas nuevas (LibreOffice).
Uso:  python3 scripts/libreta_v23.py
"""
import copy
import os
import re
import subprocess
import sys
import tempfile

from docx import Document
from docx.oxml import parse_xml
from docx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import libreta_v22_final as F  # noqa: E402
import opciones_plantillas_3 as O3  # noqa: E402
import plantillas_bocadillos as PB  # noqa: E402

RAIZ = F.RAIZ
ENTRADA = os.path.join(RAIZ, 'libreta-magica', 'Libreta_magica_v22_2.docx')
SALIDA = os.path.join(RAIZ, 'libreta-magica', 'Libreta_magica_v23.docx')
NS = PB.NS
AZUL, NARANJA, VERDE_AZ, TXT, BORDE = '1F3A5F', 'C98A1B', '2A7F8E', '222B33', 'C9D6DF'
ANCHO = 9640
NOVEDADES = 'Novedades 2.3. Lo aprendido en los supuestos'


# ============================================================================================ utilidades
def texto(el):
    return ''.join(t.text or '' for t in el.iter(qn('w:t')))


def titulo_de(p):
    """Texto de un párrafo; si es una entrada del índice, solo el título (lo que va antes del tabulador)."""
    rs = p.findall(qn('w:r'))
    k = next((i for i, r in enumerate(rs) if r.find(qn('w:tab')) is not None), None)
    if k is not None and k > 0 and rs[-1].find(qn('w:t')) is not None and texto(rs[-1]).strip().isdigit():
        return ''.join(texto(r) for r in rs[:k]).strip()
    return texto(p).strip()


def reemplaza_en(p, viejo, nuevo):
    """Cambia «viejo» por «nuevo» dentro de un párrafo, con el formato del run donde empieza."""
    ts = list(p.iter(qn('w:t')))
    completo = ''.join(t.text or '' for t in ts)
    i = completo.find(viejo)
    assert i >= 0, viejo
    j, pos, primero = i + len(viejo), 0, True
    for t in ts:
        s = t.text or ''
        a, b = pos, pos + len(s)
        pos = b
        if b <= i or a >= j:
            continue
        lo, hi = max(i, a) - a, min(j, b) - a
        t.text = (s[:lo] + nuevo + s[hi:]) if primero else (s[:lo] + s[hi:])
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        primero = False


def R(body, viejo, nuevo, n=1):
    """Sustituye un texto que aparece en n párrafos exactamente (n=None: en todos los que aparezca)."""
    hits = [p for p in body.iter(qn('w:p')) if viejo in texto(p)]
    assert n is None or len(hits) == n, (viejo[:70], len(hits))
    for p in hits:
        while viejo in texto(p) and viejo not in nuevo:
            reemplaza_en(p, viejo, nuevo)
        if viejo in nuevo:
            reemplaza_en(p, viejo, nuevo)
    return len(hits)


def renombra(body, viejo, nuevo):
    n = 0
    for p in body.iter(qn('w:p')):
        if titulo_de(p) == viejo:
            reemplaza_en(p, viejo, nuevo)
            n += 1
    assert n, viejo
    return n


def fila_por_primera_celda(body, marca_tabla, primera, nuevas):
    """En la tabla que contiene «marca_tabla», da a la fila cuya primera celda es «primera» los textos «nuevas»
    (None deja la celda como está)."""
    for tbl in body.iter(qn('w:tbl')):
        if marca_tabla not in texto(tbl):
            continue
        for tr in tbl.findall(qn('w:tr')):
            tcs = tr.findall(qn('w:tc'))
            if tcs and texto(tcs[0]).strip() == primera:
                for tc, nuevo in zip(tcs, nuevas):
                    if nuevo is None:
                        continue
                    ps = tc.findall(qn('w:p'))
                    viejo = texto(ps[0])
                    if viejo:
                        reemplaza_en(ps[0], viejo, nuevo)
                    else:
                        ps[0].append(parse_xml(run(nuevo, sz=18).replace('<w:r>', f'<w:r {NS}>', 1)))
                    for p in ps[1:]:
                        tc.remove(p)
                return
    raise AssertionError((marca_tabla, primera))


# ============================================================================================ XML nuevo
def _esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def run(t, sz=20, color=TXT, b=False, i=False, caps=False, esp=None):
    rpr = (f'<w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/>'
           + ('<w:b/>' if b else '') + ('<w:i/>' if i else '') + ('<w:caps/>' if caps else '')
           + f'<w:color w:val="{color}"/>' + (f'<w:spacing w:val="{esp}"/>' if esp else '')
           + f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>')
    return f'<w:r>{rpr}<w:t xml:space="preserve">{_esc(t)}</w:t></w:r>'


def rico(t, sz=20, color=TXT):
    """Runs de un texto con **negrita** (en azul) y « § nota» en gris y cursiva."""
    nota = None
    if ' § ' in t:
        t, nota = t.split(' § ', 1)
    out = ''
    for trozo in re.split(r'(\*\*[^*]+\*\*)', t):
        if not trozo:
            continue
        if trozo.startswith('**'):
            out += run(trozo[2:-2], sz=sz, color=AZUL, b=True)
        else:
            out += run(trozo, sz=sz, color=color)
    if nota:
        out += run('  ·  ' + nota, sz=sz - 2, color='5B6770', i=True)
    return out


def runs_plantilla(t, sz=20):
    """Plantilla con huecos [ ] (también anidados): lo fijo en negro y los huecos en verde azulado y negrita."""
    t = re.sub(r'\[(\d+)\|', '[', t)
    t = re.sub(r'\{(?:\d+\|)?([^{}]*)\}', r'\1', t)
    out, prof, buf = '', 0, ''
    for c in t:
        if c == '[':
            if prof == 0 and buf:
                out += run(buf, sz=sz)
                buf = ''
            prof += 1
            buf += c
        elif c == ']' and prof:
            buf += c
            prof -= 1
            if prof == 0:
                out += run(buf, sz=sz, color=VERDE_AZ, b=True)
                buf = ''
        else:
            buf += c
    if buf:
        out += run(buf, sz=sz, color=VERDE_AZ if prof else TXT, b=bool(prof))
    return out


def p_xml(runs, antes=0, despues=80, jc='both', ind='', keep=False):
    return (f'<w:p {NS}><w:pPr>' + ('<w:keepNext/>' if keep else '')
            + f'<w:spacing w:before="{antes}" w:after="{despues}" w:line="259" w:lineRule="auto"/>{ind}'
            f'<w:jc w:val="{jc}"/></w:pPr>{runs}</w:p>')


def caja(rotulo, parrafos_xml, fondo='FCF6E8', barra=NARANJA, color_rotulo=NARANJA):
    """Recuadro de una celda con barra izquierda (plantilla, clave o reglas), como los de la libreta."""
    cuerpo = (f'<w:p><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="40" w:line="259" w:lineRule="auto"/></w:pPr>'
              f'{run(rotulo, sz=16, color=color_rotulo, b=True, caps=True, esp=20)}</w:p>' + ''.join(parrafos_xml))
    cuerpo = cuerpo.replace(f'<w:p {NS}>', '<w:p>')
    return parse_xml(
        f'<w:tbl {NS}><w:tblPr><w:tblW w:w="{ANCHO}" w:type="dxa"/><w:tblLayout w:type="fixed"/>'
        f'<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" '
        f'w:noVBand="1"/></w:tblPr><w:tblGrid><w:gridCol w:w="{ANCHO}"/></w:tblGrid><w:tr><w:trPr><w:cantSplit/>'
        f'</w:trPr><w:tc><w:tcPr><w:tcW w:w="{ANCHO}" w:type="dxa"/><w:tcBorders><w:top w:val="nil"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{barra}"/><w:bottom w:val="nil"/>'
        f'<w:right w:val="nil"/></w:tcBorders><w:shd w:val="clear" w:color="auto" w:fill="{fondo}"/>'
        f'<w:tcMar><w:top w:w="80" w:type="dxa"/><w:left w:w="200" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/>'
        f'<w:right w:w="160" w:type="dxa"/></w:tcMar></w:tcPr>{cuerpo}</w:tc></w:tr></w:tbl>')


def caja_plantilla(filas, rotulo='Plantilla de redacción'):
    ps = []
    for f in filas:
        if f.get('etiqueta'):
            ps.append(p_xml(run(f['etiqueta'], sz=16, color=AZUL, b=True, caps=True, esp=10), antes=60, despues=30,
                            keep=True))
        ps.append(p_xml(runs_plantilla(f['texto']), despues=80, keep=True))
    return caja(rotulo, ps)


def caja_reglas(lineas, rotulo='Reglas que no se negocian'):
    ps = [p_xml(run('✓', sz=19, color=VERDE_AZ, b=True) + '<w:r><w:tab/></w:r>' + rico(l, sz=19), despues=30,
                ind='<w:ind w:left="300" w:hanging="300"/>', keep=True) for l in lineas]
    return caja(rotulo, ps, fondo='E8F3F5', barra=VERDE_AZ, color_rotulo=VERDE_AZ)


def tabla(cabecera, filas, anchos):
    def tc(t, w, cab=False, primera=False):
        fondo = f'<w:shd w:val="clear" w:color="auto" w:fill="{AZUL}"/>' if cab else ''
        bordes = ''.join(f'<w:{l} w:val="single" w:sz="4" w:color="{BORDE}"/>' for l in ('top', 'left', 'bottom',
                                                                                        'right'))
        if cab:
            contenido = run(t, sz=18, color='FFFFFF', b=True)
        elif primera:
            contenido = run(t, sz=18, color=AZUL, b=True)
        else:
            contenido = rico(t, sz=18)
        return (f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/><w:tcBorders>{bordes}</w:tcBorders>{fondo}'
                f'<w:tcMar><w:top w:w="40" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="40" '
                f'w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tcMar></w:tcPr><w:p><w:pPr><w:spacing '
                f'w:before="0" w:after="0" w:line="259" w:lineRule="auto"/></w:pPr>{contenido}</w:p></w:tc>')
    filas_xml = ('<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>'
                 + ''.join(tc(c, w, cab=True) for c, w in zip(cabecera, anchos)) + '</w:tr>')
    for f in filas:
        filas_xml += ('<w:tr><w:trPr><w:cantSplit/></w:trPr>'
                      + ''.join(tc(c, w, primera=(k == 0)) for k, (c, w) in enumerate(zip(f, anchos))) + '</w:tr>')
    grid = ''.join(f'<w:gridCol w:w="{w}"/>' for w in anchos)
    return parse_xml(f'<w:tbl {NS}><w:tblPr><w:tblW w:w="{sum(anchos)}" w:type="dxa"/><w:tblLayout w:type="fixed"/>'
                     f'<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" '
                     f'w:noHBand="0" w:noVBand="1"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{filas_xml}</w:tbl>')


def hueco(alto=120):
    return parse_xml(f'<w:p {NS}><w:pPr><w:spacing w:before="0" w:after="0" w:line="{alto}" w:lineRule="exact"/>'
                     f'</w:pPr></w:p>')


class Molde:
    """Copias de los párrafos de la libreta para que lo nuevo se vea igual que lo de Rafa."""

    def __init__(self, body):
        kids = list(body)
        busca = lambda t: next(e for e in kids if e.tag == qn('w:p') and texto(e).strip() == t)  # noqa: E731
        self.h1 = busca('1. El examen en cifras')
        self.h2 = busca('1.1. Qué pide la prueba')
        self.normal = next(e for e in kids if texto(e).startswith('Un supuesto coherente se reconoce'))
        self.vineta = next(e for e in kids if texto(e).startswith('•Palabras clave del enunciado repetidas'))
        self.banda = next(e for e in kids if e.tag == qn('w:tbl') and texto(e).startswith('PARTE I') and
                          texto(e).endswith('Método'))
        self.salto = self.banda.getprevious()

    @staticmethod
    def _con_texto(molde, t):
        e = copy.deepcopy(molde)
        rs = e.findall(qn('w:r'))
        for r in rs[1:]:
            e.remove(r)
        rs[0].find(qn('w:t')).text = t
        rs[0].find(qn('w:t')).set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        return e

    def titulo1(self, t):
        return self._con_texto(self.h1, t)

    def titulo2(self, t):
        return self._con_texto(self.h2, t)

    def parrafo(self, t):
        e = copy.deepcopy(self.normal)
        for r in e.findall(qn('w:r')):
            e.remove(r)
        for x in parse_xml(f'<w:p {NS}>{rico(t, sz=21)}</w:p>').findall(qn('w:r')):
            e.append(x)
        return e

    def vinetas(self, lineas):
        out = []
        for t in lineas:
            e = copy.deepcopy(self.vineta)
            rs = e.findall(qn('w:r'))
            for r in rs[2:]:
                e.remove(r)
            for x in parse_xml(f'<w:p {NS}>{rico(t, sz=21)}</w:p>').findall(qn('w:r')):
                e.append(x)
            out.append(e)
        return out

    def banda_nueva(self, rotulo, titulo):
        b = copy.deepcopy(self.banda)
        ps = b.findall('.//' + qn('w:p'))
        reemplaza_en(ps[0], texto(ps[0]), rotulo)
        reemplaza_en(ps[-1], texto(ps[-1]), titulo)
        return [copy.deepcopy(self.salto), b]


# ============================================================================================ 1. títulos
TITULOS = [
    # Parte I: lo general, con letras; el manual, con los números del supuesto
    ('1. El examen en cifras', 'A. El examen en cifras'),
    ('1.1. Qué pide la prueba', 'A.1. Qué pide la prueba'),
    ('1.2. Tiempo (135 minutos para el supuesto)', 'A.2. Tiempo (135 minutos para el supuesto)'),
    ('1.3. Causas de invalidación y penalización (convocatoria de 2025)',
     'A.3. Causas de invalidación y penalización (convocatoria de 2025)'),
    ('2. Criterios de corrección de referencia (C1-C13)', 'B. Criterios de corrección de referencia (C1-C13)'),
    ('3. Reparto de las palabras (unas 2.600)', 'C. Reparto de las palabras (2.600 hasta la secuencia)'),
    ('3.1. Reparto estándar', 'C.1. Reparto estándar (medido en los ocho supuestos)'),
    ('3.2. Por qué este reparto', 'C.2. Por qué este reparto'),
    ('3.3. Variantes según el tipo de supuesto', 'C.3. Variantes según el tipo de supuesto'),
    ('4. Coherencia vertical', 'D. Coherencia vertical'),
    ('4.1. Orden de planificación en el borrador (inverso al de redacción)',
     'D.1. Orden de planificación en el borrador (inverso al de redacción)'),
    ('4.2. Cadena de dependencias', 'D.2. Cadena de dependencias'),
    ('4.3. Recursos de redacción que hacen visible la coherencia',
     'D.3. Recursos de redacción que hacen visible la coherencia'),
    ('5. Antes del apartado 1', 'E. Antes del apartado 1'),
    ('6. Normas: primeras menciones y citas mínimas', 'F. Normas: primeras menciones y citas mínimas'),
    ('6.1. Nombre completo para memorizar y dónde se da', 'F.1. Nombre completo para memorizar y dónde se da'),
    ('6.2. Citas mínimas por apartado (C13)', 'F.2. Citas mínimas por apartado (C13)'),
    ('7. Manual de cada apartado', 'G. Manual de cada apartado (con los números del supuesto)'),
    ('7.1. Introducción', '1. Introducción y justificación'),
    ('7.2. Contexto: entorno, centro y alumnado', '2. Contextualización'),
    ('7.3. Justificación normativa y epistemológica', '3. Marco teórico y normativo'),
    ('7.4. Propuesta de intervención: frase de entrada', '4. Propuesta de intervención'),
    ('7.5. Intervención a nivel de centro (coordinación docente)', '4.1. A nivel de centro: coordinación docente'),
    ('7.6. Intervención a nivel de aula: datos identificativos (transición)',
     '4.2. A nivel de aula: situación de aprendizaje'),
    ('7.7. Concreción curricular', '4.2.1. Concreción curricular'),
    ('7.8. Metodología', '4.2.2. Metodología'),
    ('7.9. Secuencia didáctica', '4.2.3. Secuencia didáctica'),
    ('7.10. Atención a la diversidad', '4.2.4. Atención a la diversidad'),
    ('7.11. Evaluación', '4.2.5. Evaluación'),
    ('7.12. Conclusión', '5. Conclusión'),
    ('7.13. Referencias', '6. Referencias'),
    # Parte II (y los subtítulos iguales de la Parte IV): los títulos del supuesto
    ('1. Introducción', '1. Introducción y justificación'),
    ('2. Contexto', '2. Contextualización'),
    ('3. Justificación normativa y epistemológica', '3. Marco teórico y normativo'),
    ('3.1. Normativa fija del apartado 3 ★', '3.1. Marco normativo: tres normas, nunca cuatro ★'),
    ('4.1. Intervención a nivel de centro', '4.1. A nivel de centro: coordinación docente'),
    ('4.2. Datos identificativos (transición)', '4.2. A nivel de aula: situación de aprendizaje'),
    ('7. Recursos transversales de redacción', 'R. Recursos transversales de redacción'),
    ('7.1. Estructuras de párrafo ★', 'R.1. Estructuras de párrafo ★'),
    ('7.2. Conectores', 'R.2. Conectores'),
    ('7.3. Expresiones que se evitan', 'R.3. Expresiones que se evitan'),
    # Parte IV: lo general, con letras; lo de cada apartado, con su número
    ('1. Antes de redactar (borrador, 9 minutos)', 'A. Antes de redactar (borrador, 9 minutos)'),
    ('2. Identificación y presentación', 'B. Identificación y presentación'),
    ('3. Apartados 1 a 3', '1 a 3. Introducción, contextualización y marco'),
    ('4. Apartado 4.1. Intervención a nivel de centro', '4.1. A nivel de centro: coordinación docente'),
    ('5. Apartado 4.2. Situación de aprendizaje', '4.2. A nivel de aula: situación de aprendizaje'),
    ('6. Apartados 5 y 6', '5 y 6. Conclusión y referencias'),
    ('7. Coherencia vertical', 'C. Coherencia vertical'),
    ('8. Redacción y ortografía', 'D. Redacción y ortografía'),
    ('9. Rutina rápida de revisión (8 minutos)', 'E. Rutina rápida de revisión (8 minutos)'),
]


# ============================================================================================ 2. textos
def corrige_textos(body):
    # portada y presentación
    R(body, 'Versión 2.2 · 20 de noviembre de 2026 · Revisión de Gem · Correcciones de la Parte I llevadas a toda la '
            'libreta',
      'Versión 2.3 · 9 de diciembre de 2026 · Lo aprendido en los supuestos y números del índice del supuesto')
    R(body, 'Criterios de corrección de referencia (Parte I, apartado 2)', 'Criterios de corrección de referencia '
                                                                         '(Parte I, B)')
    R(body, 'Variantes del reparto de palabras (Parte I, apartado 3)', 'Variantes del reparto de palabras (Parte I, C)')
    R(body, '•Orden de estudio. Primero la Parte I', '•Orden de estudio. Primero las Novedades 2.3 (mandan sobre todo '
                                                     'lo demás); después, la Parte I')
    # chuleta
    marca = 'Lo que hay que recordar'
    fila_por_primera_celda(body, marca, 'Palabras (2.600)', [
        'Palabras (2.600 hasta la secuencia)',
        'Se cuenta hasta «4.2.4». Medido en los ocho supuestos: 1: 300 · 2: 275 · 3: 275 · 4.1: 370 · 4.2: 85 · '
        '4.2.1: 200 · 4.2.2: 285 · 4.2.3: 600 (con la identificación y el índice, unas 2.570). Aparte: 4.2.4, unas 350 '
        '· 6, unas 255'])
    fila_por_primera_celda(body, marca, 'Primeras menciones', [
        None, 'LOE en 1 · Real Decreto 157/2022, Decreto 101/2023 y la tercera norma en 3 · Decreto 483/2026 que '
              'modifica al 328/2010 en 4.1 · Orden de 30 de mayo de 2023 en 4.2.1 (o en 3, si es la tercera norma)'])
    fila_por_primera_celda(body, marca, 'Cadena curricular (4.2.1)', [
        None, 'Un objetivo de etapa, desarrollado → competencia específica → criterio literal → bloque de saberes '
              'descrito, sin códigos → un descriptor explicado → segunda área, resumida'])
    fila_por_primera_celda(body, marca, 'Códigos andaluces', [
        None, 'Criterio con .a en cursos impares y .b en pares (4.2.a en 3.º); saber ÁREA.ciclo.bloque.número '
              '(CMN.2.A.2.2), solo para estudiar: en el supuesto, el bloque se describe sin códigos'])
    fila_por_primera_celda(body, marca, 'Cinco fases (4.2.3)', [
        None, 'Motivación y activación (1-2, DUA 3.1) · exploración (3-5) · estructuración (6-8, DUA 8.2) · aplicación '
              '(9-11) · conclusión y difusión (12, DUA 7.2) · párrafo final'])
    fila_por_primera_celda(body, marca, 'Diversidad (4.2.4)', [
        None, 'Fija: LOMLOE 71.2 y 4.3 → DUA 3.0 (CAST, 2024) para todos (pautas 3.1, 7.2 y 8.2) → Mario (pauta 2.2) y '
              'Lucía (pauta 6.3) → capítulo IV de la Orden: artículos 27, 29 y 33'])
    fila_por_primera_celda(body, marca, 'Núcleo de autores', [
        'Núcleo de autores (2018 en adelante)',
        'Lengua: Cassany et al. (2019) · Fabregat et al. (2023) · General: Papalia y Martorell (2021) · López (2020) · '
        'Gómez (2026) · Sánchez y Ariza (2026) · Comunes: Moya y Luengo (2023) · Vergara (2021) · Batlle (2020) · '
        'Prieto-Andreu et al. (2022) · Basilotta y García (2023) · Alonso et al. (2024) · CAST (2024)'])

    # C. Reparto (medido en los supuestos)
    marca = '2.595'
    medidas = [('1. Introducción y justificación', '300', '11,5'), ('2. Contextualización', '275', '10,6'),
               ('3. Marco teórico y normativo', '275', '10,6'),
               ('4.1. A nivel de centro: coordinación docente', '370', '14,2'),
               ('4.2. A nivel de aula: situación de aprendizaje', '85', '3,3'), ('4.2.1. Concreción curricular', '200', '7,7'),
               ('4.2.2. Metodología', '285', '11,0'), ('4.2.3. Secuencia didáctica', '600', '23,1')]
    for primera, palabras, pct in medidas:
        fila_por_primera_celda(body, marca, primera, [None, palabras, pct])
    for primera, palabras in (('4.2.4. Atención a la diversidad', 'unas 350 (aparte)'),
                              ('4.2.5. Evaluación', 'aparte'), ('5. Conclusión', 'aparte'),
                              ('6. Referencias', 'unas 255 (aparte)')):
        fila_por_primera_celda(body, marca, primera, [None, palabras, '—'])
    fila_por_primera_celda(body, marca, 'Total', [
        'Hasta la secuencia', '2.390 (+ unas 170 de identificación e índice)', '≤ 100'])
    R(body, 'Bloques: apartados 1 a 3, 535 palabras (20,6 %); apartado 4, 1.860 (71,7 %); apartados 5 y 6, 200 (7,7 %).',
      'Bloques (medidos): apartados 1 a 3, unas 850 palabras; de 4.1 a 4.2.3, unas 1.540. Lo que va después de la '
      'secuencia (4.2.4, 4.2.5, 5 y 6) no cuenta para el límite, pero necesita su tiempo.')
    p = next(p for p in body.iter(qn('w:p')) if texto(p).startswith('Por qué unas 2.600.'))
    reemplaza_en(p, texto(p), 'Regla de 2026 (corrección de Edu): como máximo 2.600 palabras desde la identificación '
                              'hasta el final de la secuencia didáctica; se cuenta hasta el epígrafe «4.2.4. Atención a '
                              'la diversidad». Los ocho supuestos redactados quedan entre 2.561 y 2.598. Los minutos de '
                              'la tabla son los de la versión 2.2 y se ajustarán con los simulacros.')

    # F. Normas
    R(body, 'escuelas infantiles de segundo ciclo, de los colegios', 'escuelas infantiles de segundo grado, de los '
                                                                     'colegios', n=None)
    CITAS = 'artículos 6 (letras c, e y g)'
    fila_por_primera_celda(body, CITAS, '1', [None, '1 del tema (2018 en adelante)',
                                                                       'LOE modificada por LOMLOE'])
    fila_por_primera_celda(body, CITAS, '3', [
        None, '2: Moya y Luengo (2023) y el del bloque',
        'Tres normas: Real Decreto 157/2022 (artículo 2, 6.3 u 11.1); Decreto 101/2023, artículo 7.3; y una instrucción '
        '(lectura, matemáticas o bibliotecas) o, si no hay, la Orden de 30 de mayo de 2023 (artículo 3), una orden '
        'específica o una resolución. Cuatro, nunca'])
    fila_por_primera_celda(body, CITAS, '4.1', [
        None, None, 'Decreto 483/2026 que modifica al 328/2010 (artículo 21.3, letras a, b y c)'])
    fila_por_primera_celda(body, CITAS, '4.2.2', [
        None, '2: el de la metodología y Alonso et al. (2024)', None])
    fila_por_primera_celda(body, CITAS, '4.2.4', [
        None, 'CAST (2024)', 'LOMLOE, artículos 71.2 y 4.3; Orden de 30 de mayo de 2023, artículos 27, 29 y 33'])
    R(body, 'Total: tres o cuatro autores y seis o siete normas, todos en el apartado 6.',
      'Total: unos siete autores (todos de 2018 en adelante) y unas siete normas, todos en el apartado 6.')

    # Manual: 1. Introducción y justificación
    R(body, '165 palabras · 6 min · 5 párrafos', 'unas 300 palabras · 4 párrafos')
    R(body, 'Un respaldo de autor o de informe verificado.', 'Una frase célebre de los temas y un solo autor del tema, '
                                                             'de 2018 en adelante.')
    R(body, 'Contenido recomendable: dato o pregunta retórica de apertura; objetivo de etapa del artículo 17 de la LOE '
            'modificada por LOMLOE; título de la situación de aprendizaje; efeméride si vertebra la propuesta.',
      'Contenido obligatorio desde la versión 2.3: frase célebre, dato (si lo hay), pregunta retórica, un autor del '
      'tema, párrafo de la LOE, título, número de sesiones y efeméride (Novedades 2.3, apartado 1).')
    R(body, 'Gancho de dos líneas con palabras clave.', 'Frase célebre, su glosa, el dato y la pregunta retórica.')
    R(body, 'Autor que explica por qué importa en Educación Primaria.', 'Un solo autor del tema (2018 en adelante).')
    p = next(p for p in body.iter(qn('w:p')) if texto(p) == '3.Ley.')
    reemplaza_en(p, 'Ley.', 'La LOE: el artículo que respalda el tema (en Lengua, el 16.2), en el mismo párrafo que '
                            'el autor.')
    R(body, 'Estructura interna (cinco movimientos, un párrafo cada uno)',
      'Estructura interna (cinco movimientos en cuatro párrafos: el autor y la LOE van juntos)')
    R(body, 'Antesala, que empieza por «Para dar respuesta al supuesto planteado…».',
      'Presentación de la propuesta, que empieza por «El presente supuesto se dirige al alumnado de…», con las '
      'sesiones y la efeméride.')
    # Manual: 2. Contextualización
    R(body, '180 palabras · 8 min · 3 párrafos (entorno 35, centro 65, alumnado 80)',
      'unas 275 palabras · frase de entrada y 3 párrafos')
    R(body, 'cohesión e intereses según el sociograma, diversidad.',
      'intereses, el momento evolutivo con Papalia y Martorell (2021) y los dos perfiles de NEAE (Mario y Lucía).')
    R(body, 'inventables (son propios de cada centro), en infinitivo y realistas.',
      'inventables (son propios de cada centro) y realistas: la línea general empieza por un sustantivo («la '
      'promoción de…», «el desarrollo de…») y el objetivo general, en infinitivo.')
    R(body, 'Si el enunciado no menciona alumnado con necesidades, un solo perfil sencillo y bien conocido.',
      'Si el enunciado no menciona alumnado con necesidades, los dos perfiles fijos: Mario (dificultades de '
      'aprendizaje por dislexia) y Lucía (necesidades educativas especiales por TDAH); en el tema 1, intercambiados.')
    # Manual: 3. Marco teórico y normativo
    R(body, '190 palabras · 8 min · 2 párrafos', 'unas 275 palabras · 2 párrafos (marco teórico y marco normativo)')
    R(body, 'Dos autores muy específicos del tema, con año y aportación concreta.',
      'Marco teórico: dos autores, Moya y Luengo (2023) y el del bloque (Fabregat et al., 2023, en Lengua; Sánchez y '
      'Ariza, 2026, en el bloque general). Ninguno de atención a la diversidad.')
    R(body, 'Marco estatal y andaluz, con nombre completo: artículo 10.2 del Real Decreto 157/2022 (el equipo docente '
            'planifica situaciones de aprendizaje) en correlación con',
      'Marco normativo, con nombre completo y exactamente tres normas: el Real Decreto 157/2022 (artículo 2, '
      'competencias clave; o el 6.3 o el 11.1, según el tema), en correlación con')
    R(body, 'lectura, matemáticas o bibliotecas, con lo que establece.',
      'lectura, matemáticas o bibliotecas, con lo que establece; si no hay ninguna, la Orden de 30 de mayo de 2023 '
      '(artículo 3), una orden específica (la de 29 de marzo de 2021, en lo digital) o una resolución. Cuatro normas, '
      'nunca.')
    R(body, 'Contenido recomendable: párrafo psicoevolutivo de dos líneas; informe o evaluación externa verificados.',
      'Contenido recomendable: una tercera frase sin autor, si el tema la pide (el desarrollo motor en quinto, qué es '
      'una Comunidad de Aprendizaje). El momento evolutivo ya va en el contexto, con Papalia y Martorell (2021).')
    R(body, 'Plano epistemológico: autor de didáctica del área o del tema y autor del enfoque metodológico o del '
            'desarrollo.',
      'Marco teórico: Moya y Luengo (2023), con la acción del reto y las dos áreas, y el autor del bloque.')
    R(body, 'artículo 10.2 del Real Decreto 157/2022 y artículo 7.3 del Decreto 101/2023, en dos frases encadenadas; la '
            'instrucción del área, en otra.',
      'el Real Decreto 157/2022 y el artículo 7.3 del Decreto 101/2023 (con las áreas transversales), en dos frases '
      'encadenadas; la tercera norma, en otra, que empieza por «Por último,».')
    R(body, 'Límite de 190 palabras', 'Unas 275 palabras')
    # Manual: 4 y 4.1
    p = next(p for p in body.iter(qn('w:p')) if texto(p).startswith('Una sola frase, al comienzo de 4.1, anuncia'))
    reemplaza_en(p, texto(p), 'En los supuestos no se escribe frase de entrada: el apartado 4 va solo con su '
                              'epígrafe, el 4.1 empieza «A nivel de centro, el Decreto 483/2026…» y el 4.2, «A nivel '
                              'de aula, la propuesta se concreta…». Las palabras se guardan para la secuencia.')
    R(body, '275 palabras los bloques fijos (300 con un bloque según el supuesto) · 10 min · 5 movimientos',
      'unas 370 palabras · 3 párrafos (corto)')
    R(body, 'Primera mención completa del Decreto 328/2010, modificado por el Decreto 483/2026.',
      'Primero, el Decreto 483/2026 que modifica al 328/2010, con su nombre completo y el artículo 21.3, letras a, b '
      'y c.')
    R(body, 'Espacios del centro y del entorno que se usan, y criterios pedagógicos del proyecto educativo aplicados a '
            'la actividad complementaria, al recurso digital y a la cultura andaluza.',
      'Un criterio pedagógico del proyecto educativo, con su ejemplo (el apoyo dentro del aula de la PT); las familias, '
      'con «comunicación bidireccional y participación real, no solo información»; la coordinación de un plan o '
      'programa; y el cierre con la memoria de autoevaluación.')
    R(body, 'Frase de entrada del apartado 4 y origen de la propuesta.', 'El Decreto 483/2026 que modifica al 328/2010 '
                                                                       '(artículo 21.3, letras a, b y c).')
    p = next(p for p in body.iter(qn('w:p')) if texto(p).startswith('En el modelo estándar se escriben los bloques'))
    reemplaza_en(p, texto(p), 'Los bloques «según el supuesto» (protección de datos, especialistas, proyecto '
                              'educativo, servicios complementarios, proyecto interdisciplinar) están en el Word de '
                              'plantillas, 4.1: solo si el enunciado los pide.')
    # Manual: 4.2 y 4.2.1
    R(body, '105 palabras · 4 min · 1 párrafo de 4 frases', 'unas 85 palabras · 1 párrafo')
    R(body, '220 palabras · 10 min · 1 párrafo en cadena', 'unas 200 palabras · 2 párrafos en cadena')
    R(body, 'Saberes básicos: bloque y saber concreto.', 'Saberes básicos: el bloque descrito, sin códigos, y el saber '
                                                          'concreto.')
    R(body, 'Dos descriptores operativos del perfil competencial.', 'Un descriptor operativo, explicado (qué implica).')
    R(body, 'Primera mención completa de la Orden de 30 de mayo de 2023.',
      'Primera mención completa de la Orden de 30 de mayo de 2023, si no salió ya en el marco normativo.')
    R(body, 'Recomendable: objetivo de etapa (artículo 5 del Decreto 101/2023);',
      'Obligatorio desde la versión 2.3: un solo objetivo de etapa (artículo 5 del Decreto 101/2023), desarrollado con '
      'tus palabras, ni entero ni en siglas. Recomendable:')
    R(body, 'saber con su código (CMN.2.A.2.2)', 'el saber, descrito y sin código (corrección de Edu)')
    # Manual: 4.2.2 y 4.2.3
    R(body, 'Recomendable: autor de la metodología principal;',
      'Obligatorio desde la versión 2.3: autor de la metodología principal (Vergara, 2021; Batlle, 2020; Prieto-Andreu '
      'et al., 2022; Basilotta y García, 2023) y técnicas cooperativas con Alonso et al. (2024), explicadas. '
      'Recomendable:')
    R(body, '450 palabras · 20 min · frase de entrada + 5 párrafos', 'unas 600 palabras · apertura, cinco fases y '
                                                                       'párrafo final')

    # Parte II: marco normativo y contexto
    R(body, 'La normativa del apartado 3 es prácticamente la misma en todos los supuestos y se memoriza; lo que se adapta '
            'son los autores, que tienen que ser muy específicos del tema.',
      'El marco normativo lleva exactamente tres normas: Real Decreto 157/2022, Decreto 101/2023 (artículo 7.3) y la '
      'tercera (instrucción del área o, si no hay, la Orden de 30 de mayo de 2023, una orden específica o una '
      'resolución); cuatro, nunca. El marco teórico lleva dos autores: Moya y Luengo (2023) y el del bloque.')
    fila_por_primera_celda(body, 'Qué fundamenta', 'Real Decreto 157/2022, artículo 10.2', [
        'Real Decreto 157/2022, artículo 2 ★ (o 10.2, 6.3 u 11.1)',
        'Artículo 2: define las competencias clave como «desempeños que se consideran imprescindibles…». Alternativas: '
        '10.2 (el equipo docente planifica situaciones de aprendizaje), 6.3 (expresión oral y escrita en todas las '
        'áreas) y 11.1 (qué es el currículo)',
        'Que la propuesta desarrolla competencias clave ante retos reales'])
    R(body, 'En lugar del 10.2: Real Decreto 157/2022, anexo I (retos del siglo XXI)',
      'En lugar del artículo: Real Decreto 157/2022, anexo I (retos del siglo XXI)')
    R(body, '[línea en infinitivo]', '[línea, empezando por un sustantivo]')
    R(body, '(en infinitivo, inventables)', '(la línea, con sustantivo; el objetivo, en infinitivo; inventables)')
    R(body, 'En el apartado 3, con el 10.2 del Real Decreto 157/2022', 'En el apartado 3, con el Real Decreto 157/2022')
    # Parte III (fichas) y Parte IV (lista final)
    R(body, 'Real Decreto 157/2022, 10.2; Decreto 101/2023, 7.3; instrucción del área',
      'Real Decreto 157/2022 (artículo 2); Decreto 101/2023, 7.3; instrucción del área (tres normas)', n=5)
    R(body, ', en infinitivo y sin siglas.', ', la línea con sustantivo y el objetivo en infinitivo, sin siglas.')
    R(body, 'Real Decreto 157/2022 (artículo 10.2) y Decreto 101/2023 (artículo 7.3) con nombre completo.',
      'Tres normas en el marco, ni una más: Real Decreto 157/2022 y Decreto 101/2023 (artículo 7.3), con nombre '
      'completo, y la tercera.')
    R(body, 'la normativa fija (artículo 10.2 del Real Decreto 157/2022 y 7.3 del Decreto 101/2023) y la instrucción '
            'del área', 'las tres normas (Real Decreto 157/2022, artículo 7.3 del Decreto 101/2023 y la instrucción del '
                        'área)')
    # los nombres de 2026, como en los supuestos
    for viejo, nuevo in (
            ('objetivos generales destinados a la mejora del rendimiento escolar y de la calidad educativa del centro',
             'objetivos generales de mejora del rendimiento escolar y de la calidad educativa'),
            ('objetivo general destinado a la mejora del rendimiento escolar y de la calidad educativa del centro',
             'objetivo general de mejora del rendimiento escolar y de la calidad educativa'),
            ('Objetivos generales destinados a la mejora del rendimiento escolar y de la calidad educativa del centro',
             'Objetivos generales de mejora del rendimiento escolar y de la calidad educativa'),
            ('Líneas generales de actuación pedagógica y la concreción curricular',
             'Líneas generales de actuación pedagógica y de concreción curricular'),
            ('líneas generales de actuación pedagógica y la concreción curricular',
             'líneas generales de actuación pedagógica y de concreción curricular')):
        R(body, viejo, nuevo, n=None)


# ============================================================================================ 3. plantillas del manual
def _plantilla_tras(body, titulo_seccion, empieza):
    kids = list(body)
    i = next(k for k, e in enumerate(kids) if e.tag == qn('w:p') and texto(e).strip() == titulo_seccion
             and k > 150)
    return next(e for e in kids[i:] if e.tag == qn('w:tbl') and texto(e).lower().startswith('plantilla de redacción')
                and empieza in texto(e))


def plantillas_manual(body):
    P = O3.PLANTILLAS
    f1 = P['1']['filas']
    cambios = [
        ('1. Introducción y justificación', '[Pregunta retórica o dato',
         [caja_plantilla([f1[0], f1[1], f1[3], f1[4]], 'Plantilla de redacción · bloque de Lengua'), hueco(),
          caja_plantilla([f1[0], f1[2], f1[3], f1[4]], 'Plantilla de redacción · bloque general')]),
        ('2. Contextualización', 'Entorno. El centro se ubica', [caja_plantilla(P['2']['filas'])]),
        ('3. Marco teórico y normativo', 'La respuesta a la necesidad descrita', [caja_plantilla(P['3']['filas'])]),
        ('4.1. A nivel de centro: coordinación docente', 'La intervención se articula',
         [caja_plantilla(P['4.1']['filas'][:3])]),
        ('4.2. A nivel de aula: situación de aprendizaje', 'A nivel de aula', [caja_plantilla(P['4.2']['filas'])]),
        ('4.2.1. Concreción curricular', 'La situación de aprendizaje contribuye',
         [caja_plantilla(P['4.2.1']['filas'])]),
        ('4.2.3. Secuencia didáctica', 'La secuencia conduce', [caja_plantilla(P['4.2.3']['filas'])]),
        ('4.2.4. Atención a la diversidad', 'La secuencia se ha diseñado',
         [caja_plantilla(P['4.2.4']['filas'], 'Plantilla de redacción · fija')]),
    ]
    for titulo, empieza, nuevos in cambios:
        viejo = _plantilla_tras(body, titulo, empieza)
        for e in nuevos:
            viejo.addprevious(e)
        body.remove(viejo)
    return len(cambios)


# ============================================================================================ 4. novedades 2.3
GENERALES = [
    '**Extensión.** Como máximo 2.600 palabras hasta el final de la secuencia (se cuenta hasta «4.2.4. Atención a la '
    'diversidad»). Reparto medido en los ocho supuestos: Parte I, C.',
    '**Autores.** Ninguno anterior a 2018. Las frases célebres van sin año. Un solo autor en la introducción y dos en '
    'el marco teórico.',
    '**Normas y enunciados.** Solo los de tus temas: nada de «cosas raras».',
    '**Estilo.** Impersonal («se reserva», «se presenta»); se evitan «aunque» y «pero»; «alumnado», no «hijos e '
    'hijas»; «Antes,» en lugar de «Antes de empezar,»; sin ristras de siglas.',
    '**Reciclar.** La frase célebre, el dato, el autor del tema y el marco se repiten de un supuesto a otro del mismo '
    'bloque: se estudian una vez.',
    '**Si algo de las partes I a IV contradice esta sección, manda esta sección.** Las fichas de la Parte III conservan '
    'autores anteriores a 2018 y de atención a la diversidad en el apartado 3: no se usan.',
]

FRASES = [
    ['Lengua (temas 14, 15 y 16)', '«El lenguaje es el vestido del pensamiento» (Samuel Johnson)',
     'PIRLS 2021: España, 521; UE, 528; OCDE, 533; Andalucía, 523', 'Cassany et al. (2019)', '16.2'],
    ['Lengua oral (tema 17)', '«Las personas saben hablar…» (Steven Pinker)', 'PIRLS 2021', 'Cassany et al. (2019)',
     '16.2'],
    ['Comunidad (tema 18)', '«Ningún aprendizaje significativo…» (James P. Comer)', 'PIRLS 2021',
     'Cassany et al. (2019)', '91.1'],
    ['General, tema 1', '«La infancia tiene maneras de ver…» (Rousseau)', '—', 'Papalia y Martorell (2021)',
     '2.1.a (y LEA, 4.1.a)'],
    ['General, tema 2', '«Ningún viento es favorable…» (Séneca)', '—', 'López (2020)', '2.1.c'],
    ['General, tema 6', '«Damos forma a nuestras herramientas…» (John Culkin)', 'UNESCO (2024): sesgos de género de la IA',
     'Gómez (2026)', '2.1.l y 1.l'],
]

MARCO = [
    ['Lengua o cualquier propuesta con lectura', 'Artículo 2 (competencias clave)', 'Artículo 7.3 con las áreas '
     'transversales (y, si es andaluz, artículo 5, ñ u o)', 'Instrucciones de 21 de junio de 2023: «el alumnado pasa '
     'de aprender a leer a aprender leyendo»'],
    ['Lengua oral', 'Artículo 6.3 (expresión oral en todas las áreas)', 'Artículo 5 (letra ñ) y artículo 7.3',
     'Instrucciones de 21 de junio de 2023: tertulias, clubes y debates en el tiempo de lectura'],
    ['Biblioteca', 'Artículo 2', 'Artículo 7.3', 'Instrucciones de 10 de septiembre de 2025 (bibliotecas escolares)'],
    ['Matemáticas', 'Artículo 2', 'Artículo 7.3', 'Instrucciones de 18 de junio de 2024 (razonamiento matemático y '
     'resolución de problemas)'],
    ['Bloque general, sin lectura ni problemas (tema 1)', 'Sin artículo: el currículo estatal', 'Artículo 7.3',
     'Orden de 30 de mayo de 2023, artículo 3 (situaciones que integren las áreas)'],
    ['Bloque general, currículo (tema 2)', 'Artículo 11.1 (qué es el currículo)', 'Artículo 7.3', 'Orden de 30 de mayo '
     'de 2023, anexo II'],
    ['Digital (tema 6)', 'Artículo 2', 'Artículo 7.3 y artículo 5 (letra o)', 'Orden de 29 de marzo de 2021 (marcos de '
     'la competencia digital)'],
]

AUTORES = [
    ['Lengua', '1', 'Cassany, Luna y Sanz (2019)', 'La lengua va más allá de leer y escribir: permite interpretar el '
     'mundo y sienta las bases del aprendizaje permanente', 'Enseñar lengua. Graó'],
    ['Lengua', '3', 'Fabregat, Sánchez y Jódar (2023)', 'El lenguaje, herramienta de pensamiento y de construcción del '
     'conocimiento', 'Didáctica de la lengua y la literatura: Diez temas actuales. Graó'],
    ['General', '1 y 2', 'Papalia y Martorell (2021)', 'Desarrollo físico, cognitivo y psicosocial interrelacionado; '
     'quinto, operaciones concretas', 'Desarrollo humano (14.ª ed.). McGraw-Hill'],
    ['General', '1', 'López (2020)', 'El currículo, elemento clave; enfoque competencial: movilizar antes que acumular',
     'El currículo y la educación en el siglo XXI. Narcea'],
    ['General', '1', 'Gómez (2026)', 'Cuestionar, comprender e integrar la IA para enseñar a usarla de forma crítica',
     'Inteligencia artificial y profesorado. Narcea'],
    ['General', '3', 'Sánchez y Ariza (2026)', 'La conexión del aula con la vida: el alumnado comprende para qué sirve '
     'lo que estudia', 'El enfoque integrado en educación. Narcea (tu Tema 12)'],
    ['General', '1', 'UNESCO (2024)', 'Dato: los grandes modelos de lenguaje reproducen sesgos de género',
     'Challenging systematic prejudices. UNESCO'],
    ['Comunes', '3', 'Moya y Luengo (2023)', 'Las situaciones de aprendizaje integran todos los elementos del currículo',
     'Desarrollo curricular LOMLOE. Grupo Anaya'],
    ['Comunes', '4.2.2', 'Vergara (2021)', 'Aprendizaje basado en proyectos', 'Un aula, un proyecto. Narcea'],
    ['Comunes', '4.2.2', 'Batlle (2020)', 'Aprendizaje-servicio: «compromiso social en acción»',
     'Aprendizaje-servicio. Santillana'],
    ['Comunes', '4.2.2', 'Prieto-Andreu et al. (2022)', 'Gamificación: motivación y rendimiento',
     'Revista Electrónica Educare, 26(1)'],
    ['Comunes', '4.2.2', 'Basilotta y García (2023)', 'Metodologías activas con tecnologías digitales',
     'Metodologías activas aplicando tecnologías digitales. Narcea'],
    ['Comunes', '4.2.2', 'Alonso et al. (2024)', 'Técnicas cooperativas (lápices al centro, folio giratorio, 1-2-4)',
     'El desafío del aprendizaje cooperativo en la Universidad. Narcea'],
    ['Comunes', '4.2.4', 'CAST (2024)', 'DUA 3.0: principios y pautas', 'Universal Design for Learning Guidelines '
     'version 3.0'],
]


def novedades(m):
    """Los elementos de la sección nueva, en orden."""
    P, REG = O3.PLANTILLAS, O3.REGLAS
    els = m.banda_nueva('NOVEDADES 2.3', 'Lo aprendido en los supuestos')
    els.append(m.parrafo('Esta sección recoge lo aprendido al redactar los ocho supuestos (temas 1, 2, 6, 14, 15, 16, '
                         '17 y 18) y las correcciones de Edu y de Gem. Va numerada como el índice del supuesto, igual '
                         'que el manual (Parte I, G), el banco (Parte II) y la lista final (Parte IV): **4.2.1 es '
                         'siempre la concreción curricular**. Las plantillas, con sus opciones, están en el Word de '
                         'plantillas v23.'))
    els.append(m.titulo1('Lo que vale para todo el supuesto'))
    els += m.vinetas(GENERALES)

    els.append(m.titulo1('1. Introducción y justificación'))
    els += [caja_reglas(REG['1']), hueco()]
    f1 = P['1']['filas']
    els += [caja_plantilla([f1[0], f1[1], f1[3], f1[4]], 'Plantilla tipo · bloque de Lengua'), hueco(),
            caja_plantilla([f1[0], f1[2], f1[3], f1[4]], 'Plantilla tipo · bloque general'), hueco()]
    els.append(m.titulo2('Frases, datos, autores y LOE que ya funcionan'))
    els += [tabla(['Bloque y tema', 'Frase célebre', 'Dato', 'Autor del tema', 'LOE'], FRASES,
                  [1700, 2700, 2240, 1700, 1300]), hueco()]

    els.append(m.titulo1('2. Contextualización'))
    els += [caja_reglas(REG['2']), hueco(), caja_plantilla(P['2']['filas']), hueco()]

    els.append(m.titulo1('3. Marco teórico y normativo'))
    els += [caja_reglas(REG['3']), hueco(), caja_plantilla(P['3']['filas']), hueco()]
    els.append(m.titulo2('Marco normativo según el supuesto: tres normas, nunca cuatro'))
    els += [tabla(['Supuesto', '1.ª Real Decreto 157/2022', '2.ª Decreto 101/2023', '3.ª norma'], MARCO,
                  [2140, 2200, 2300, 3000]), hueco()]
    els.append(m.parrafo('Las tres frases del marco normativo, para memorizar: «El artículo 2 del Real Decreto 157/2022, '
                         '[nombre completo], define las competencias clave como «desempeños que se consideran '
                         'imprescindibles para que el alumnado pueda progresar con garantías de éxito en su itinerario '
                         'formativo, y afrontar los principales retos y desafíos globales y locales». En Andalucía, el '
                         'Decreto 101/2023, [nombre completo] (en adelante, Decreto 101/2023), garantiza en su artículo '
                         '7.3 un enfoque interdisciplinar, integrador y holístico, que aquí une [A] y [B], con [C y D] '
                         'como áreas transversales, en [dónde]. Por último, [tercera norma y lo que se toma de ella]».'))

    els.append(m.titulo1('4.1. A nivel de centro: coordinación docente'))
    els += [caja_reglas(REG['4.1']), hueco(), caja_plantilla(P['4.1']['filas'][:3]), hueco()]
    els.append(m.titulo1('4.2. A nivel de aula: situación de aprendizaje'))
    els += [caja_reglas(REG['4.2']), hueco(), caja_plantilla(P['4.2']['filas']), hueco()]
    els.append(m.titulo1('4.2.1. Concreción curricular'))
    els += [caja_reglas(REG['4.2.1']), hueco(), caja_plantilla(P['4.2.1']['filas']), hueco()]
    els.append(m.titulo1('4.2.2. Metodología'))
    els += [caja_reglas(REG['4.2.2']), hueco(), caja_plantilla(P['4.2.2']['filas']), hueco()]
    els.append(m.titulo1('4.2.3. Secuencia didáctica'))
    els += [caja_reglas(REG['4.2.3']), hueco(), caja_plantilla(P['4.2.3']['filas']), hueco()]
    els.append(m.titulo1('4.2.4. Atención a la diversidad (fija)'))
    els += [caja_reglas(REG['4.2.4']), hueco(), caja_plantilla(P['4.2.4']['filas'], 'Plantilla fija'), hueco()]

    els.append(m.titulo1('Autores por bloque (2018 en adelante)'))
    els.append(m.parrafo('Todos están en las referencias de tus supuestos. El apartado indica dónde se citan. Elizondo '
                         '(2026), si acaso, en el 4.2.4, nunca en el marco. Vygotsky y Bloom, sin año, solo como '
                         'clásicos (pendiente de que lo confirmes).'))
    els += [tabla(['Bloque', 'Apartado', 'Autor', 'Idea en una línea', 'Obra (para el apartado 6)'], AUTORES,
                  [960, 900, 2000, 3180, 2600]), hueco()]
    return els


# ============================================================================================ 5. índice
def entradas_novedades():
    return [(NOVEDADES, 0), ('Lo que vale para todo el supuesto', 1), ('1. Introducción y justificación', 1),
            ('2. Contextualización', 1), ('3. Marco teórico y normativo', 1),
            ('4.1. A nivel de centro: coordinación docente', 1), ('4.2. A nivel de aula: situación de aprendizaje', 1),
            ('4.2.1. Concreción curricular', 1), ('4.2.2. Metodología', 1), ('4.2.3. Secuencia didáctica', 1),
            ('4.2.4. Atención a la diversidad (fija)', 1), ('Autores por bloque (2018 en adelante)', 1)]


def _indice(body):
    kids = list(body)
    i0 = next(k for k, e in enumerate(kids) if e.tag == qn('w:p') and texto(e).strip() == 'Índice')
    out = []
    for e in kids[i0 + 1:]:
        if e.tag != qn('w:p') or any(x.get(qn('w:type')) == 'page' for x in e.iter(qn('w:br'))):
            break
        if e.find('.//' + qn('w:tab')) is not None:
            out.append(e)
    return out


def _entrada(molde, titulo, nivel):
    e = copy.deepcopy(molde)
    rs = e.findall(qn('w:r'))
    reemplaza_en(e, texto(rs[0]), titulo) if texto(rs[0]) else None
    for r in rs:
        rp = r.find(qn('w:rPr'))
        if nivel == 0 and rp.find(qn('w:b')) is None:
            rp.insert(1, parse_xml(f'<w:b {NS}/>'))
    e.find('.//' + qn('w:ind')).set(qn('w:left'), str(nivel * 340))
    return e


def inserta_en_indice(body):
    ents = _indice(body)
    cero = next(e for e in ents if titulo_de(e).startswith('Parte I.'))
    uno = next(e for e in ents if titulo_de(e) == 'Cómo usar la libreta')
    for t, nivel in entradas_novedades():
        cero.addprevious(_entrada(cero if nivel == 0 else uno, t, nivel))


def _norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def paginas(ruta, titulos):
    tmp = tempfile.mkdtemp()
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, ruta], capture_output=True)
    pdf = os.path.join(tmp, os.path.basename(ruta).replace('.docx', '.pdf'))
    pags = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
    inicio = max(k for k in range(min(8, len(pags))) if '.....' in pags[k]) + 1
    res, minimo = {}, inicio
    for k_t, (t, nivel) in enumerate(titulos):
        if re.match(r'^(Parte [IVX]+\.|Presentación\.|Anexo\.|Novedades 2\.3\.)', t):
            continue
        for k in range(minimo, len(pags)):
            if any(_norm(l).startswith(t) and '....' not in l for l in pags[k].split('\n')):
                res[k_t] = k + 1
                minimo = k
                break
    siguiente = None
    for k_t in reversed(range(len(titulos))):
        if k_t in res:
            siguiente = res[k_t]
        elif siguiente:
            res[k_t] = siguiente
    return res, len(pags) - 1


def pon_paginas(body, ruta):
    ents = _indice(body)
    titulos = [(titulo_de(e), 0) for e in ents]
    res, total = paginas(ruta, titulos)
    sin = []
    for k, e in enumerate(ents):
        rs = e.findall(qn('w:r'))
        if k in res:
            rs[-1].find(qn('w:t')).text = str(res[k])
        else:
            sin.append(titulos[k][0])
    return total, sin


def guarda(d, ruta):
    F.ids_unicos(d)
    F.repara_esquema(d.element.body)
    d.save(ruta)


def main():
    d = Document(ENTRADA)
    body = d.element.body
    m = Molde(body)
    n_tit = sum(renombra(body, v, n) for v, n in TITULOS)
    corrige_textos(body)
    n_pl = plantillas_manual(body)
    inserta_en_indice(body)
    for e in novedades(m):
        m.salto.addprevious(e)
    guarda(d, SALIDA)
    for _ in range(2):                       # dos vueltas: el índice puede crecer y mover las páginas
        d = Document(SALIDA)
        total, sin = pon_paginas(d.element.body, SALIDA)
        guarda(d, SALIDA)
    print('títulos renombrados:', n_tit, '| plantillas del manual:', n_pl, '| páginas:', total,
          '| entradas sin página:', sin)
    print(SALIDA)


if __name__ == '__main__':
    main()
