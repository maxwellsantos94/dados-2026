# 12) Criar um algoritmo para ler dois números do tipo inteiro e mostrar se um é multiplo do outro
# em qualquer ordem de digitação.

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

if num1 % num2 == 0 or num2 % num1 == 0:
    print("É multiplo!")
else:
    print("NÃO é multiplo!")
