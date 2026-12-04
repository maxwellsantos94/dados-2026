# 4)Peça ao usuário para digitar uma string e verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for.

texto = input("Verificador de palíndromo: ")
texto_invertido = ""

for letra in texto:
    texto_invertido = letra + texto_invertido
    print(texto_invertido)

if texto.lower().replace(" ", "") == texto_invertido.lower().replace(" ", ""):
    print("É um palíndromo!")
else:
    print("Não é um palíndromo!")
