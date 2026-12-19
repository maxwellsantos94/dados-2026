# 2)Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
# O programa deverá:
# Solicitar o nome dos produtos.
# Armazenar os nomes em uma lista chamada produtos.
# Solicitar a quantidade em estoque de cada produto.
# Armazenar as quantidades em uma lista chamada quantidades.

# Utilizar try e except para tratar entradas inválidas.
# Utilizar raise para gerar erros personalizados quando:
#     A quantidade informada for negativa.
#     A quantidade informada for maior que 1000.
#     O nome do produto estiver vazio.

# Exibir todos os produtos e suas respectivas quantidades.
# Calcular e exibir o total de produtos em estoque.
# Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto


produtos = []
quantidades = []

while True:
    try:
        produto = input("Digite o nome do produto: ").strip()
        if produto == "":
            raise ValueError("O nome do produto não pode ficar vazio!")

        quantidade = int(input("Digite a quantidade em estoque: "))
        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa!")
        if quantidade > 1000:
            raise ValueError("A quantidade não pode ser maior que 1000!")
        
        produtos.append(produto)
        quantidades.append(quantidade)

        print("\nProduto cadastrado com sucesso!")

    except ValueError as erro:
        print("\nErro:", erro)

    continuar = input("\nDeseja cadastrar outro produto? (s/n): ").lower()

    if continuar != "s":
        break

print("\n===== ESTOQUE CADASTRADO =====")

for i in range(len(produtos)):
    print(f"Produto: {produtos[i]} | Quantidade: {quantidades[i]}")
total = sum(quantidades)

print("\nTotal de produtos em estoque:", total)
print("Programa encerrado!")
