# Leia o salário de um funcionário e informe:
# Até R$ 2.000 → Faixa A
# de R$ 2.000,01 até R$ 5.000 → Faixa B
# Acima de R$ 5.000 → Faixa C

salario = float(input("Digite o salário do funcionário: R$"))

if salario < 1600:
    print("Salário inválido!")
elif salario >= 1600 and salario <= 2000:
    print("Faixa A")
elif salario > 2000 and salario <= 5000:
    print("Faixa B")
else:
    print("Faixa C")
