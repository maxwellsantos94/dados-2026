frutas = ["morango", "tangerina", "abacaxi", "uva"]

# Adicionar
frutas = frutas + ["carambola"]
frutas.append("laranja")
frutas.insert(1, "banana")
print(frutas)

# Remover
frutas.remove("uva") # Remove o que foi digitado
print(frutas)

frutas.pop() # Remove o último por padrão ou o índice indicado
print(frutas)

del frutas[0] # Remove o índice indicado
print(frutas)
