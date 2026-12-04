nome = input("Nome do cliente: ")
saldo = float(input("Digite o saldo: R$"))
saque = float(input("Digite o valor do saque: R$"))

if saque <= 0:
    print("Va'lor do saque inválido!")
elif saque > saldo:
    print("Valor insuficiente para realizar saque!")
else:
    saldo -= saque
    print(f"Saque realizar com sucesso! \n Seu saldo atual é de: R${saldo:.2f}")
