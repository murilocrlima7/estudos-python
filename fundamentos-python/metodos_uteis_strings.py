txt = "ArroZ"

print(txt)           #normal
print(txt.upper())   #maiúsculo
print(txt.lower())   #minúsculo
print(txt.title())   #primeira letra em maiúsculo

txt = " Prego "
print(txt.strip())    #remove os espeços em branco
print(txt.lstrip())   #remove os espeços em branco da esquerda
print(txt.rstrip())   #remove os espeços em branco da direita

txt = "Relogio"
print(txt.center(10, "@"))   #redefine o tamanho da string, dando a opção de qual caractere escolher para preencher esses espaços
print("-".join(txt))         #define como cada letra da string será separada




