nome = input("Digite seu nome: ")
sobrenome = input("Digite seu sobrenome: ")

#Função print
print(f"ola {nome} {sobrenome}!")                 #saída formatada
print(f"ola {nome} {sobrenome}!", end = "...\n")  #adiciona um texto no final da mnsg principal
print(nome, sobrenome, sep = "_")                 #adiciona um separados entre os termos


