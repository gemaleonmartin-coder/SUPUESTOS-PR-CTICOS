"""Cuenta las palabras del cuerpo de uno o varios .docx, como el contador de Word (sin el pie de página).

Uso: python3 scripts/contar_palabras_docx.py supuestos/*.docx
"""
import re
import sys
import zipfile

for ruta in sys.argv[1:]:
    xml = zipfile.ZipFile(ruta).read('word/document.xml').decode('utf-8')
    palabras = 0
    for parrafo in re.findall(r'<w:p[ >].*?</w:p>', xml, flags=re.S):
        texto = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', parrafo))
        palabras += len(texto.split())
    print(f'{palabras} palabras · {ruta.split("/")[-1]}')
