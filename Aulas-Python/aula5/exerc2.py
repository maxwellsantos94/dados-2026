# 2)Leia a idade de uma determinada quantidade de pessoas que também deverá ser
# informada pelo usuário e diga no final quantos são de maior e menor idade.

pessoas = int(input("Digite a quantidade de pessoas: "))
maior = 0
menor = 0

for i in range(0, pessoas):
    idade = int(input(f"Digite a idade da {i}ª pessoa: "))

    if idade >= 18:
        maior += 1
    else:
        menor += 1
print(f"{maior} pessoas são de maior \n{menor} pessoas são de menor")
