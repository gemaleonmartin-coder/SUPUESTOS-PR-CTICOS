#!/usr/bin/env python3
"""Plantillas por importancia, versión 24 (10 de diciembre de 2026).

Archivo nuevo: las versiones anteriores, sus scripts y los documentos originales no se tocan.
El contenido está en plantillas_v24_c1.py (normativa, 1, 2 y 3), plantillas_v24_c2.py (4.1 y 4.2),
plantillas_v24_c3.py (4.2.1 y 4.2.2), plantillas_v24_c4.py (4.2.3, 4.2.4 y 4.2.5) y plantillas_v24_c5.py
(5. Conclusión).

Formato pedido:
- Times New Roman 14 en todo el documento e interlineado 1,15.
- Primera página de contenido: toda la normativa con su título entero (sin números de boletín).
- Sin página de siglas y sin página aparte de ejemplos por bloque: los ejemplos van dentro de cada apartado.
- Cada apartado empieza con «Epígrafe y reglas que no se negocian»; debajo de cada párrafo de la plantilla, sus
  opciones en bloques de color, siempre en este orden: general, Lengua, Matemáticas, Conocimiento del Medio,
  Educación Artística (y, cuando hace falta, «Otras temáticas»).
- Listas cortas en tablas invisibles de dos columnas.
- Índice con el número de página de cada apartado (dos pasadas con LibreOffice).
"""
import os
import re
import subprocess
import sys
import tempfile

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plantillas_v24_c1 as C1  # noqa: E402
import plantillas_v24_c2 as C2  # noqa: E402
import plantillas_v24_c5 as C5  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(RAIZ, 'libreta-magica', 'Plantillas_por_importancia_v24_8.docx')
FUENTE, TAM = 'Times New Roman', 14
FUENTE_TITULO, TAM_TITULO = 'Times New Roman', 30          # títulos de cada epígrafe del supuesto
ANCHO_V, ANCHO_H = 17.0, 25.7          # ancho útil en cm, vertical y horizontal (márgenes de 2 cm)

# Bloques: nombre, fondo del título y color del título
BLOQUES = {
    'todos': ('PARA TODOS LOS BLOQUES', 'F2F2F2', '404040'),
    'general': ('BLOQUE GENERAL', 'EDE7F6', '5B3F8C'),
    'lengua': ('BLOQUE DE LENGUA', 'FCE4E4', '8B2E3C'),
    'mates': ('BLOQUE DE MATEMÁTICAS', 'E3EEF9', '1F4E79'),
    'como': ('BLOQUE DE CONOCIMIENTO DEL MEDIO', 'E6F2E1', '2E6B34'),
    'artistica': ('BLOQUE DE EDUCACIÓN ARTÍSTICA', 'FDEBD8', '9A5410'),
    'otras': ('OTRAS TEMÁTICAS', 'E4F1F2', '1F5F66'),
}
INSIGNIA = {'1': ('1.ª OPCIÓN', 'FFFFFF', '404040'), 'C': ('COMODÍN {n}', '000000', 'D9D9D9'),
            'D': ('COMODÍN {n} ◆', '000000', 'D9D9D9'), 'N': ('NORMA', 'FFFFFF', '7F6000')}
HUECO, NUM, NOTA, OSCURO = 'B45309', 'D97706', '666666', '1F2D33'
CAJA_FONDO, CAJA_BORDE = 'FFF8E1', 'D4A72C'
MARCO, VIÑETA = 'BFBFBF', '404040'          # marco de los recuadros y viñetas del contenido, sin color
TOKEN = re.compile(r'\[(\d+)\|([^\[\]]+)\]|\[([^\[\]]+)\]|\*\*(.+?)\*\*')

_SIG_RPR = ('w:fitText', 'w:vertAlign', 'w:rtl', 'w:cs', 'w:em', 'w:lang', 'w:eastAsianLayout',
            'w:specVanish', 'w:oMath')
