# 1)Crie um programa em Python que solicite ao usuário que digite uma temperatura em graus Celsius.
# O programa deverá validar os dados digitados e apresentar mensagens diferentes conforme as condições abaixo.

# Tratamento das exceptions
# O programa deve aceitar apenas números inteiros.
#     Se o usuário digitar uma temperatura menor que -50, deverá apresentar um erro.
#     Se o usuário digitar uma temperatura maior que 60, deverá apresentar um erro.
#     Se o usuário digitar letras ou caracteres inválidos, deverá apresentar uma mensagem informando que  somente números são permitidos.
# Se a temperatura estiver entre -50 e 60, deverá exibir: "Temperatura válida!".
# Utilize raise para lançar uma exceção quando a temperatura estiver fora dos limites permitidos.
# Utilize try/except para tratar os erros.

try:
    temp = int(input("Digite a temperatura em Celsius: "))
    if temp < -50 or temp > 60:
        raise ValueError("A temperatura deve estar entre -50ªC e 60ªC")
    print("Temperatura registrada!")
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("Você digitou um caracter!")
    else:
        print("Erro:", erro)
