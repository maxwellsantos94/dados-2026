# 5)Faça um programa que receba a temperatura média de cada mês do ano e armazene-as em uma lista. Em seguida, calcule a média anual
# das temperaturas e mostre a média calculada juntamente com todas as temperaturas acima da média anual, e em que mês elas ocorreram
# (mostrar o mês por extenso: 1 – Janeiro, 2 – Fevereiro, . . . ).

meses = [
    "Janeiro",
    "Fevereiro",
    "Março",
    "Abril",
    "Maio",
    "Junho",
    "Julho",
    "Agosto",
    "Setembro",
    "Outubro",
    "Novembro",
    "Dezembro",
]

temperaturas = []

# Recebendo as temperaturas
for mes in meses:
    temperatura = float(input(f"Digite a temperatura média de {mes}: "))
    temperaturas.append(temperatura)

# Calculando a média anual
media = sum(temperaturas) / len(temperaturas)

print(f"\nMédia anual: {media:.2f}°C")

# Mostrando temperaturas acima da média
print("\nTemperaturas acima da média anual:")

for i in range(len(temperaturas)):
    if temperaturas[i] > media:
        print(f"{meses[i]}: {temperaturas[i]}°C")
