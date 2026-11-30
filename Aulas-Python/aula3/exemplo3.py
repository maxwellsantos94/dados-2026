nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite segunda nota: "))
media = (nota1 + nota2) / 2
print(f"Média: {media:.1f}")

if media >= 7:
    if media == 10:
        print("Aprovado com louvor!")
    else:
        print("Aprovado!")
elif media >= 5:
    print("Recuperação!")
else:
    print("Reprovado!")
