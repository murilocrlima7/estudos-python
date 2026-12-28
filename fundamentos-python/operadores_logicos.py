saldo = 5200
limite = 2000
saque = 500

#operador 'e'
print((saque <= saldo) and (saque <= limite))

#operador 'ou'
print((saque <= saldo) or (saque <= limite))

#negação
print(not(saque <= saldo))