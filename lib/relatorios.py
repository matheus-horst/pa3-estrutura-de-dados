from datetime import datetime

from lib.arquivos import ARQUIVO_PEDIDOS, ler_csv
from lib.validacoes import ler_data


def ler_data_csv(data):
    return datetime.strptime(data, "%d/%m/%Y")


def filtrar_por_datas():
    data_inicial = ler_data("Data inicial dd/mm/aaaa: ")
    data_final = ler_data("Data final dd/mm/aaaa: ")

    if data_inicial > data_final:
        print("A data inicial não pode ser maior que a data final.")
        return []

    pedidos = ler_csv(ARQUIVO_PEDIDOS)
    filtrados = []

    for pedido in pedidos:
        try:
            data_pedido = ler_data_csv(pedido["data"])
            if data_inicial <= data_pedido <= data_final:
                filtrados.append(pedido)
        except ValueError:
            pass

    return filtrados


def faturamento_geral():
    print("\nFATURAMENTO GERAL ENTRE DATAS")

    pedidos = filtrar_por_datas()

    if len(pedidos) == 0:
        print("Não existem pedidos nesse período.")
        return

    total = 0

    for pedido in pedidos:
        total += float(pedido["valor_total"])

    print(f"FATURAMENTO DO PERÍODO: R$ {total:.2f}")


def faturamento_por_tipo():
    print("\nFATURAMENTO POR TIPO DE PRODUTO")

    pedidos = filtrar_por_datas()

    if len(pedidos) == 0:
        print("Não existem pedidos nesse período.")
        return

    total_bebida = 0
    total_lanche = 0

    for pedido in pedidos:
        if pedido["id_tipo_produto"] == "1":
            total_bebida += float(pedido["valor_total"])
        elif pedido["id_tipo_produto"] == "2":
            total_lanche += float(pedido["valor_total"])

    print(f"Bebida: R$ {total_bebida:.2f}")
    print(f"Comida: R$ {total_lanche:.2f}")
