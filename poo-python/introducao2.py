class Bicicleta:
    def __init__(self, cor, modelo, ano = 2000, valor = 0.0): # o self representa a intância do objeto criado
        print("Inicializando o objeto")
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor

    def __del__(self):
        print("Destruindo o objeto")
    
    def buzinar(self):
        print("Bibi...")

    def parar(self):
        print("Bicicleta parada")

    def correr(self):
        print("Vruuumm...")

    # def __str__(self):
    #     return f"Bicicleta: cor={self.cor}, modelo={self.modelo}, ano={self.ano}, valor={self.valor}"

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave} = {valor}' for chave, valor in self.__dict__.items()])}"



b1 = Bicicleta("Branco", "BMX", 2024, 566.49)

print(b1.cor, b1.modelo, b1.ano, b1.valor)

b1.buzinar() # Bicicleta.buzinar(b1)
b1.parar()
b1.correr()

print(b1)
