nome = "Julio"
idade = 18
saldo = 67.8965

dados = {"nome": "Julio", "idade": 18}

print("Nome: %s | Idade: %d" % (nome, idade))
print("Nome: {} | Idade: {}".format(nome, idade))
print("Nome: {1} | Idade: {0}".format(idade, nome))
print("Nome: {name} | Idade: {age}".format(name = nome, age = idade))
print("Nome: {nome} | Idade: {idade}".format(**dados))
print(f"Nome: {nome} | Idade: {idade} | Saldo: {saldo:.2f}")
