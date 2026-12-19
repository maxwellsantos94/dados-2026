usuario = {
    "nome": "Mariana",
    "idade": 30,
    "endereco": {"rua": "Rua Bingen", "bairro": "Bingen"},
}


#imprimindo conteúdo do dicionário
print(usuario['nome'],usuario['idade'])

def apresentar(nome, idade, endereco):
    print(nome)
    print(idade)
    print(endereco["rua"], endereco["bairro"])


# apresentar("Max", 30)
# apresentar(usuario["nome"], usuario["idade"])
# apresentar(usuario["nome"][0::2], usuario["idade"])

apresentar(**usuario)

numeros = [10, 20, 60]


def somar(a, b, c):
    print(a + b + c)


somar(*numeros)
