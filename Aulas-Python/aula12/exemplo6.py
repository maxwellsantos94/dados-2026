import csv

with open(r"\teste\alunos.csv", "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)
    for aluno in leitor:
        print(aluno["nome"], aluno["nota"])
