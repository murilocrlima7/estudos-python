set([1, 2, 3, 4, 2, 5, 3]) # {1, 2, 3, 4, 5}

set("abacaxi") # {'a', 'b', 'c', 'x', 'i'} 

set(("palio", "gol", "celta", "gol")) # {'palio', 'gol', 'celta'}

numeros = {1, 2, 3, 4, 5}
numeros = list(numeros) # [1, 2, 3, 4, 5]
print(numeros[0])

# Métodos
conjunto_a = {1, 2}
conjunto_b = {2, 3}

conjunto_a.union(conjunto_b) # {1, 2, 3}

conjunto_a.intersection(conjunto_b) # {2}

conjunto_a.symmetric_difference(conjunto_b) # {1, 3}

conjunto_a = {1, 2, 5}
conjunto_b = {2, 3, 1, 4, 5}
conjunto_c = {0, 1}

conjunto_a.issubset(conjunto_b) # True
conjunto_b.issubset(conjunto_a) # False

conjunto_a.issuperset(conjunto_b) # False
conjunto_b.issuperset(conjunto_a) # True

conjunto_a.isdisjoint(conjunto_b) # False
conjunto_a.isdisjoint(conjunto_c) # True

valores = {1, 2}
valores.add(3) # {1, 2, 3}
valores.discard(2) # {1, 3}

