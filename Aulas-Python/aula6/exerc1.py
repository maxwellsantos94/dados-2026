# Exercício de fixação.

# Faça um exercício para leitura de dados de uma eleição

# 1- Candidato - X
# 2- Candidato - Y
# 3- Branco
# 0- Encerrar Votação

# Qualquer opção diferente anulará o voto

# No final deverá ser exibido o total de votos e o percentual de voto de todos candidados.

candidato_x = 0
candidato_y = 0
votos_brancos = 0
votos_nulos = 0
total_votos = 0

while True:
    print("\nCABINE ELEITORAL")
    print("1 - Candidato X")
    print("2 - Candidato Y")
    print("3 - Voto em branco")
    print("0 - Encerrar votação")
    votar = int(input("Digite o seu voto: "))
    if votar == 0:
        break
    elif votar == 1:
        candidato_x += 1
        total_votos += 1
    elif votar == 2:
        candidato_y += 1
        total_votos += 1
    elif votar == 3:
        votos_brancos += 1
        total_votos += 1
    else:
        votos_nulos += 1
        total_votos += 1

print("\nVOTAÇÃO ENCERRADA!")
print("- RESULTADO DA ELEIÇÃO -")
print(f"Candidato_X = {candidato_x} - {(candidato_x/total_votos)*100:.2f}%")
print(f"Candidato_Y = {candidato_y} - {(candidato_y/total_votos)*100:.2f}%")
print(f"Votos em branco = {votos_brancos} - {(votos_brancos/total_votos)*100:.2f}%")
print(f"Votos nulos = {votos_nulos} - {(votos_nulos/total_votos)*100:.2f}%")
