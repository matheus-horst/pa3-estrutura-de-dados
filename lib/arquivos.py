import csv
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PASTA_DADOS = os.path.join(BASE_DIR, "dados")
ARQUIVO_PRODUTOS = os.path.join(PASTA_DADOS, "produtos.csv")
ARQUIVO_PEDIDOS = os.path.join(PASTA_DADOS, "pedidos.csv")

CABECALHO_PRODUTOS = ["id_produto", "id_tipo_produto", "descricao", "valor"]
CABECALHO_PEDIDOS = [
    "id_pedido", "data", "mesa", "id_produto", "id_tipo_produto",
    "qtd", "valor_unitario", "valor_total", "status_pedido"
]


def criar_arquivos():
    if not os.path.exists(PASTA_DADOS):
        os.makedirs(PASTA_DADOS)

    arquivos = {
        ARQUIVO_PRODUTOS: CABECALHO_PRODUTOS,
        ARQUIVO_PEDIDOS: CABECALHO_PEDIDOS
    }

    for caminho, cabecalho in arquivos.items():
        if not os.path.exists(caminho):
            with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
                writer = csv.writer(arquivo)
                writer.writerow(cabecalho)


def limpar_linha(linha):
    linha_limpa = {}

    for chave, valor in linha.items():
        if chave is not None:
            chave_limpa = chave.replace("\ufeff", "").strip()
            linha_limpa[chave_limpa] = valor

    return linha_limpa


def ler_csv(caminho):
    criar_arquivos()
    with open(caminho, "r", newline="", encoding="utf-8-sig") as arquivo:
        reader = csv.DictReader(arquivo)
        linhas = []

        for linha in reader:
            linhas.append(limpar_linha(linha))

        return linhas


def gravar_linha(caminho, linha):
    criar_arquivos()
    with open(caminho, "a", newline="", encoding="utf-8") as arquivo:
        campos = linha.keys()
        writer = csv.DictWriter(arquivo, fieldnames=campos)
        writer.writerow(linha)


def regravar_csv(caminho, cabecalho, linhas):
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=cabecalho)
        writer.writeheader()
        writer.writerows(linhas)


def proximo_id(caminho, campo):
    linhas = ler_csv(caminho)
    maior = 0

    for linha in linhas:
        if campo in linha and linha[campo].isdigit():
            maior = max(maior, int(linha[campo]))

    return maior + 1