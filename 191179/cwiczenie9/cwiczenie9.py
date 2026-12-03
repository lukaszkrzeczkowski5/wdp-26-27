import math
from operator import length_hint

print('zadanie 1')
print('a)')
lista = []
for i in range(1,11):
    lista.append(i)
print(lista)
lista = []

print('b)')
for i in range(0,21):
    for j in range (i % 2 == 0):
        lista.append(i)
print(lista)
lista = []

print('c)')
for i in range(1,11):
    lista.append(i ** 2)
print(lista)
lista = []

print('d)')
for i in range(10):
    lista.append(i * 0)
print(lista)
lista = []

print('e)')
for i in range (10):
    lista.append(i % 2)
print(lista)
lista = []
print('f)')
for i in range(2):
    for j in range(5):
        lista.append(j)
print(lista)
print('zadanie 3')
def ile_ujemnych(lista):
    licznik = 0
    for i in lista:
        if i<0:
            licznik += 1
    return licznik
def ile_ujemnych_alt(lista):
    licznik = 0
    for i in range(len(lista)):
        if lista[i] < 0 :
            licznik += 1
    return licznik
def minmax(lista):
    mini=lista[0]
    maxi=lista[0]
    for i in range(len(lista)):
        if lista[i]>maxi:
            maxi+lista[i]
        elif lista[i]<mini:
            mini=lista[i]
    wynik = str(f'{mini},{maxi}')
    return wynik
def sito(n):
    n = int(input('Podaj liczbe n: '))
    liczby = []
    for i in range (2,n+1):
        liczby.append(i)
    for i in range(2, 101):
        for x in liczby:
            if x!=1 and x%1 == 0:
                liczby.remove(x)
    return liczby

def main():
    lista = [1, 2, 3, -3, -7]
    print(f'Ile ujemnych: {ile_ujemnych(lista)}')
    print(f'Ile ujemnych alt: {ile_ujemnych_alt(lista)}')
    print('zadanie 5')
    print(f'minmax {minmax(lista)}')
    print('zadanie 8')
main()