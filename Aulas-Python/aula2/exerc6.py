# 6) Criar um algoritmo para ler um tempo em segundos e fazer a impressão no console no seguinte formato:

# hora:minuto:segundos

tempo = int(input("Digite o tempo em segundos: "))

horas = tempo // 3600
minutos = (tempo % 3600) // 60
segundos = tempo % 60

print(f"{horas:02d}:{minutos:02d}:{segundos:02d}")
