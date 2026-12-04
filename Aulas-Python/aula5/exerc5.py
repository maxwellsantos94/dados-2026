# 5)Peça uma palavra ao usuário e conte quantas vogais ela possui.

palavra =  input("Digite uma palavra: ")
vogais = 0
for i in palavra:
    if i in "aeiou":
        vogais += 1
print(vogais)
