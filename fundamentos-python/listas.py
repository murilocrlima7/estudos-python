frutass = ["Banana", "Maca", "Uva"]

frutas = []

letras = list("Murilo")

numeros = list(range(10))

carro = ["Ferrari", 5000000, True]

matriz = [
    ["a", 0, 3],
    [6, 7, "l"],
    [5, "d", 8]
]

matriz[0] # ["a", 0, 3]
matriz[0][0] # "a"
matriz[0][-1] # 3
matriz[-1][-1] # 8

carros = ["Byd", "Ferrari", "Maverick"]

for carro in carros:
    print(carro)

for indice, carro in enumerate(carros):
    print(f"{indice}: {carro}")



# Colocando Filtro
numeros = [599, 2000, 2006, 1531, 1231, 105, 67]
pares = []
quadrado = []

# Versão 1
for n in numeros:
    if n % 2 == 0:
        pares.append(n)

#  Versão 2
pares = [n for n in numeros if n % 2 == 0] # usando comprehension

# Modificando Valores
# Versão 1
for n in numeros:
    quadrado.append(n ** 2)

# Versão 2
quadrado = [n ** 2 for n in numeros]

# Limpar uma lista
numeros.clear()

# Copiar uma lista para uma diferente instância
quadrados2 = quadrado.copy()

# Contar quantas vezes um determinado objeto aparece na lista
cores = ["Vermelho", "Azul", "Vermelho", "Roxo"]

# print(f"Quantidade: {cores.count("Vermelho")}")

# Ordenar uma lista
cores.sort()
print("\nCores em ordem alfabetica: ")
for cor in cores:
    print(f"{cor}", end = " ")

print("\nCores em ordem alfabetica decrescente: ")
cores.sort(reverse = True)
for cor in cores:
    print(f"{cor}", end = " ")

print("\nCores em ordem de tamanho: ")
cores.sort(key = lambda x: len(x))
for cor in cores:
    print(f"{cor}", end = " ")

print("\nCores em ordem de tamanho decrescente: ")
cores.sort(key = lambda x: len(x), reverse = True)
for cor in cores:
    print(f"{cor}", end = " ")

# usando a função sorted()
cores = ["Vermelho", "Azul", "Vermelho", "Roxo"]
print("\nCores em ordem alfabetica: ") 
for cor in sorted(cores):
    print(f"{cor}", end = " ")