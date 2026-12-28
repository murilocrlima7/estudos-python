# #texto = str(input("Digite um texto: "))
# texto = "oi"

# VOGAIS = ['A', 'E', 'I', 'O', 'U']

# #percorrendo uma string letra por letra
# for letra in texto:
#     print(letra, end="")

# print("")

# #imprimindo as vogais presentes no texto
# for letra in texto:
#     if letra.upper() in VOGAIS:
#         print(letra.upper(), end = "")

# print("")

# #printa os valores começando em 0, até menor que 11, em um intervalo de 2
# for num in range(0, 11, 2):
#     print(num, end = " ")

# #obs: no método range(), o único argumento obrigatório é o do valor final, ou seja, range(5) = range(0, 5, 1)
# #imitando o for em C: for(int i=0; i<5; i++) = for num in range(0, 5, 1)

# print("\nValores do while: ", end = " ")
# i=1
# while i <= 10:
#     print(i, end = " ")
#     i += 1


i = 0
#printa todos os números pares
while i <= 100:
    if i%2 != 0:
        i += 1
        continue
    print(i, end = " ")
    i += 1

