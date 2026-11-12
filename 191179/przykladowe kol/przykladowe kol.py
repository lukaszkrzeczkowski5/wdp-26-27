import random


def suma_wyrazenia(n):
    """Funkcja zwraca sumę 1/2+2/3 ... n/(n+1)"""
    if n <= 0:
        print('nie mozna wykonac wyrazenia. n musi byc wieksze od 0')
        return None
    suma=0
    for i in range(1,n+1):
        suma += i /(i+1)
    return round(suma, 2)
def punkty_rzutow():
    """Ta funkcja ma zwracac sumę 5 rzutów kostką"""
    suma_pkt = 0
    for i in range(1,6):
        wynik_rzutu = random.randint(1,6)
        print(f'Rzut {i}: {wynik_rzutu}')
        suma_pkt += wynik_rzutu
        if wynik_rzutu == 6:
            suma_pkt += 2
    return suma_pkt
def wartosc_zamowienia(n):
    kwota_calkowita = 0
    for i in range(1,n+1):
        cena = float(input('Podaj cenę produktu: '))
        liczba_szt = int(input('Podaj liczbę sztuk: '))
        suma_cena_produktu = cena * liczba_szt
        if liczba_szt <= 5:
            suma_cena_produktu *= 0.95
        kwota_calkowita += suma_cena_produktu
    if kwota_calkowita >= 300:
        kwota_calkowita *= 0.90
    return round(kwota_calkowita,2)

def main():
    print('zad 1')
    n = int(input('Wpisz liczbę do zadania 1: '))
    wynik = suma_wyrazenia(n)
    if wynik is not None:
        print(f'Suma wyrazenia to: {wynik:.2f}')
    print('zad 2')
    print(f'Suma punktów : {punkty_rzutow()}')
    print('zad 3')
    n3 = int(input('Wpisz liczbe do zadania 3: '))
    wynik3 = wartosc_zamowienia(n3)
    if wynik3 is not None:
        print(f'Kwota zamowienia wynosi: {wartosc_zamowienia(n)}')
main()
