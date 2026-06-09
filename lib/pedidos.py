from datetime import datetime

from lib.arquivos import ARQUIVO_PEDIDOS, ARQUIVO_PRODUTOS, ler_csv, gravar_linha, proximo_id
from lib.produtos import listar_produtos, buscar_produto
from lib.validacoes import ler_int


def lancar_pedido():
    print("\nLANÇAR PEDIDO")

    produtos = ler_csv(ARQUIVO_PRODUTOS)
    if len(produtos) == 0:
        print("Cadastre produtos antes de lançar pedidos.")
        return

    mesa = ler_int("Número da mesa: ")

    listar_produtos()

    id_produto = ler_int("\nID do produto: ")
    produto = buscar_produto(id_produto)

    if produto is None:
        print("Produto não encontrado.")
        return

    while True:
        quantidade = ler_int("Quantidade: ")
        if quantidade > 0:
            break
        print("A quantidade deve ser maior que zero.")

    valor_unitario = float(produto["valor"])
    valor_total = valor_unitario * quantidade

    pedido = {
        "id_pedido": proximo_id(ARQUIVO_PEDIDOS, "id_pedido"),
        "data": datetime.now().strftime("%d/%m/%Y"),
        "mesa": mesa,
        "id_produto": produto["id_produto"],
        "id_tipo_produto": produto["id_tipo_produto"],
        "qtd": quantidade,
        "valor_unitario": f"{valor_unitario:.2f}",
        "valor_total": f"{valor_total:.2f}",
        "status_pedido": "A"
    }

    gravar_linha(ARQUIVO_PEDIDOS, pedido)

    print("Pedido lançado com sucesso!")
    print(f"Total do item: R$ {valor_total:.2f}")
