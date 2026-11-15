frase = str(input("Digite uma frase: ")).lower().strip()
palavras = frase.split()
for w in frase:
    clear = ''.join(palavras)
if clear == clear[::-1]:
    print("Temos um palindromo")
else:
    print('Nao e um palindromo')