import os
import json

lista_arquivos = os.listdir("\\teste")
print(lista_arquivos)

texto = '{"nome":"Roni", "curso":"Programação"}'
aluno = json.loads(texto)
print(aluno)
