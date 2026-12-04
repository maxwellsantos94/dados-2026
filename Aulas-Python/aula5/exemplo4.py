# senha = ""
# tentativas = 0

# while senha != "123" and tentativas < 3:
#     senha = input("Digite a senha: ")

#     if senha != "123":
#         tentativas += 1

# if senha == "123":
#     print("Acesso permitido!")
# else:
#     print("Acesso bloqueado!")


## OU


# senha = ""
# tentativas = 0

# while senha != "123" and tentativas < 3:
#     tentativas += 1
#     if senha != "123":
#         senha = input("Digite a senha: ")

# if senha == "123":
#     print("Acesso permitido!")
# else:
#     print("Acesso bloqueado!")


## OU

senha_correta = "123"
tentativa = 0

while tentativa < 3:
    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa += 1
        print(f"Senha incorreta! Tentativas restantes {3-tentativa}")
        if tentativa == 2:
            print("Atenção essa é a sua última tentativa!")
else:
    print("Usuário bloqueado...")
