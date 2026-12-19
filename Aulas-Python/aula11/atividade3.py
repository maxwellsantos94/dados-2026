# Zip - combina duas listas
nomes = ["Carlos", "Adriano", "Maria"]
idades = [11, 21, 45]
dicionario = dict(zip(nomes, idades))
print(dicionario)

tupla = tuple(zip(nomes, idades))
print(tupla)

lista = list(zip(nomes, idades))
print(lista)

usuario1 = {
    "nome": "Mariana",
    "idade": 30,
    "endereco": {"rua": "Rua Bingen", "bairro": "Bingen"},
}

usuario2 = {
    "nome": "Max",
    "idade": 32,
    "endereco": {"rua": "Rua Bingen", "bairro": "Bingen"},
}

lista2 = dict(zip(usuario1.keys(), zip(usuario1.values(), usuario2.values())))
print(lista2)

