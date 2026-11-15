num = int(input("Digite um numero: "))
contador = 0 
for n in range(1, num+1):
    if num % n == 0:
        contador += 1
        print(n, end=" ")  
       
print(f'\nO número {num} foi divisivel {contador} vezes\n')

if contador == 2:
    print("Por isso ele é primo")
else:
    print("Por isso ele não é primo")