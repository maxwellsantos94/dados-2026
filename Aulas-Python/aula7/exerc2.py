# 2) Escreva um programa que remova todos os elementos ímpares de uma lista.

numeros = [1, 2, 3, 4, 5, 6, 7, 9, 0]

for numero in numeros:
    if numero % 2 != 0:
        numeros.remove(numero)
print(numeros)

## OU

# numeros = [1, 2, 3, 4, 5, 6, 7, 9, 0]

# pares = []

# for numero in numeros:
#     if numero % 2 == 0:
#         pares.append(numero)

# print(pares)
