# 8) Um motorista deseja colocar no seu tanque X reais de gasolina.
# Escreva um algoritmo para ler o preço do litro da gasolina e o valor do pagamento, e
# exibir quantos litros ele conseguiu colocar no tanque.

preco_gasolina = float(input("Digite o preço da gasolina: R$"))
valor = float(input("Digite quanto reais você deseja colocar: R$ "))

print(f"O total de litros abastecido foi de: {valor/preco_gasolina}L")
