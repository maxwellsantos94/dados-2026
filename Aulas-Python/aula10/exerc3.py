# Faça um programa que converta da notação de 24 horas para a notação de 12 horas.
# Por exemplo, o programa deve converter 14:25 em 2:25 P.M. A entrada é dada em dois inteiros. Deve haver pelo menos duas funções:
# uma para fazer a conversão e uma para a saída. Registre a informação A.M./P.M. como um valor ‘A’ para A.M. e ‘P’ para P.M.
# Assim, a função para efetuar as conversões terá um parâmetro formal para registrar se é A.M. ou P.M. Inclua um loop que permita que
# o usuário repita esse cálculo para novos valores de entrada todas as vezes que desejar.


def converter(hora, minuto):
    if hora > 12:
        hora -= 12
    elif hora == 0:
        hora = 12

    if hora >= 12:
        periodo = "A"
    else:
        periodo = "P"

    return hora, minuto, periodo


def imprimir(hora, minuto, periodo):
    if periodo == "A":
        print(f"Horário convertido: {hora}:{minuto:02d} A.M")
    else:
        print(f"Horário convertido: {hora}:{minuto:02d} P.M")


while True:
    hora = int(input("Digite a hora (24h): "))
    minuto = int(input("Digite os mminutos: "))

    hora_convertida, minuto_convertido, periodo = converter(hora, minuto)

    imprimir(hora_convertida, minuto_convertido, periodo)

    continuar = input("Deseja continuar? (S/N): ").upper()

    if continuar != "S":
        break

print("Programa encerrado!")
