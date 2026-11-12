
print ('zad1')
print('a)')
zad1an = int(input('wpisz liczbe naturalna n: '))
zad1acounter = 0
for zad1a in range(zad1an):
    zad1aliczba = int(input('wpisz liczbe  naturalna: '))
    if zad1aliczba % 2 == 1:
        zad1acounter +=1
print(zad1acounter)
print('b)')
zad1bn = int(input('wpisz liczbe naturalna n: '))
zad1bcounter = 0
for zad1b in range(zad1bn):
    zad1bliczba = int(input('wpisz liczbe  naturalna: '))
    if zad1bliczba % 3 == 0 and zad1bliczba % 5 != 0:
        zad1bcounter +=1
print(zad1bcounter)
import math
print('c)')
n = int(input('Wpisz liczbę naturalną n: '))
zad1ccounter = 0
for zad1c in range(n):
    zad1ca = int(input('Wpisz liczbę naturalną: '))
    if math.sqrt(zad1ca) == int(math.sqrt(zad1ca)):
        zad1ccounter += 1
print(zad1ccounter)
print('d)')
