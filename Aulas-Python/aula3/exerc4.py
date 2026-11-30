# 4) Escreva um programa que funcione como uma calculadora simples de soma (+), subtração(-), multiplicação(*) e divisão(/)
# Exemplo:
# Entrada: 10 * 2
# Saída esperada: 10 * 2 = 20

# Calculadora simples usando match case

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
operador = input("Digite a operação (+, -, *, /): ")

match operador:
    case "+":
        resultado = num1 + num2
    case "-":
        resultado = num1 - num2
    case "*":
        resultado = num1 * num2
    case "/":
        if num2 != 0:
            resultado = num1 / num2
        else:
            print("Erro: não é possível dividir por zero!")
            exit()
    case _:
        print("Operação inválida!")
        exit()

print(f"{num1:g} {operador} {num2:g} = {resultado:g}")
