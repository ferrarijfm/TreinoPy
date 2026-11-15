from datetime import date

rank = 0
maior = 0
menor = 0 
ano = date.today().year
for p in range(1,8):
    rank += 1
    pessoa = int(input(f'Em que ano a {rank} pessoa nasceu?'))
    atual = ano - pessoa
    if atual >= 18:
        maior += 1
    else:
        menor +=1
print(f"Ao todo tivemos {maior} pessoas maiores de idade\nE tambem tivesmos {menor} pessoas menores de idade")
