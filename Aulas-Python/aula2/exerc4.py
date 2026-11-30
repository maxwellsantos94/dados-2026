# 4) Criar um algoritmo que leia dois números inteiros e imprima a seguinte saída:

# Dividendo, Divisor, Quociente e Resto

dividendo = int(input("Digite o primeiro número (dividendo): "))
divisor = int(input("Digite o segundo número (divisor): "))

quociente = dividendo // divisor
resto = dividendo % divisor

print(f"Dividendo: {dividendo} | Divisor: {divisor} | Quociente: {quociente} | Resto: {resto}")
