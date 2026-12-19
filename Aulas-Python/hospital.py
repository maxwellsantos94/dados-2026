from datetime import date, datetime
from decimal import Decimal
import re

TOTAL_QUARTOS = 20
VALOR_INTERNACAO = Decimal("500.00")
VALOR_CONSULTA_PEDIATRIA = Decimal("150.00")
VALOR_CONSULTA_GERAL = Decimal("120.00")


def main():
    while True:
        print("\n====== HOSPITAL XPTO ======")
        print("1 - Consulta Ambulatorial")
        print("2 - Internação")
        print("3 - Alta Hospitalar")
        print("4 - Listar Quartos")
        print("5 - Faturamento")
        print("6 - Sair do Programa")

        try:
            opcao = int(input_seguro("Escolha uma opção: "))

            if opcao == 1:
                consulta()
            elif opcao == 2:
                internacao()
            elif opcao == 3:
                alta_hospitalar()
            elif opcao == 4:
                listar_quartos()
            elif opcao == 5:
                faturamento()
            elif opcao == 6:
                print("Saindo do programa...")
                break
            else:
                print("Opção inválida! Tente novamente.")

        except VoltarMenu:
            print("\nVoltando ao menu principal...")

        except ValueError:
            print("Entrada inválida! Digite apenas números.")


hospital = {
    "paciente": [],
    "quartos": {numero: None for numero in range(1, TOTAL_QUARTOS + 1)},
    "consulta": [],
    "internacao": [],
}


def ler_data(mensagem):
    while True:
        entrada = input(mensagem).strip()
        try:
            return datetime.strptime(entrada, "%d/%m/%Y").date()

        except ValueError:
            print("Data inválida! Utilize o formato DD/MM/AAAA.")


def preencher_dados_paciente(solicitar_especialidade=False):
    while True:
        nome = input_seguro("Nome do paciente: (Digite ESC para sair): ").strip()
        if nome:
            break
        print("Erro: O nome não pode ficar vazio!")

    padrao = r"(?:\([1-9]\d\)|[1-9]\d)\s?(?:[2-5]\d{3}|9\d{4})-?\d{4}"
    while True:
        telefone = input_seguro("Telefone com DDD: ").strip()
        if re.fullmatch(padrao, telefone):
            break
        print("Telefone inválido! Informe um telefone com DDD.")

    paciente = {
        "nome": nome,
        "telefone": telefone,
        "data": ler_data("Data (DD/MM/AAAA): "),
    }

    if solicitar_especialidade:
        while True:
            especialidade = input_seguro("Especialidade: ").strip()
            if especialidade:
                paciente["especialidade"] = especialidade
                break
            print("Erro: Informe uma especialidade!")

    return paciente


def consulta():
    pacientes = preencher_dados_paciente(solicitar_especialidade=True)
    if pacientes["especialidade"].casefold() == "pediatria":
        valor = VALOR_CONSULTA_PEDIATRIA
    else:
        valor = VALOR_CONSULTA_GERAL

    consulta = {
        "id": len(hospital["consulta"]) + 1,
        "paciente": pacientes,
        "valor": valor,
    }

    hospital["consulta"].append(consulta)

    print(f"Paciente: {pacientes['nome']}")
    print(f"Especialidade: {pacientes['especialidade']}")
    print(f"Valor da consulta: {valor:.2f}")


def listar_vagas():
    vagas = [
        numero for numero, paciente in hospital["quartos"].items() if paciente is None
    ]

    print(f"\nQuartos disponíveis: {len(vagas)}")

    if vagas:
        print("Quartos:", ", ".join(map(str, vagas)))
    else:
        print("Não há quartos disponíveis.")

    return vagas


def validar_quartos():
    while True:
        try:
            numero = int(input_seguro(f"Número do quarto (1 a {TOTAL_QUARTOS}) (Digite ESC para sair): ").strip())
            if numero in hospital["quartos"]:
                return numero

            print(f"Quarto inválido! Escolha entre 1 a {TOTAL_QUARTOS}")

        except ValueError:
            print("Entrada inválida! Digite um número inteiro.")


def listar_quartos():
    print("\n----- QUARTOS -----")

    for numero, registro in hospital["quartos"].items():
        if registro is None:
            status = "Disponível"
        else:
            status = f"Indisponível - {registro['paciente']['nome']}"

        print(f"Quarto {numero} - {status}")


def internacao():
    print("----- INTERNAÇÃO -----")

    vaga = listar_vagas()

    if not vaga:
        return

    while True:
        numero = validar_quartos()

        if hospital["quartos"][numero] is None:
            break

        print("Quarto ocupado. Escolha outro quarto.")

    if not hospital["consulta"]:
        print("Nenhum paciente cadastrado!")
        return

    print("\n----- PACIENTES CADASTRADOS -----")

    for indice, consulta in enumerate(hospital["consulta"], start=1):
        print(f"{indice} - {consulta['paciente']['nome']}")

    while True:
        try:
            indice = int(input("Escolha o paciente pelo número (Digite ESC para sair): "))

            if 1 <= indice <= len(hospital["consulta"]):
                break

            print("Índice inválido! Escolha um paciente da lista.")

        except ValueError:
            print("Entrada inválida! Digite um número.")

    paciente = hospital["consulta"][indice - 1]["paciente"]

    registro = {
        "id": len(hospital["internacao"]) + 1,
        "quarto": numero,
        "paciente": paciente,
        "valor": VALOR_INTERNACAO,
        "data_alta": None,
    }

    hospital["quartos"][numero] = registro
    hospital["internacao"].append(registro)

    print(f"Internação realizada com sucesso!")
    print(
        f"Paciente: {paciente["nome"]} - Quarto: {numero} -- Valor: {VALOR_INTERNACAO}"
    )


def alta_hospitalar():

    numero = validar_quartos()
    registro = hospital["quartos"][numero]

    if registro is None:
        print("Quarto disponível.")
        return

    print(f"Paciente: {registro['paciente']['nome']} - Quarto: {numero}")

    confirmacao = input_seguro("Confirmar alta? (S/N): ").upper().strip()
    if confirmacao == "N":
        print("Alta cancelada.")
        return
    if confirmacao != "S":
        print("Resposta inválida")
        return

    registro["data_alta"] = date.today()
    hospital["quartos"][numero] = numero
    print(f"Alta realizada! Quarto {numero} liberado")


def faturamento():
    print("\n========== FATURAMENTO HOSPITAL XPTO ==========")
    total_consultas = len(hospital["consulta"])
    total_internacoes = len(hospital["internacao"])
    faturamento_consultas = sum(consulta["valor"] for consulta in hospital["consulta"])
    faturamento_internacoes = sum(
        internacao["valor"] for internacao in hospital["internacao"]
    )
    total_geral = faturamento_consultas + faturamento_internacoes

    print(f"\nNúmero de consultas: {total_consultas}")
    print(f"Número de internações: {total_internacoes}")

    print("\n----- VALORES ARRECADADOS -----")
    print(f"Total de consultas: R$ {faturamento_consultas:.2f}")
    print(f"Total de internações: R$ {faturamento_internacoes:.2f}")

    print("------------------------------------------")
    print(f"TOTAL GERAL: R$ {total_geral:.2f}")
    print("==========================================")


class VoltarMenu(Exception):
    pass


def input_seguro(mensagem):
    entrada = input(mensagem).strip()

    if entrada.upper() == "ESC":
        raise VoltarMenu

    return entrada


if __name__ == "__main__":
    main()
