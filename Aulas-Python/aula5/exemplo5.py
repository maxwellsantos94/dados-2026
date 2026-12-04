for i in range(1, 11):
    if i % 2 == 0:
        print(i)

limite = int(input("Digite o número: "))
num_inicial = 1
while num_inicial <= limite:
    if num_inicial % 2 == 0:
        print(f"{num_inicial} é par.")
    num_inicial += 1