_SIG_TCPR = ('w:noWrap', 'w:tcMar', 'w:textDirection', 'w:tcFitText', 'w:vAlign', 'w:hideMark')
_SIG_TBLPR = ('w:shd', 'w:tblLayout', 'w:tblCellMar', 'w:tblLook')


# ----------------------------------------------------------------------------------------------- utilidades
def _el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn('w:' + k), str(v))
    return e


def limpio(texto):
    """Texto sin marcas, para medir longitudes."""
    t = texto.split(' § ')[0]
    t = re.sub(r'\[(\d+)\|([^\[\]]+)\]', r'[\2]', t)
    return t.replace('**', '')


def fuente(r, tam=TAM, letra=FUENTE):
    r.font.name = letra
    r.font.size = Pt(tam)
    rpr = r._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts')
        rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rf.set(qn(a), letra)


def run(p, texto, b=False, i=False, color=None, tam=TAM, sup=False, u=False, fondo=None, letra=FUENTE):
    r = p.add_run(texto)
    fuente(r, tam, letra)
    if b:
        r.bold = True
    if i:
        r.italic = True
    if u:
        r.underline = True
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    if sup:
        r.font.superscript = True
    if fondo:
        rpr = r._element.get_or_add_rPr()
        rpr.insert_element_before(_el('w:shd', val='clear', color='auto', fill=fondo), *_SIG_RPR)
    return r


def formato(p, antes=0, despues=4, sangria=None, colgante=None, jc=None, keep=False, salto=False, linea=1.15):
    pf = p.paragraph_format
    pf.space_before = Pt(antes)
    pf.space_after = Pt(despues)
    pf.line_spacing = linea
    if sangria is not None:
        pf.left_indent = Cm(sangria)
    if colgante is not None:
        pf.first_line_indent = Cm(-colgante)
    if jc == 'c':
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif jc == 'j':
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif jc == 'r':
        pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if keep:
        pf.keep_with_next = True
    if salto:
        pf.page_break_before = True
    return p


def escribe(p, texto, color=None, b=False, i=False):
    """Escribe un texto con marcas: [n|hueco], [hueco], **negrita** y « § » para la nota gris final."""
    principal, _, nota = texto.partition(' § ')
    pos = 0
    for m in TOKEN.finditer(principal):
        if m.start() > pos:
            run(p, principal[pos:m.start()], b=b, i=i, color=color)
        if m.group(1):
            run(p, '[' + m.group(2) + ']', b=True, color=HUECO)
            run(p, m.group(1), b=True, color=NUM, sup=True)
        elif m.group(3):
            if m.group(3) in ('…', '...'):
                run(p, m.group(0), b=b, i=i, color=color)
            else:
                run(p, '[' + m.group(3) + ']', b=True, color=HUECO)
        else:
            run(p, m.group(4), b=True, i=i, color=color)
        pos = m.end()
    if pos < len(principal):
        run(p, principal[pos:], b=b, i=i, color=color)
    if nota:
        run(p, ' · ' + nota, i=True, color=NOTA)


