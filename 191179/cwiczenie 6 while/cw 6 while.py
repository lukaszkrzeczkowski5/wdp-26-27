import math
from cmath import inf


def silnia(n):
    wynik = 1
    i = 1
    while i <= n:
        wynik *= i
        i += 1
    return wynik
n = 5

def silnia_alt(n):
    wynik = 1
    while n > 0:
        wynik *= n
        n -= 1
    return wynik

def suma_sinusow(n):
    wynik = 0
    while n >= 1:
        if n == 1:
            wynik += 1/(1+math.sin(1))
        mianownik = 0
        for i in range(n, 1):
            mianownik += math.sin(i)
            print(i+1)
        wynik += 1/mianownik
        n -= 1
        return wynik

def zad1():
    n = int(input('Wpisz liczbe calkowita: '))
    if n >= 1:
        print(silnia(n))
        print(f'silnia.alt {silnia_alt(n)}')
    if n > 0:
        print('Suma sinusów',)

def suma_odwrotnosci(a, n):
    mianownik = a
    s = 0
    i = 0
    while i <= n :
        s += 1 / mianownik
        mianownik *= a + i
        i += 1

def suma_odwrotnosci_alt(a, n):
    mianownik = a
    s = 1 / mianownik
    i = 0
    while i <= n :
        s += 1 / mianownik
        mianownik *= a + i
        i += 1


def zad2():
    n = int(input('Wprowadz liczbe calkowita: '))
    a = float(input('Wpisz liczbę: '))
    if n > 0 and a > 0:
        print(f'Suma odwrotnosci metoda 1: {suma_odwrotnosci(a ,n)}')
        print(f'Suma odwrotnosci metoda 2 {suma_odwrotnosci_alt(a ,n)}')

def liczba_cyfr(n):
    counter = 0
    while n>0:
        counter += 1
        n //= 10
        return counter
def zad3():
    n=int(input('Wpisz liczbe calkowita: '))

def main():
    zad1()

main()