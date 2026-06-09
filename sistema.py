from lib.arquivos import criar_arquivos
from lib.interface import *
from lib.produtos import cadastrar_produto, listar_produtos
from lib.pedidos import lancar_pedido
from lib.fechamento import fechar_mesa
from lib.relatorios import faturamento_geral, faturamento_por_tipo


criar_arquivos()

while True:
    opcao = menu_principal()

    if opcao == 1:
        while True:
            opcao_produto = menu_produtos()

            if opcao_produto == 1:
                cadastrar_produto()
            elif opcao_produto == 2:
                listar_produtos()
            elif opcao_produto == 3:
                break
            else:
                print("Opção inválida.")

    elif opcao == 2:
        while True:
            opcao_pedido = menu_pedidos()

            if opcao_pedido == 1:
                lancar_pedido()
            elif opcao_pedido == 2:
                fechar_mesa()
            elif opcao_pedido == 3:
                break
            else:
                print("Opção inválida.")

    elif opcao == 3:
        while True:
            opcao_relatorio = menu_relatorios()

            if opcao_relatorio == 1:
                faturamento_geral()
            elif opcao_relatorio == 2:
                faturamento_por_tipo()
            elif opcao_relatorio == 3:
                break
            else:
                print("Opção inválida.")

    elif opcao == 4:
        cabecalho("SISTEMA ENCERRADO")
        print("Obrigado por utilizar o sistema.")
        break

    else:
        print("Opção inválida.")
