# verificar-tarja

Confere se as tarjas pretas de um PDF escondem mesmo o texto.

Uma tarja feita com a ferramenta de desenho, ou com uma marcação de tarja que
não foi aplicada, deixa o texto original dentro do arquivo. Ele some da tela,
mas continua selecionável, pesquisável e fácil de extrair. Este script aponta
as páginas onde isso acontece, antes que o documento seja publicado ou enviado.

## Como usar

```bash
pip install pymupdf
python verificar_tarja.py documento.pdf
```

Exemplo de saída:

```
documento.pdf: página 2: 3 palavra(s) legível(is) sob retângulo desenhado.

ATENÇÃO: 1 tarja(s) com texto recuperável. A informação continua no arquivo.
```

O código de saída é 1 quando há texto sob tarja, o que permite usar o script
em rotinas automáticas antes de publicar documentos.

## O que o script verifica

- Retângulos escuros preenchidos desenhados sobre o texto.
- Marcações de tarja que ficaram pendentes e não foram aplicadas.

Ele não verifica texto dentro de imagens (documentos digitalizados) nem
metadados do arquivo.

## Tarjar sem esse risco

O [Mavendoc](https://www.maven.com.br) encontra nomes, CPFs, endereços e outros
dados nos documentos, inclusive digitalizados, e aplica a tarja de forma
definitiva: o texto sai do arquivo, não fica só coberto.

## Licença

MIT
