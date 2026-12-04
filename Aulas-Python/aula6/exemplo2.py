nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado: ")

for nome in nomes:
    if procurar.lower() == nome.lower():
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado!")


## OU

# nomes = ["Ana", "Roberto", "Carlos", "Sandro"]

# procurar = input("Digite o nome a ser procurado: ")

# encontrado = False  # Inicializa a variável

# for nome in nomes:
#     if nome == procurar:
#         encontrado = True
#         break

# if encontrado:
#     print(f"{procurar} foi encontrado na lista!")
# else:
#     print(f"{procurar} não foi encontrado na lista.")
