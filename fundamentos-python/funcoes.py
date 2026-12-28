def exibir_mensagem():
    print("Hello Word!")

exibir_mensagem()

def exibir_mensagem2(nome):
    print(f"Bem Vindo {nome}")

exibir_mensagem2(input("Insira seu nome: "))

def calculos(valor1, valor2):
    soma = valor1 + valor2
    subtracao = valor1 - valor2
    multiplicacao = valor1 * valor2
    divisao = valor1 / valor2
    return soma, subtracao, multiplicacao, divisao

print(calculos(10, 2))