# ----------------------------------------------------------------------------------------------- documento
class Hoja:
    def __init__(self, paginas=None):
        self.paginas = paginas or {}
        self.doc = Document()
        self.ancho = ANCHO_V
        st = self.doc.styles['Normal']
        st.font.name = FUENTE
        st.font.size = Pt(TAM)
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts')
            rpr.insert(0, rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
            rf.set(qn(a), FUENTE)
        st.paragraph_format.line_spacing = 1.15
        st.paragraph_format.space_after = Pt(4)
        s = self.doc.sections[0]
        self._pagina(s, horizontal=False)
        pie = s.footer.paragraphs[0]
        formato(pie, jc='c', despues=0)
        fld = _el('w:fldSimple', instr='PAGE')
        r = OxmlElement('w:r')
        rp = OxmlElement('w:rPr')
        rf = _el('w:rFonts', ascii=FUENTE, hAnsi=FUENTE, eastAsia=FUENTE, cs=FUENTE)
        rp.append(rf)
        rp.append(_el('w:sz', val=TAM * 2))
        r.append(rp)
        t = OxmlElement('w:t')
        t.text = '1'
        r.append(t)
        fld.append(r)
        pie._p.append(fld)

    @staticmethod
    def _pagina(s, horizontal):
        if horizontal:
            s.orientation = WD_ORIENT.LANDSCAPE
            s.page_width, s.page_height = Cm(29.7), Cm(21)
        else:
            s.orientation = WD_ORIENT.PORTRAIT
            s.page_width, s.page_height = Cm(21), Cm(29.7)
        for m in ('top_margin', 'bottom_margin', 'left_margin', 'right_margin'):
            setattr(s, m, Cm(2))
        s.footer_distance = Cm(1)

    def horizontal(self, si):
        s = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._pagina(s, horizontal=si)
        self.ancho = ANCHO_H if si else ANCHO_V
        self._nueva = True                   # la sección ya empieza en página nueva: el título no pide otro salto

    # --- párrafos y contenedores
    def par(self, cont=None):
        cont = cont if cont is not None else self.doc
        if hasattr(cont, '_tc'):
            # La celda nueva trae un párrafo vacío y sin formato: se aprovecha, en vez de dejar una línea en blanco
            ps = cont.paragraphs
            if len(ps) == 1 and not ps[0].runs and ps[0]._p.pPr is None and not cont.tables:
                return ps[0]
        return cont.add_paragraph()

    def texto(self, cont, texto, color=None, b=False, i=False, **kw):
        p = self.par(cont)
        formato(p, **kw)
        escribe(p, texto, color=color, b=b, i=i)
        return p

    def _espaciador(self, cont):
        """Párrafo mínimo tras una tabla (Word exige un párrafo al final de cada celda y entre tablas)."""
        if hasattr(cont, '_tc'):
            p = cont.paragraphs[-1]
        else:
            p = self.doc.add_paragraph()
        formato(p, despues=0, linea=Pt(4))
        p.paragraph_format.line_spacing = Pt(4)
        return p

    def _tabla(self, cont, filas, columnas, anchos, bordes=None, izq=None, fondo=None):
        cont = cont if cont is not None else self.doc
        if hasattr(cont, '_tc'):
            ps = cont.paragraphs
            vacia = len(ps) == 1 and not ps[0].runs and ps[0]._p.pPr is None and not cont.tables
            t = cont.add_table(rows=filas, cols=columnas)
            if vacia:                                      # la tabla va arriba del todo, sin línea en blanco encima
                ps[0]._p.addprevious(t._tbl)
        else:
            t = self.doc.add_table(rows=filas, cols=columnas)
        t.alignment = WD_TABLE_ALIGNMENT.LEFT
        tblPr = t._tbl.tblPr
        total = sum(anchos)
        tblW = tblPr.find(qn('w:tblW'))
        if tblW is None:
            tblW = OxmlElement('w:tblW')
            tblPr.append(tblW)
        tblW.set(qn('w:w'), str(int(total * 567)))
        tblW.set(qn('w:type'), 'dxa')
        tb = OxmlElement('w:tblBorders')
        for lado in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            if bordes:
                tb.append(_el('w:' + lado, val='single', sz=4, space=0, color=bordes))
            else:
                tb.append(_el('w:' + lado, val='nil'))
        vieja = tblPr.find(qn('w:tblBorders'))
        if vieja is not None:
            tblPr.remove(vieja)
        tblPr.insert_element_before(tb, *_SIG_TBLPR)
        lay = tblPr.find(qn('w:tblLayout'))
        if lay is None:
            tblPr.insert_element_before(_el('w:tblLayout', type='fixed'), 'w:tblCellMar', 'w:tblLook')
        grid = t._tbl.tblGrid
        for k, gc in enumerate(grid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(anchos[k] * 567)))
        for fila in t.rows:
            for k, c in enumerate(fila.cells):
                c.width = Cm(anchos[k])
                if fondo:
                    self._fondo(c, fondo)
                if izq:
                    tcPr = c._tc.get_or_add_tcPr()
                    tcb = OxmlElement('w:tcBorders')
                    tcb.append(_el('w:left', val='single', sz=36, space=0, color=izq))
                    tcPr.insert_element_before(tcb, 'w:shd', *_SIG_TCPR)
        return t

    @staticmethod
    def _fondo(c, fill):
        tcPr = c._tc.get_or_add_tcPr()
        vieja = tcPr.find(qn('w:shd'))
        if vieja is not None:
            tcPr.remove(vieja)
        tcPr.insert_element_before(_el('w:shd', val='clear', color='auto', fill=fill), *_SIG_TCPR)

    def caja(self, cont, fondo, borde=None, izq=None, ancho=None):
        ancho = ancho or self._ancho(cont)
        t = self._tabla(cont, 1, 1, [ancho], bordes=borde, izq=izq, fondo=fondo)
        self._espaciador(cont if cont is not None else self.doc)
        c = t.cell(0, 0)
        return c

    def caja_titulada(self, cont, titulo, fondo, color, borde=MARCO, subrayado=False):
        """Recuadro con el título en una franja de color y el contenido en blanco. Devuelve la celda del contenido."""
        ancho = self._ancho(cont)
        if not titulo:
            return self.caja(cont, None, borde=borde, ancho=ancho)
        t = self._tabla(cont, 2, 1, [ancho], bordes=borde)
        self._espaciador(cont if cont is not None else self.doc)
        arriba = t.cell(0, 0)
        self._fondo(arriba, fondo)
        p = self.par(arriba)
        formato(p, antes=1, despues=1, keep=True)        # el título no se queda solo al final de una página
        run(p, titulo, b=True, u=subrayado, color=color)
        return t.cell(1, 0)

    def _ancho(self, cont):
        if cont is not None and hasattr(cont, '_tc'):
            return max(cont.width.cm - 0.4, 4) if cont.width else self.ancho - 1
        return self.ancho

    # --- listas
    def lista(self, cont, items, color=None, forzar=False):
        cortos = [limpio(x) for x in items]
        if (forzar and len(items) >= 2) or (len(items) >= 4 and max(len(x) for x in cortos) <= 70):
            ancho = self._ancho(cont)
            t = self._tabla(cont, 1, 2, [ancho / 2, ancho / 2])
            self._espaciador(cont if cont is not None else self.doc)
            mitad = (len(items) + 1) // 2
            for k, trozo in enumerate((items[:mitad], items[mitad:])):
                c = t.cell(0, k)
                for it in trozo:
                    p = self.par(c)
                    formato(p, sangria=0.5, colgante=0.45, despues=2)
                    run(p, '•\t', color=color)
                    escribe(p, it)
            return
        for it in items:
            p = self.par(cont)
            formato(p, sangria=0.9, colgante=0.45, despues=2)
            run(p, '•\t', color=color)
            escribe(p, it)

    def insignia(self, p, nivel, n):
        texto, color, fondo = INSIGNIA[nivel]
        run(p, ' ' + texto.format(n=n) + ' ', b=True, color=color, fondo=fondo)
        run(p, '  ')

    # --- tablas de datos
    def tabla(self, cont, d):
        cab, filas, anchos = d.get('cab'), d['filas'], list(d['anchos'])
        ancho = self._ancho(cont)
        if abs(sum(anchos) - ancho) > 0.05:
            factor = ancho / sum(anchos)
            anchos = [a * factor for a in anchos]
        n = len(filas) + (1 if cab else 0)
        t = self._tabla(cont, n, len(anchos), anchos, bordes=d.get('borde', 'BFBFBF'))
        self._espaciador(cont if cont is not None else self.doc)
        for fila in t.rows:                                # ninguna fila se parte entre dos páginas
            fila._tr.get_or_add_trPr().insert_element_before(
                _el('w:cantSplit'), 'w:trHeight', 'w:tblHeader', 'w:tblCellSpacing', 'w:jc', 'w:hidden', 'w:ins',
                'w:del', 'w:trPrChange')
        k0 = 1 if cab else 0
        saltar = set()
        for j0, j1, kc in d.get('combinar') or []:      # (primera fila, última fila, columna), sin contar la cabecera
            arriba = t.cell(j0 + k0, kc)
            arriba.merge(t.cell(j1 + k0, kc))
            tcPr = arriba._tc.get_or_add_tcPr()
            tcPr.insert_element_before(_el('w:vAlign', val='center'), 'w:hideMark')
            fc = (d.get('fondo_celda') or {}).get((j0, kc)) or (d.get('fondos') or [None] * len(filas))[j0]
            for j in range(j0 + 1, j1 + 1):
                saltar.add((j, kc))
                if fc:                                     # la celda de continuación, con el mismo color
                    tc = t._tbl.tr_lst[j + k0].tc_lst[kc]
                    pr = tc.get_or_add_tcPr()
                    vieja = pr.find(qn('w:shd'))
                    if vieja is not None:
                        pr.remove(vieja)
                    pr.insert_element_before(_el('w:shd', val='clear', color='auto', fill=fc), *_SIG_TCPR)
        if cab:
            fila = t.rows[0]
            trPr = fila._tr.get_or_add_trPr()
            trPr.append(_el('w:tblHeader', val='true'))
            for k, txt in enumerate(cab):
                c = fila.cells[k]
                self._fondo(c, d.get('fondo_cab', 'D9D9D9'))
                p = self.par(c)
                formato(p, despues=0)
                escribe(p, txt, b=True)
        fondos = d.get('fondos') or [None] * len(filas)
        colores = d.get('colores') or [None] * len(filas)
        fondo_celda = d.get('fondo_celda') or {}
        for j, f in enumerate(filas):
            fila = t.rows[j + k0]
            for k, txt in enumerate(f):
                if (j, k) in saltar:
                    continue
                c = fila.cells[k]
                fc = fondo_celda.get((j, k)) or fondos[j]
                if fc:
                    self._fondo(c, fc)
                for linea in str(txt).split('\n'):
                    p = self.par(c)
                    formato(p, despues=1)
                    col = colores[j]
                    if isinstance(col, dict):
                        col = col.get(k)
                    if d.get('negrita_col0') and k == 0:
                        escribe(p, linea, color=col, b=True)
                    else:
                        escribe(p, linea, color=col)
        for j0, j1, kc in (d.get('combinar') or []) if d.get('juntar') else []:
            for j in range(j0, j1):                        # con 'juntar', las filas combinadas van en la misma página
                for p in t._tbl.tr_lst[j + k0].iter(qn('w:p')):
                    p.get_or_add_pPr().keepNext_val = True
        if d.get('entera'):                                # con 'entera', toda la tabla en la misma página
            for tr in t._tbl.tr_lst[:-1]:
                for p in tr.iter(qn('w:p')):
                    p.get_or_add_pPr().keepNext_val = True
        return t

    # --- piezas de los apartados
    def titulo(self, texto):
        p = self.par()
        formato(p, antes=0, despues=8, keep=True, salto=not getattr(self, '_nueva', False))
        self._nueva = False
        run(p, texto, b=True, tam=TAM_TITULO, color=OSCURO, letra=FUENTE_TITULO)
        return p

    def reglas(self, epigrafe, reglas):
        c = self.caja_titulada(None, 'EPÍGRAFE Y REGLAS QUE NO SE NEGOCIAN', 'E7E8EB', '404040')
        p = self.par(c)
        formato(p, antes=2, despues=4)
        run(p, 'Epígrafe: ', b=True)
        run(p, epigrafe, b=True, color=OSCURO)
        self.lista(c, reglas, color=VIÑETA)

    def plantilla(self, etiqueta, texto, entera=False):
        c = self.caja_titulada(None, etiqueta.upper() if etiqueta else '', CAJA_FONDO, '7F6000', borde=CAJA_BORDE)
        for k, trozo in enumerate(texto.split('\n\n')):
            p = self.par(c)
            formato(p, antes=2 if k == 0 else 0, despues=3, jc='j')
            escribe(p, trozo)
        if entera:                                         # el párrafo no se parte entre dos páginas
            for tr in c._tc.getparent().getparent().tr_lst:
                tr.get_or_add_trPr().insert_element_before(
                    _el('w:cantSplit'), 'w:trHeight', 'w:tblHeader', 'w:tblCellSpacing', 'w:jc', 'w:hidden', 'w:ins',
                    'w:del', 'w:trPrChange')

    def hueco(self, n, texto):
        p = self.par()
        formato(p, antes=4, despues=2, keep=True)
        if n:
            run(p, str(n) + '  ', b=True, color=NUM)
        escribe(p, texto, b=True, color=OSCURO)

    def bloque(self, clave, items, cont=None):
        nombre, fondo, color = BLOQUES[clave]
        c = self.caja_titulada(cont, nombre, fondo, color)   # solo el título va en color
        k = 0
        for it in items:
            tipo = it[0]
            if tipo == 'h':                      # subtítulo de hueco dentro del bloque
                k = 0
                p = self.par(c)
                formato(p, antes=4, despues=2)
                if it[1]:
                    run(p, str(it[1]) + '  ', b=True, color=NUM)
                escribe(p, it[2], b=True, color=color)
            elif tipo == 'p':                    # texto sin insignia
                if it[1]:
                    p = self.par(c)
                    formato(p, despues=3)
                    escribe(p, it[1])
                if len(it) > 2 and it[2]:
                    self.lista(c, it[2], color=VIÑETA, forzar=len(it) > 3 and bool(it[3]))
            elif tipo == 'l':                    # solo lista
                self.lista(c, it[1], color=VIÑETA, forzar=len(it) > 2 and bool(it[2]))
            elif tipo == 't':                    # tabla dentro del bloque
                self.tabla(c, it[1])
            elif tipo == 'u':                    # subtítulo subrayado
                p = self.par(c)
                formato(p, antes=3, despues=2)
                escribe(p, it[1], b=True, color=color)
                p.runs[0].underline = True
            else:
                if tipo in 'CD':
                    k += 1
                p = self.par(c)
                formato(p, despues=3)
                self.insignia(p, tipo, k)
                escribe(p, it[1])
                if len(it) > 2 and it[2]:
                    self.lista(c, it[2], color=VIÑETA, forzar=len(it) > 3 and bool(it[3]))

    # --- portada, índice y normativa
    def portada(self):
        p = self.par()
        formato(p, antes=60, despues=6, jc='c')
        run(p, 'SUPUESTOS PRÁCTICOS · EDUCACIÓN PRIMARIA · ANDALUCÍA 2027', b=True, color='666666')
        p = self.par()
        formato(p, antes=24, despues=6, jc='c')
        run(p, 'Plantillas por importancia', b=True, tam=30, color=OSCURO)
        p = self.par()
        formato(p, despues=30, jc='c')
        run(p, 'Versión 24.8 · 13 de diciembre de 2026', i=True, color='444444')
        c = self.caja(None, 'FAFAFA', borde='BFBFBF')
        p = self.par(c)
        formato(p, despues=4)
        run(p, 'CÓMO SE LEE', b=True, color='404040')
        for nivel, texto in (('1', 'la más importante.'), ('C', 'por si no encaja la primera, en orden de utilidad.'),
                             ('D', 'el que sorprende al tribunal.')):
            p = self.par(c)
            formato(p, despues=3)
            self.insignia(p, nivel, 1)
            run(p, texto)
        p = self.par(c)
        formato(p, despues=3)
        escribe(p, '[1|hueco]: hueco con sus opciones debajo, en bloques de color. [hueco]: lo rellenas tú.')
        p = self.par(c)
        formato(p, antes=4, despues=3)
        for clave in ('general', 'lengua', 'mates', 'como', 'artistica', 'otras', 'todos'):
            nombre, fondo, color = BLOQUES[clave]
            run(p, ' ' + nombre + ' ', b=True, color=color, fondo=fondo)
            run(p, ' ')

    def indice(self, entradas):
        p = self.par()
        formato(p, despues=10, salto=True)
        run(p, 'Índice', b=True, tam=TAM_TITULO, color=OSCURO, letra=FUENTE_TITULO)
        for texto, _ in entradas:
            p = self.par()
            formato(p, despues=4, sangria=0.6 if texto[:1] == '4' and texto.count('.') > 2 else 0)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(self.ancho), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            run(p, texto)
            run(p, '\t' + str(self.paginas.get(texto, '00')))

    def normativa(self, d):
        self.titulo(d['titulo'])
        for grupo, normas in d['grupos']:
            p = self.par()
            formato(p, antes=6, despues=4, keep=True)
            run(p, grupo, b=True, u=True, color=OSCURO)
            for n in normas:
                p = self.par()
                formato(p, sangria=0.6, colgante=0.45, despues=5, jc='j')
                run(p, '•\t')
                escribe(p, n)

    # --- apartado completo
    def apartado(self, a):
        self.titulo(a['titulo'])
        self.reglas(a['epigrafe'], a['reglas'])
        for el in a['cuerpo']:
            tipo = el[0]
            if tipo == 'plantilla':
                self.plantilla(el[1], el[2], entera=len(el) > 3 and bool(el[3]))
            elif tipo == 'hueco':
                self.hueco(el[1], el[2])
            elif tipo == 'bloques':
                for clave, items in el[1]:
                    self.bloque(clave, items)
            elif tipo == 'tabla':
                if el[1].get('titulo'):
                    self.hueco(None, el[1]['titulo'])
                self.tabla(None, el[1])
            elif tipo == 'sub':
                self.hueco(None, el[1])
            elif tipo == 'texto':
                self.texto(None, el[1], jc='j')
            elif tipo == 'lista':
                self.lista(None, el[1])
            elif tipo == 'horizontal':
                self.horizontal(el[1])
            else:
                raise ValueError('Elemento desconocido: %r' % (tipo,))
            if tipo != 'horizontal':
                self._nueva = False


