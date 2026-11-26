print('zadanie 1')
print('a)')
suma = 0
for i in range(2,102,2):
    suma += i
print(suma)
print('b)')
suma2 = 0
for b in range(1,101):
    suma2 += b ** 2
print(suma2)
print('c)')
suma3 = 0
for c in range(1,64):
    suma3 += 2 ** c
print(suma3)
print('zadanie 2')
for pud in range(1,21):
    print(f'Pudełko nr {pud}')
print('zadanie 3')
licz_rz = int(input('Podaj liczbę rzędów: '))
for k in range(1,licz_rz + 1):
    krzesla = int(input(f'Podaj liczbę krzeseł w rzędzie {k}: '))
    print(f"Rząd {k}: {krzesla} krzeseł")
print('zadanie 4')
temp = 10

for g in range(8,15):
    temp += 2
    print(f'{g}:00 - {temp} stopni')
print('zadanie 5')
a = int(input('Liczba całkowita a: '))
b = int(input('Liczba całkowita b: '))
a = a + 1 - (a % 2)
suma5 = 0
for s in range(a,b+1,2):
    suma5 += s
print(f'Suma nieparzystych z zakresu  {a} oraz {b} włącznie {suma5}')
print('zadanie 7')
n = int(input('Wpisz liczbę: '))
for zad7 in range(1,n+1):
    zad7d = float(input('Wpisz liczbę rzeczywistą: '))
    suma += zad7d * (-1)**(zad7+1)
    print(suma)
