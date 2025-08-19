# Ferramenta de Rotação de Páginas PDF
Esta ferramenta Python permite rotacionar páginas específicas de um arquivo PDF e salvar o resultado em um novo arquivo
## Requisitos
* Python 3.x
* Biblioteca `PyPDF2`
## Instalação
Para instalar a biblioteca `PyPDF2`, execute o comando:
~~~ bash
pip install PyPDF2
~~~

## Uso
~~~ bash
python pdf_rotator.py <arquivo_pdf_entrada> <arquivo_pdf_saida> --pages <paginas> --angle <angulo>
~~~

### Argumentos:
* `<arquivo_pdf_entrada>`: Caminho para o PDF original.
* `<arquivo_pdf_saida>`: Caminho para o PDF com as páginas rotacionadas.
* `--pages <paginas>`: **Obrigatório**. Número das páginas a serem rotacionadas, separados por vírgula (ex: 1,3,5). As páginas são numeradas a partir do 1.
* `--angle <angulo>`: **Opcional** Ângulo de rotação em graus. Opções válidas: `90`, `180`, `270`. O padrão é 90.

### Exemplos:
1. Rotacionar a página 2 em 90 graus:
~~~ bash
python pdf_rotator.py relatorio.pdf relatorio_rotacionado.pdf --pages 2 --angle 90
~~~

2. Rotacionar as páginas 1, 3 e 5 em 180 graus:
~~~ bash
python pdf_rotator.py relatorio.pdf relatorio_rotacionado.pdf --pages "1,3,5" --angle 180
~~~


