# Funções com mais de um retorno
def operacoes(a, b):
    return a + b, a - b, a * b, a / b


soma, sub, multi, div = operacoes(10, 2)
print(f"Soma: {soma}")
print(f"Subtração: {sub}")
print(f"Multiplicação: {multi}")
print(f"Divisão: {div}")

print(operacoes(10, 2))
