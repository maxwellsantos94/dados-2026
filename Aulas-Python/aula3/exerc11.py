# 11) Faça um algoritmo que leia a idade de uma pessoa e de acordo com a idade exiba a seguintes mensagens:
# Menor que 16 anos - não pode votar
# Entre 16 e 18 anos e maior que 70 anos - voto opcional
# Entre 18 e 70 anos - voto obrigatório

idade = int(input("Digite sua idade: "))

if idade < 16:
    print("Não pode votar")
elif idade >= 16 and idade < 18 or idade > 70:
    print("Voto opcional")
else:
    print("Voto obrigatório")
