nome = "Maria".lower()
frutas = ["maça", "laranja", "manga"]
frutas_maiusculas = []

for fruta in frutas:
    frutas_maiusculas.append(fruta.upper())

if "a" in nome:
    print("A letra 'a' está no nome!")
else:
    print("A letra 'a' não está no nome!")

if "MAÇA" in frutas_maiusculas:
    print("Fruta está na lista!")
else:
    print("Fruta não está na lista!")
