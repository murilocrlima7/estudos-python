class Animal: # Classe Base
    def __init__(self, num_patas):
        self.num_patas = num_patas

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave} = {valor}' for chave, valor in self.__dict__.items()])}"



class Mamifero(Animal):
    def __init__(self, cor_pelo, **kw):
        super().__init__(**kw)
        self.cor_pelo = cor_pelo



class Ave(Animal):
    def __init__(self, cor_bico, **kw):
        super().__init__(**kw)
        self.cor_bico = cor_bico

# OBS: a utilizaçaõ de **kw é para passar os argumentos da classe base para a classe filha, 
# evitando a necessidade de repetir os parâmetros do construtor da classe base na classe filha. 
# Isso é especialmente útil em herança múltipla, onde uma classe filha pode herdar de várias classes 
# base com diferentes parâmetros.



class Cachorro(Mamifero):
    pass


class Ornitorrinco(Mamifero, Ave):
    pass


# dog = Cachorro(4, "Caramelo")

# A passagem de argumentos nomeados é necessária para evitar ambiguidade na herança múltipla, pois tanto 
# a classe Mamifero quanto a classe Ave possuem o atributo num_patas.
ornitorrinco = Ornitorrinco(num_patas=2, cor_pelo="Verde", cor_bico="Laranja") 
print(ornitorrinco)