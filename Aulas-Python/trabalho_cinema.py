# PROJETO - RESERVA DE ASSENTOS CINEMA - GRUPO 2

import time

FILAS = 10
ASSENTOS = 12
TOTAL_ASSENTOS = FILAS * ASSENTOS
PRECO = 25.00

# Matriz
cinema = [[0] * ASSENTOS for _ in range(FILAS)]


def mapa():
    print("\n         |~~~ MAPA DO CINEMA ~~~|")
    print(f"         ", end="")

    for coluna in range(ASSENTOS):
        print(f"{coluna + 1:2}", end=" ")
    print()

    for linhas in range(FILAS):
        print(f"Fila {linhas + 1:2} |", end="")

        for coluna in range(ASSENTOS):
            if cinema[linhas][coluna] == 1:
                print(" X", end=" ")
            else:
                print(" L", end=" ")
        print()


mapa()

while True:
    try:
        fila = int(
            input("\nQual fila deseja reservar? (1 a 10) ou negativo para sair: ")
        )

        if fila < 0:
            break

        elif fila < 1 or fila > FILAS:
            print("ERRO - Fila inválida!")
            time.sleep(2)
            continue

        assento = int(
            input("Qual assento deseja reservar? (1 a 12) ou negativo para sair: ")
        )

        if assento < 0:
            break

        elif assento < 1 or assento > ASSENTOS:
            print("ERRO - Assento inválido!")
            time.sleep(2)
            continue

        else:
            if cinema[fila - 1][assento - 1] == 1:
                print("Assento indisponível")
                time.sleep(2)

            else:
                cinema[fila - 1][assento - 1] = 1
                print("Assento reservado com sucesso!")
                print(f"Fila: {fila} Assento: {assento}")
                time.sleep(2)

    except ValueError:
        print("Entrada inválida! Digite apenas números.")

    print("0 = Disponível  1 = Reservado")
    mapa()

assento_reservado = 0

for linha in range(FILAS):
    for coluna in range(ASSENTOS):
        if cinema[linha][coluna] == 1:
            assento_reservado += 1

assento_livre = TOTAL_ASSENTOS - assento_reservado

percentual_reservado = (assento_reservado / TOTAL_ASSENTOS) * 100

percentual_nao_reservado = (assento_livre / TOTAL_ASSENTOS) * 100

arrecadacao_total = assento_reservado * PRECO

print("\n====== RELATÓRIO FINAL ======")
print(f"Assentos reservados: {assento_reservado}")
print(f"Assentos disponíveis: {assento_livre}")
print(f"Percentual reservado: {percentual_reservado:.2f}%")
print(f"Percentual disponível: {percentual_nao_reservado:.2f}%")
print(f"Arrecadação total: R$ {arrecadacao_total:.2f}")
