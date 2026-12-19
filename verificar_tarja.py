#!/usr/bin/env python3
"""
verificar-tarja: confere se as tarjas de um PDF escondem mesmo o texto.

Muita tarja é só um retângulo preto desenhado por cima da página. O texto
continua no arquivo e qualquer pessoa consegue copiar, buscar ou extrair.
Este script procura retângulos escuros preenchidos (e anotações de tarja
não aplicadas) e avisa quando há texto embaixo deles.

Uso:
    pip install pymupdf
    python verificar_tarja.py documento.pdf [outro.pdf ...]

Saída: uma linha por ocorrência e um resumo. Código de saída 1 quando
encontra texto sob tarja, 0 quando não encontra.

Licença MIT. Mantido pela Maven (https://www.maven.com.br).
"""
import sys
import pymupdf

LIMITE_ESCURO = 0.25   # cor de preenchimento até 25% de brilho conta como tarja
AREA_MINIMA = 20.0     # ignora traços e linhas finas (em pontos quadrados)


def eh_escuro(cor):
    if not cor:
        return False
    return (sum(cor) / len(cor)) <= LIMITE_ESCURO


def tarjas_da_pagina(pagina):
    retangulos = []
    for desenho in pagina.get_drawings():
        if desenho.get("fill") is None or not eh_escuro(desenho["fill"]):
            continue
        r = desenho["rect"]
        if r.get_area() >= AREA_MINIMA:
            retangulos.append(("retângulo desenhado", r))
    for anot in pagina.annots() or []:
        if anot.type[0] == pymupdf.PDF_ANNOT_REDACT:
            retangulos.append(("marcação de tarja não aplicada", anot.rect))
    return retangulos


def verificar(caminho):
    achados = []
    with pymupdf.open(caminho) as doc:
        for numero, pagina in enumerate(doc, start=1):
            tarjas = tarjas_da_pagina(pagina)
            if not tarjas:
                continue
            palavras = pagina.get_text("words")
            for tipo, r in tarjas:
                escondidas = [p[4] for p in palavras
                              if pymupdf.Rect(p[:4]).intersects(r)]
                if escondidas:
                    achados.append((numero, tipo, len(escondidas)))
    return achados


def main(args):
    if not args:
        print(__doc__)
        return 2
    total = 0
    for caminho in args:
        achados = verificar(caminho)
        total += len(achados)
        if not achados:
            print(f"{caminho}: nenhum texto encontrado sob tarjas.")
            continue
        for pagina, tipo, qtd in achados:
            print(f"{caminho}: página {pagina}: {qtd} palavra(s) legível(is) "
                  f"sob {tipo}.")
    if total:
        print(f"\nATENÇÃO: {total} tarja(s) com texto recuperável. "
              "A informação continua no arquivo.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