APARTADOS = C1.APARTADOS + C2.APARTADOS + C5.APARTADOS
INDICE = [(C1.NORMATIVA['titulo'], C1.NORMATIVA['titulo'])] + [(a['titulo'], a['titulo']) for a in APARTADOS]


def construye(paginas=None):
    h = Hoja(paginas)
    h.portada()
    h.indice(INDICE)
    h.normativa(C1.NORMATIVA)
    for a in APARTADOS:
        h.apartado(a)
    h.doc.core_properties.title = 'Plantillas por importancia, versión 24.8'
    h.doc.core_properties.author = ''
    h.doc.save(SALIDA)


def _titulo_en(pagina, busca):
    """¿Empieza una línea de la página con el título, aunque ocupe dos líneas?"""
    lineas = [linea.strip() for linea in pagina.split('\n')]
    for i, linea in enumerate(lineas):
        if not linea or not busca.startswith(linea):
            continue
        junto, j = linea, i
        while junto != busca and j + 1 < len(lineas) and lineas[j + 1] and busca.startswith(junto + ' ' + lineas[j + 1]):
            j += 1
            junto += ' ' + lineas[j]
        if junto == busca:
            return True
    return False


def paginas_del_indice():
    """Página de cada apartado, con LibreOffice (portada, 1; índice, 2)."""
    tmp = tempfile.mkdtemp()
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', tmp, SALIDA],
                   capture_output=True, check=False)
    pdf = os.path.join(tmp, os.path.basename(SALIDA).replace('.docx', '.pdf'))
    pags = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout.split('\f')
    res = {}
    for texto, busca in INDICE:
        for k, pagina in enumerate(pags[2:], start=3):
            if _titulo_en(pagina, busca):
                res[texto] = k
                break
    return res


def main():
    construye()
    paginas = paginas_del_indice()
    construye(paginas)
    print(SALIDA)
    for texto, _ in INDICE:
        print('  ', paginas.get(texto, '¿?'), texto)


if __name__ == '__main__':
    main()
