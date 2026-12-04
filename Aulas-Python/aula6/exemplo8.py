# paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

# pais = input("Digite o nome do país: ")

# for i in paises:
#     if pais.lower() == i.lower():
#         print("País encontrado!")
#         break
# else:
#     print("Não encontrado!")


lista = [10, 3, 40, 20, 30]
soma = 0

maior = max(lista)
menor = min(lista)

for i in lista:
    soma += i

    if i > maior:
        maior = i

    if i < menor:
        menor = i

print("Soma:", soma)
print("Maior:", maior)
print("Menor:", menor)
