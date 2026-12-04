# 1)Pedir o usuário para digitar um número e mostrar a tabuada desse número

num = int(input("Digite um número: "))

for i in range(0, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")
