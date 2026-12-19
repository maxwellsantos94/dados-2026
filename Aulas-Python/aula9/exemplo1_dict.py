aluno = {"nome": "Antônio", "idade": 25, "curso": "Programção"}

# print(aluno)

aluno["curso"] = "Programação em Python"
aluno["peso"] = 80
aluno["ativo"] = True

# print(aluno)


# for a in aluno.values():
#     print(f"{a}")


aluno.update({"bairro": "Centro", "uf": "RJ"})

for nome, curso in aluno.items():
    print(nome, curso)

# Keys retorna apenas as chaves
# Values retorna apenas os valores
# Items retorna chave e valor

print(aluno.get('nome'))

aluno2 = {}

aluno2['nome'] = input("Digite seu nome: ")
aluno2['idade'] = int(input("Digite sua idade: "))
aluno2['curso'] = input("Digite o curso: ")
print(aluno2)

