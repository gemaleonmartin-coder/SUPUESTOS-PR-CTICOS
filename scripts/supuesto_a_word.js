// Convierte un supuesto en Markdown (supuestos/*.md) a Word: A4, Arial 11, justificado,
// «Página X de Y» al pie. Termina antes de «## BORRADOR», así que el Word solo lleva el supuesto.
// Uso: node scripts/supuesto_a_word.js supuestos/tema18-....md supuestos/Supuesto_Tema18_....docx
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, Table, TableRow,
  TableCell, WidthType, ShadingType, BorderStyle, LevelFormat, Footer, PageNumber,
} = require('docx');

const [, , inPath, outPath] = process.argv;
const lines = fs.readFileSync(inPath, 'utf8').split('\n');

const FONT = 'Arial';
const CONTENT_WIDTH = 11906 - 2 * 1418; // A4 menos márgenes de 2,5 cm

function runs(text, base = {}) {
  const parts = text.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/).filter(Boolean);
  return parts.map((p) => {
    if (p.startsWith('**') && p.endsWith('**')) return new TextRun({ text: p.slice(2, -2), bold: true, ...base });
    if (p.startsWith('*') && p.endsWith('*') && p.length > 2) return new TextRun({ text: p.slice(1, -1), italics: true, ...base });
    return new TextRun({ text: p, ...base });
  });
}

const body = (text) => new Paragraph({
  alignment: AlignmentType.JUSTIFIED,
  spacing: { after: 140, line: 288 },
  children: runs(text),
});

const children = [];
let inIndex = false;
let inRefs = false;
let table = null;

function flushTable() {
  if (!table) return;
  const widths = [3400, CONTENT_WIDTH - 3400];
  const border = { style: BorderStyle.SINGLE, size: 4, color: 'BFBFBF' };
  const borders = { top: border, bottom: border, left: border, right: border };
  const rows = table.map((cells, i) => new TableRow({
    tableHeader: i === 0,
    children: cells.map((c, j) => new TableCell({
      width: { size: widths[j], type: WidthType.DXA },
      borders,
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      shading: i === 0 ? { type: ShadingType.CLEAR, fill: 'E7E6E6', color: 'auto' } : undefined,
      children: [new Paragraph({ spacing: { after: 0 }, children: runs(c, { size: 19, bold: i === 0 }) })],
    })),
  }));
  children.push(new Table({ width: { size: CONTENT_WIDTH, type: WidthType.DXA }, columnWidths: widths, rows }));
  children.push(new Paragraph({ spacing: { after: 120 }, children: [] }));
  table = null;
}

for (let i = 0; i < lines.length; i++) {
  const raw = lines[i];
  const line = raw.trimEnd();
  if (!line.trim()) continue;
  if (line.startsWith('## BORRADOR')) break;

  if (line.startsWith('|')) {
    const cells = line.split('|').slice(1, -1).map((c) => c.trim());
    if (cells.every((c) => /^-+$/.test(c))) continue;
    (table = table || []).push(cells);
    continue;
  }
  flushTable();

  if (line === '---') continue;
  if (line.startsWith('# ')) {
    children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: runs(line.slice(2)) }));
    continue;
  }
  if (line.startsWith('## ')) {
    inIndex = false;
    const h = line.slice(3);
    if (h === 'TEXTO PARA EL EXAMEN') continue;
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(h) }));
    continue;
  }
  if (line.startsWith('#### ')) {
    inIndex = false;
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(line.slice(5)) }));
    continue;
  }
  if (line.startsWith('### ')) {
    inIndex = false;
    inRefs = /REFERENCIAS/i.test(line);
    children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(line.slice(4)) }));
    continue;
  }
  if (line.startsWith('> ')) {
    children.push(new Paragraph({
      alignment: AlignmentType.JUSTIFIED,
      spacing: { before: 120, after: 200, line: 276 },
      indent: { left: 200, right: 200 },
      shading: { type: ShadingType.CLEAR, fill: 'F2F2F2', color: 'auto' },
      border: { left: { style: BorderStyle.SINGLE, size: 18, color: '7F7F7F', space: 6 } },
      children: runs(line.slice(2), { size: 20 }),
    }));
    continue;
  }
  if (line === '**ÍNDICE**') {
    inIndex = true;
    children.push(new Paragraph({ spacing: { before: 120, after: 80 }, children: runs(line) }));
    continue;
  }
  if (line.startsWith('**SUPUESTO N.º')) {
    children.push(new Paragraph({ spacing: { after: 200 }, children: runs(line, { size: 24 }) }));
    continue;
  }
  if (inIndex) {
    const depth = raw.match(/^\s*/)[0].length;
    const text = line.trim().replace(/^- /, '');
    children.push(new Paragraph({ spacing: { after: 40 }, indent: { left: depth >= 5 ? 1100 : depth >= 3 ? 550 : 0 }, children: runs(text) }));
    continue;
  }
  const bullet = raw.match(/^(\s*)- (.*)$/);
  if (bullet) {
    children.push(new Paragraph({
      numbering: { reference: 'bullets', level: bullet[1].length >= 2 ? 1 : 0 },
      alignment: AlignmentType.JUSTIFIED,
      spacing: { after: 80, line: 276 },
      children: runs(bullet[2]),
    }));
    continue;
  }
  const numbered = raw.match(/^(\s*)(\d+)\. (.*)$/);
  if (numbered) {
    children.push(new Paragraph({
      alignment: AlignmentType.JUSTIFIED,
      spacing: { after: 80, line: 276 },
      indent: { left: numbered[1].length >= 2 ? 980 : 360, hanging: 360 },
      children: [new TextRun(`${numbered[2]}. `), ...runs(numbered[3])],
    }));
    continue;
  }
  if (inRefs && !line.startsWith('**')) {
    // Referencias en APA 7: alineadas a la izquierda y con sangría francesa.
    children.push(new Paragraph({ alignment: AlignmentType.LEFT, spacing: { after: 100, line: 276 }, indent: { left: 567, hanging: 567 }, children: runs(line) }));
    continue;
  }
  children.push(body(line));
}
flushTable();

const heading = (size, before, after, outlineLevel) => ({
  run: { font: FONT, size, bold: true, color: '1F1F1F' },
  paragraph: { spacing: { before, after }, keepNext: true, keepLines: true, outlineLevel },
});

const doc = new Document({
  creator: 'Supuestos prácticos',
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 30, bold: true }, paragraph: { spacing: { before: 0, after: 200 }, alignment: AlignmentType.CENTER, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...heading(26, 240, 140, 0) },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...heading(23, 260, 120, 1) },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...heading(22, 200, 100, 2) },
    ],
  },
  numbering: {
    config: [{
      reference: 'bullets',
      levels: [
        { level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360, hanging: 260 } } } },
        { level: 1, format: LevelFormat.BULLET, text: '◦', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 260 } } } },
      ],
    }],
  },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1418, bottom: 1418, left: 1418, right: 1418 } } },
    footers: {
      default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
        new TextRun({ children: ['Página ', PageNumber.CURRENT, ' de ', PageNumber.TOTAL_PAGES], size: 18, color: '7F7F7F' }),
      ] })] }),
    },
    children,
  }],
});

Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(outPath, buf); console.log('OK', outPath); });
