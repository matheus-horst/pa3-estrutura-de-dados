from lib.arquivos import ARQUIVO_PEDIDOS, CABECALHO_PEDIDOS, ler_csv, regravar_csv
from lib.produtos import buscar_produto
from lib.validacoes import ler_int


def fechar_mesa():
    mesa = ler_int("Número da mesa para fechamento: ")

    pedidos = ler_csv(ARQUIVO_PEDIDOS)
    pedidos_mesa = []

    for pedido in pedidos:
        if pedido["mesa"] == str(mesa) and pedido["status_pedido"] == "A":
            pedidos_mesa.append(pedido)

    if len(pedidos_mesa) == 0:
        print("Essa mesa não possui pedidos em aberto.")
        return

    print(f"\nFECHAMENTO DA MESA {mesa}")
    print("Produto | Qtd | V. Unitário | V. Total")

    total_mesa = 0

    for pedido in pedidos_mesa:
        produto = buscar_produto(pedido["id_produto"])
        descricao = "Produto não encontrado"

        if produto is not None:
            descricao = produto["descricao"]

        valor_total = float(pedido["valor_total"])
        total_mesa += valor_total

        print(
            f'{descricao} | '
            f'{pedido["qtd"]} | '
            f'R$ {float(pedido["valor_unitario"]):.2f} | '
            f'R$ {valor_total:.2f}'
        )

    print(f"\nTOTAL DA MESA: R$ {total_mesa:.2f}")

    confirmar = input("Confirmar fechamento? S/N: ").strip().upper()

    if confirmar == "S":
        for pedido in pedidos:
            if pedido["mesa"] == str(mesa) and pedido["status_pedido"] == "A":
                pedido["status_pedido"] = "F"

        regravar_csv(ARQUIVO_PEDIDOS, CABECALHO_PEDIDOS, pedidos)
        print("Mesa fechada com sucesso.")
    else:
        print("Fechamento cancelado.")
