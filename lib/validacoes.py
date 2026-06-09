from datetime import datetime


def ler_int(texto):
    while True:
        try:
            numero = int(input(texto))
            return numero
        except ValueError:
            print("Digite apenas números inteiros.")


def ler_float(texto):
    while True:
        try:
            valor = float(input(texto).replace(",", "."))
            if valor > 0:
                return valor
            print("O valor deve ser maior que zero.")
        except ValueError:
            print("Digite um valor válido.")


def ler_texto(texto):
    while True:
        valor = input(texto).strip()
        if valor != "":
            return valor
        print("Esse campo não pode ficar vazio.")


def ler_tipo_produto():
    while True:
        tipo = ler_int("Tipo do produto 1-Bebida / 2-Lanche: ")
        if tipo == 1 or tipo == 2:
            return tipo
        print("Tipo inválido. Use 1 para Bebida ou 2 para Lanche.")


def ler_data(texto):
    while True:
        data = input(texto).strip()
        try:
            return datetime.strptime(data, "%d/%m/%Y")
        except ValueError:
            print("Data inválida. Use o formato dd/mm/aaaa.")
