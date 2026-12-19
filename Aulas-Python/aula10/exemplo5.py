def calcular_comissao(lista):
    comissao_quant_venda = 20 * len(lista)
    comissao_percentual = 0.01 * sum(lista)

    return comissao_quant_venda, comissao_percentual


vendas = [200, 500, 1000, 2000, 5000, 3000]

print("Tudo junto", calcular_comissao(vendas))
print("Modo 1 - quant vendas: ", calcular_comissao(vendas)[0])
print("Modo 1 - percentual:", calcular_comissao(vendas)[1])

## OU

comissao1, comissao2 = calcular_comissao(vendas)
print("Modo 2 - quant vendas: ", comissao1)
print("Modo 2 - percentual: ", comissao2)
