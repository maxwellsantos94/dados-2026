funcionarios = (
    ("Ana", 5000), 
    ("Cristina", 9000), 
    ("Arthur", 3500))
total = 0

total = sum(f[1] for f in funcionarios)
for f in funcionarios:
    # print(f)
    print(f[0])

# Mostrar o total geral pago aos funcionarios
for f in funcionarios:
    total += f[1]
print(total)

## OU

print(sum(map(lambda f: f[1], funcionarios)))
