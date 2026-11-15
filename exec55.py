pesomen = 0
pesomai = 0
rank = 0
for p in range(1,6):
    rank += 1
    peso = float(input(f'Peso da {rank} pessoa ? '))
    if p == 1:
        pesomai = peso
        pesomen = peso 
    else:
        if peso > pesomai:
            pesomai = peso
        if peso < pesomen:
            pesomen = peso
            
print(pesomai, pesomen)
        