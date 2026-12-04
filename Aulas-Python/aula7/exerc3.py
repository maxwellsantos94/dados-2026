# 3)Ler uma lista de 10 números e mostre-os na ordem invertida.

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]

numeros.sort(reverse=True)
print(numeros)


## OU


# numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]

# for i in range(len(numeros) - 1, -1, -1):
#     print(numeros[i])


## OU


numeros = []

for numero in range(10):
    num = int(input("Digite um número: "))
    numeros.append(num)

print(numeros)