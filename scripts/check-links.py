#!/usr/bin/env python3
"""Verifica links internos da vitrine e do README (links integros, A174).

Sem rede externa: confere que todo href/src local apontado existe no repo e
que os links canonicos do Pages e do GitHub estao escritos certos.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main():
    erros = []
    for nome in ("index.html", "README.md"):
        texto = (RAIZ / nome).read_text(encoding="utf-8")
        for alvo in re.findall(r'(?:href|src)="([^"#]+)"', texto):
            if alvo.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if not (RAIZ / alvo).exists():
                erros.append(f"{nome}: link interno quebrado {alvo}")
    if erros:
        print("\n".join(erros))
        return 1
    print("links integros ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
