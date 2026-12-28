NOTA_DE_APROVACAO = 60
NOTA_PARA_RECUPERACAO = 45
nota = float(input("Digite a nota do aluno: "))

if nota >= NOTA_DE_APROVACAO:
    print("Aluno Aprovado")
elif nota >= NOTA_PARA_RECUPERACAO:
    print("Aluno de recuperacao")
else:
    print("Aluno reprovado")

#if ternário com aninhamento
print("Excelente nota" if nota >= 80 else "Nota ok" if nota >= 60 else "Nota ruim")