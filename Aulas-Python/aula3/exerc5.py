# 5) Implemente um programa que considera as seguintes opções para determinar se o usuário usará a
# fila preferencial ou a fila comum.
# O usuário usa a fila preferencial caso :
# ● Possui mais de 65 anos : Usa fila preferencial
# ● É deficiente físico : Usa fila preferencial
# ● É gestante : Usa fila preferencial
# O programa recebe como entrada nome, a idade, e a condição especial do usuário, se houver.
# Exemplo de entrada: Maria, 22, deficiente
# Saída esperada: Fila preferencial

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
condicao = input("Possui alguma condição especial? (S/N): ").lower()

if idade >= 65 or condicao == "s":
    print("Fila preferencial")
else:
    print("Fila comum")
