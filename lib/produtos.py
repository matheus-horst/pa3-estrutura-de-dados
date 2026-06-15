from lib.arquivos import ARQUIVO_PRODUTOS, ler_csv, gravar_linha
from lib.validacoes import ler_int, ler_float, ler_texto, ler_tipo_produto


def nome_tipo(tipo):
    if str(tipo) == "1":
        return "Bebida"
    return "Comida"


def buscar_produto(id_produto):
    produtos = ler_csv(ARQUIVO_PRODUTOS)

    for produto in produtos:
        if produto["id_produto"] == str(id_produto):
            return produto

    return None


def cadastrar_produto():
    print("\nCADASTRO DE PRODUTO")

    while True:
        id_produto = ler_int("ID do produto: ")
        if buscar_produto(id_produto) is None:
            break
        print("Já existe um produto com esse ID.")

    tipo = ler_tipo_produto()
    descricao = ler_texto("Descrição do produto: ")
    valor = ler_float("Valor unitário: ")

    produto = {
        "id_produto": id_produto,
        "id_tipo_produto": tipo,
        "descricao": descricao,
        "valor": f"{valor:.2f}"
    }

    gravar_linha(ARQUIVO_PRODUTOS, produto)
    print("Produto cadastrado com sucesso!")


def listar_produtos():
    produtos = ler_csv(ARQUIVO_PRODUTOS)

    print("\nID | TIPO | DESCRIÇÃO | VALOR UNITÁRIO")

    if len(produtos) == 0:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos:
        print(
            f'{produto["id_produto"]} | '
            f'{nome_tipo(produto["id_tipo_produto"])} | '
            f'{produto["descricao"]} | '
            f'R$ {float(produto["valor"]):.2f}'
        )
