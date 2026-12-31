# -*- coding: utf-8 -*-
"""Revisa, ANTES de subir a KDP, que ningún texto quede fuera del margen seguro.

Uso:
    python revisar_margenes.py Interior.pdf [margen_en_pulgadas=0.375]

En Mérida el previsualizador de KDP rechazó la página 5 porque el consejo de colorear
quedaba por debajo del margen. Este script repite esa revisión: cada letra debe quedar
al menos a 0,375 in del borde de CORTE (no del borde del sangrado).

- Páginas impares: el sangrado está a la derecha  -> corte en x = 0 .. 8,27
- Páginas pares:   el sangrado está a la izquierda -> corte en x = 0,125 .. 8,395
- Arriba y abajo: 0,125 in de sangrado en ambos lados.
"""
import sys
import pdfplumber

TW, TH, B = 8.27, 11.69, 0.125


def check(path, margin=0.375):
    bad = []
    with pdfplumber.open(path) as pdf:
        for n, page in enumerate(pdf.pages, 1):
            x0 = B if n % 2 == 0 else 0.0
            left, right = (x0 + margin) * 72, (x0 + TW - margin) * 72
            top, bottom = (B + margin) * 72, (B + TH - margin) * 72
            out = [ch for ch in page.chars if ch['text'].strip() and (
                ch['x0'] < left - 0.5 or ch['x1'] > right + 0.5 or ch['top'] < top - 0.5 or ch['bottom'] > bottom + 0.5)]
            if out:
                txt = ''.join(ch['text'] for ch in out)[:60]
                bad.append((n, len(out), txt))
    if bad:
        print('PROBLEMAS DE MARGEN:')
        for n, k, t in bad:
            print(f'  página {n}: {k} letras fuera del margen -> "{t}"')
        return False
    print(f'OK: todo el texto está a más de {margin} in del corte en las {n} páginas.')
    return True


if __name__ == '__main__':
    ok = check(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 0.375)
    sys.exit(0 if ok else 1)
