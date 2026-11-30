# Leia um número e retorne como resposta se ele é positivo, negativo ou zero.

num = int(input("Digite um número: "))

if num == 0:
    print("Zero")
elif num >= 1:
    print("Positivo")
else:
    print("Negativo")