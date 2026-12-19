# 2) Crie um programa em Python utilizando um dicionário abaixo para armazenar
# os livros, seus autores e os anos de publicação.

import time

biblioteca = {
    "Use a Cabeça Java": {"autor": "Kathy Sierra", "ano": 2002, "status": "Disponível"},
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível",
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível",
    },
    "1984": {"autor": "George Orwell", "ano": 1949, "status": "Disponível"},
    "Extraordinário": {"autor": "R. J. Palacio", "ano": 2012, "status": "Disponível"},
}

# O programa deverá:
# Exibir todos os livros cadastrados e suas informações.
# Permitir pesquisar um livro pelo título.
# Permitir cadastrar um novo livro.
# Permitir alterar o autor de um livro cadastrado.
# Permitir excluir um livro do dicionário.
# Exibir a quantidade total de livros cadastrados.

while True:
    print("\n===== BIBLIOTECA =====")
    print("1 - Exibir todos os livros")
    print("2 - Pesquisar livro pelo título")
    print("3 - Cadastrar novo livro")
    print("4 - Alterar autor de um livro")
    print("5 - Excluir livro")
    print("6 - Quantidade de livros cadastrados")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    try:
        match opcao:
            case "1":
                print("\n~~~ LIVROS CADASTRADOS ~~~")

                for titulo, informacoes in biblioteca.items():
                    print(f"\n{titulo}")
                    print("\nTítulo:", titulo)
                    print("Autor:", informacoes["autor"])
                    print("Ano:", informacoes["ano"])
                    print("Status:", informacoes["status"])
                time.sleep(2)

            case "2":
                titulo = input("Digite o título do livro: ").strip().lower()

                if titulo in biblioteca:
                    print("\nLivro encontrado!")
                    print("Título:", titulo)
                    print("Autor:", biblioteca[titulo]["autor"])
                    print("Ano:", biblioteca[titulo]["ano"])
                    print("Status:", biblioteca[titulo]["status"])
                else:
                    print("Livro não encontrado!")

            case "3":
                titulo = input("Digite o título do livro: ").strip()

                if not titulo:
                    raise ValueError("O título não pode ser vazio.")

                if titulo in biblioteca:
                    print("Esse livro já está cadastrado!")
                else:
                    autor = input("Digite o nome do autor: ").strip()

                    if not autor:
                        raise ValueError("O autor não pode ser vazio.")

                    try:
                        ano = int(input("Digite o ano de publicação: "))
                    except ValueError:
                        raise ValueError("O ano deve ser um número inteiro.")

                    if ano <= 0:
                        raise ValueError("O ano deve ser maior que zero.")

                    biblioteca[titulo] = {
                        "autor": autor,
                        "ano": ano,
                        "status": "Disponível",
                    }

                    print("Livro cadastrado!")

            case "4":
                titulo = input("Digite o título do livro: ").strip()

                if titulo in biblioteca:
                    novo_autor = input("Digite o nome do novo autor: ").strip()

                    if not novo_autor:
                        raise ValueError("O autor não pode ser vazio.")

                    biblioteca[titulo]["autor"] = novo_autor
                    print("Autor alterado com sucesso!")
                else:
                    print("Livro não encontrado!")

            case "5":
                titulo = input("Digite o título do livro: ").strip()

                if titulo in biblioteca:
                    del biblioteca[titulo]
                    print("Livro excluído com sucesso!")
                else:
                    print("Livro não encontrado!")

            case "6":
                print("Total de livros cadastrados:", len(biblioteca))

            case "0":
                print("Saindo do programa...")
                break

            case _:
                print("Opção inválida! Tente novamente.")

    except ValueError as erro:
        print("Erro:", erro)

    except Exception as erro:
        print("Ocorreu um erro inesperado:", erro)

    time.sleep(2)
