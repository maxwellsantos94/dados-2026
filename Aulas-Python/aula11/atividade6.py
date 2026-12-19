estoque = {"Notebook", "Mouse", "Teclado", "Monitor"}
pedido = {"Mouse", "Monitor", "Impressora"}

# Quais os produtos disponíveis?
print(estoque.intersection(pedido))

# Quais são os produtos indisponíveis?
print(pedido.difference(estoque))
