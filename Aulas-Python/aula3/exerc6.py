# 6) Faça um programa para que leia a idade e o nome de um jogador de futebol.
# Categorias:
# De 10-17: categorias de base
# 18-40: profissional
# acima de 40: master
# abaixo de 10: escolinha
# A resposta deverá ser conforme exemplo abaixo:
# Entrada:
# nome: João
# idade: 30
# Categoria: Profissional

nome = input("Digite o nome do jogador: ")
idade = int(input("Digite a idade do jogador: "))

if idade >= 10 and idade <= 17:
    print("Categoria de base")
elif idade >= 18 and idade <= 40:
    print("Profissional")
elif idade > 40:
    print("Master")
else:
    print("Escolinha")





# # 6) Criar um algoritmo para ler um tempo em segundos e fazer a impressão no console no seguinte formato:

# # hora:minuto:segundos

# segundos = int(input("Digite o tempo em segundos: "))

# hora = segundos // 3600
# minuto = (segundos % 3600) // 60
# segundo = segundos % 60

# print(f"{hora:02d}:{minuto:02d}:{segundo:02d}")
