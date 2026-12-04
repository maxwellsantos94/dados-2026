paises = ["Brasil", "Estados Unidos", "China", "Chile", "Bolívia"]
pais = input("Insire o país que será removido da lista: ")

for i in paises:
    if pais.title() == i.title():
        paises.remove(i)
        print("País removido!")
        break
else:
    print("País não encontrado!")
print(paises)


## OU


# if pais in paises:
#     paises.remove(pais)
#     print("País removido!")
# else:
#     print("País não encontrado!")
# print(paises)
