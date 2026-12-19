def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_quant_venda, comissao_percentual


vendas = {
    "Carlos": [200, 500, 1000, 2000, 5000, 3000],
    "Ana": [800, 100, 1000, 2000, 5000, 3000],
    "Adriana": [900, 900, 1000, 2000, 5000, 3000],
    "Alberto": [250, 200, 1000, 2000, 5000, 3000],
}

for vendedor in vendas:
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])
    print(f"{vendedor} R${comissao1 + comissao2:.2f}")
