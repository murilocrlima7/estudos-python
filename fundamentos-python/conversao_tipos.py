numero_inteiro = 10
numero_flutuante = 6.7
palavra = "Strogonof"
palavra_numero_flutuante = "10.670"

print(numero_flutuante, 
      type(numero_flutuante))   
print(int(numero_flutuante), 
      type(int(numero_flutuante)))            #transformando de float para int

print(palavra_numero_flutuante, 
      type(palavra_numero_flutuante))
print(float(palavra_numero_flutuante), 
      type(float(palavra_numero_flutuante)))  #transformando de sttring para float

print(10 / 3)
print(10 // 3)              #também é possível converter desse jeito

#saídas formatadads
preco = 2.50
mes_validade = 8
ano_validade = 2026
print(f"Preco: R$ {preco} | Validade: {mes_validade}/{ano_validade}")


