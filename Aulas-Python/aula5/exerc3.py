# 3)Fazer um algoritmo para que seja lida uma determinada quantidade de números. O usuário deverá ser perguntado se deseja continuar (S/s)
# caso outro caracter for digitado o programa será finalizado somando o total dos números digitados e exibindo a média.

continuar = "S"
total = 0
quantidade = 0

while continuar.upper() == "S":
    num = int(input("Digite um número: "))
    total += num
    quantidade += 1
    continuar = input("Deseja continuar? (S/N): ")

media = total / quantidade if quantidade > 0 else 0

print(f"A soma total de todos números digitados é igual a: {total}")
print(f"A média dos números somados é igual a {media}")