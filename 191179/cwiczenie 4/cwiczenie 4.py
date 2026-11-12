print ('zadanie 1')
zad1 = float(input('Podaj liczbę: '))
if zad1<0:
    zad1 = -zad1
    print('Wartość bezwzględna:', zad1)
else:
    print('Wartość bezwzględna:', zad1)
print('zadanie 2')
def sgn(x):
    if  x>0:
        return 1
    elif x<0:
        return -1
    else:
        return 0
    return x
def main():
    x = float(input('podaj liczbe:'))
    print(sgn(x))
main()
print('zadanie 3')
def zad3():
    a = float(input('podaj liczbe a:'))
    b = float(input('podaj liczbe b: '))
    if a!=0:
        x = -b / a
        print('x=',x)
    elif b==0:
        print('Niekonczenie wiele rozwiazan')
    else:
        print('Rownanie nie ma rozwiazan')
zad3()
print('zadanie 4')
#def zad4():
  #  n = int(input('Podaj liczbe calkowita:'))
  #  for l in range()
print('zadanie 5')
#def zad5():
   # a = float(input('podaj bok a'))
    #b = float(input('podaj bok b'))
   # c = float(input('podaj bok x'))
import random
print('zadanie 6')
def zad6():
    punkty_gracza = 0
    punkty_komputera = 0
    for i in range(1,6):
        print(f'Runda{i}')
        ruch_gracza = input('Wybierz kamien, papier, nozyce:').lower()
        if (ruch_gracza != 'kamien' and ruch_gracza != 'papier' and
                ruch_gracza !='nozyce'):
            print('Niepoprawny ruch')
        else:
            ruch_komputera = random.choice(('kamien','papier','nozyce'))


            print('Twoj ruch', ruch_gracza)
            print('Ruch kompurtera', ruch_komputera)
            if ruch_gracza == ruch_komputera:
                print('Remis')
            elif (ruch_gracza == 'papier'  and ruch_komputera == 'kamien') or \
                    (ruch_gracza == 'kamien' and ruch_komputera == 'nozyce') or \
                    (ruch_gracza == 'nozyce' and ruch_komputera == 'papier'):
                print('Wygrywasz rundę!')
                punkty_gracza += 1
            else:
                print('Przegrywasz rundę!')
                punkty_komputera += 1
        print(f'Wynik: gracz {punkty_gracza} - komputer {punkty_komputera}')
    print('-----KONIEC GRY ------')
    if punkty_gracza > punkty_komputera:
        print('Wygrałeś')
    elif punkty_komputera > punkty_gracza:
        print('Przegrałeś')
    else:
        print('Remis')
zad6()




