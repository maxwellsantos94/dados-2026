frutas = ["morango", "tangerina", "abacaxi", "uva"]

for i in range(len(frutas)):
    print(i, frutas[i])
    # print(i, frutas[i][0:3]) -- brincando


## OU


frutas = ["morango", "tangerina", "abacaxi", "uva"]
for i, fruta in enumerate(frutas):
    print(i, fruta)
