numeros = [10, 4, 9, 10, 5, 4, 30, 20]
nums = list(set(numeros))
print(nums)

cores = ["Verde", "Azul", "Amarelo", "Preto", "Branco"]
cores2 = ["Rosa", "Marrom", "Cinza", "Laranja"]
cores3 = cores2

print(id(cores)) # ID -> Verificar identificador de um objeto
print(id(cores2))
print(id(cores3))

print(sorted(cores))  # Não altera a lista original
print(cores)

cores.sort()  # Altera a lista original
print(cores)
