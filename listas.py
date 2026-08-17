from random import randint
from rich import print


lista = []
pares=[]
impares=[]
for _ in range(100):
    lista.append(randint(0, 100))


for numero in lista:
    if numero % 2==0:
        pares.append(numero)
    else:
        impares.append(numero)

print(f'Na lista completa temos [blue] {lista} [/]')
print(f'A lista de pares é [red] {pares} [/] com a quantidade de [violet] {len(pares)} números [/]')
print(f'A lista de ímpares é [green] {impares} [/] com a quantidade de [orange]{len(impares)} números [/]')