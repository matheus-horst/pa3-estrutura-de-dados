from lib.validacoes import ler_int


def linha():
    print("=" * 45)


def cabecalho(texto):
    linha()
    print(texto.center(45))
    linha()


def menu_principal():
    cabecalho("SISTEMA DA CHURRASCARIA")
    print("1 - Produto")
    print("2 - Pedidos")
    print("3 - Relatórios")
    print("4 - Sair")
    linha()
    return ler_int("Escolha uma opção: ")


def menu_produtos():
    cabecalho("PRODUTO")
    print("1 - Cadastro de produto")
    print("2 - Listagem de produto")
    print("3 - Voltar ao menu principal")
    linha()
    return ler_int("Escolha uma opção: ")


def menu_pedidos():
    cabecalho("PEDIDOS")
    print("1 - Lançar pedido")
    print("2 - Fechamento de mesa")
    print("3 - Voltar ao menu principal")
    linha()
    return ler_int("Escolha uma opção: ")


def menu_relatorios():
    cabecalho("RELATÓRIOS")
    print("1 - Faturamento geral entre datas")
    print("2 - Faturamento por tipo de produto")
    print("3 - Voltar ao menu principal")
    linha()
    return ler_int("Escolha uma opção: ")
