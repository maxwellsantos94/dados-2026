try:
    numero = int(input("Digite um número: "))
    print(60/numero)
    print("Continuação de programa...")
except ZeroDivisionError:
    print("Não é possível dividir número por zero!")
except ValueError:
    print("caracteres inválidos na entrada de dados!")
except Exception:
    print("Ocorreu um erro inesperado!")
print("Fim de programa!")
