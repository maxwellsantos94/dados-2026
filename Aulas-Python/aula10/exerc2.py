# Faça um programa para imprimir:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# ...
# 1 2 3 4 5 ... n-2 n-1 n
# Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.


def imprimir_sequencia(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


n = int(input("Digite o número inteiro: "))
imprimir_sequencia(n)
