# 1)Analise a tupla
# numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
# Faça um programa que informe:
# Quantidade de elementos:
# Maior número:
# Menor número:
# Soma:
# Média:
# Quantidade de pares:
# Quantidade de ímpares:
# Quantidade de números maiores que 20:
# Quantidade de números menores que 10:


numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

quantidade = len(numeros)
maior = max(numeros)
menor = min(numeros)
soma = sum(numeros)
media = soma / quantidade

pares = sum(1 for n in numeros if n % 2 == 0)
impares = sum(1 for n in numeros if n % 2 != 0)

maiores_20 = sum(1 for n in numeros if n > 20)
menores_10 = sum(1 for n in numeros if n < 10)

print("Quantidade de elementos:", quantidade)
print("Maior número:", maior)
print("Menor número:", menor)
print("Soma:", soma)
print("Média:", media)
print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)
print("Quantidade de números maiores que 20:", maiores_20)
print("Quantidade de números menores que 10:", menores_10)
