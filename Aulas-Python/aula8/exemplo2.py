try:
    numeros = [20, 40, 19]
    print(numeros[0])
except IndexError:
    print("Tentativa de acesso a um indíce fora da faixa do vetor!")
finally:
    print("Fecha os arquivos, encerrar conexão com o banco de dados.")
print("Fim de programa!")
