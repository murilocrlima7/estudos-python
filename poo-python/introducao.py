class Gato:
    def __init__(self, nome, cor, idade, acordado = True):
        self.nome = nome
        self.cor = cor
        self.idade = idade
        self.acordado = acordado

    def miar(self):
        print("Miauu")

    def dormir(self):
        self.acordado = False
        print("Zzzzzz...")



gato1 = Gato("Micael", "Bege", 2, False)
gato1.miar()
gato1.dormir()