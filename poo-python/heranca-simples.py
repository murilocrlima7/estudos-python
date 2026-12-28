class Veiculo:
    def __init__(self, cor, placa, numero_rodas):
        self.cor = cor
        self.placa = placa
        self.nuemro_rodas = numero_rodas

    def ligar_motor(self):
        print("Ligando motor...")
        

class Motocicleta(Veiculo):
    pass

class Carro(Veiculo):
    pass

class Caminhao(Veiculo):
    def __init__(self, cor, placa, numero_rodas, carregado = False):
        super().__init__(cor, placa, numero_rodas) # Serve para herdar os atributos da classe base
        self.carregado = carregado

    def estar_carregado(self):
        print(f"{"Sim," if self.carregado else "Não"} estou carregado")
    


# moto = Motocicleta("Azul", "FFGR", 2)
# moto.ligar_motor()

carro = Carro("Amarelo", "KKHF", 4)
carro.ligar_motor()
# carro.estar_carregado() Não funciona

caminhao = Caminhao("Vermelho", "JDAS", 8, True)
caminhao.ligar_motor()
caminhao.estar_carregado()