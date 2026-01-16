szam = int(input('Adjon meg egy egész számot: '))
szamok=[]
osszeg = 0
for i in range(1,szam+1):
    if(i%3==0):
        szamok.append(i)
        osszeg = osszeg + i
print(f'1-től {szam}-ig az {szamok} oszthatók hárommal és az összegük: {osszeg}')