hora = int(input("Digite a hora(0 a 23): "))

# SE A HORA ESTIVER ENTRE 8-12 ou 15-18 HORÁRIO COMERCIAL
# SE A HORA ESTIVER ENTRE 13 E 14 HORÁRIO DE ALMOÇO

if hora >= 8 and hora <= 12 or hora >= 15 and hora <= 18:
    print("Horário comercial")
elif hora >= 13 and hora <= 14:
    print("Horário de almoço")
else:
    print("Horário incorreto!")
