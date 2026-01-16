szam = int(input('Adjon meg egy egész számot: '))
if(szam == 0):
    print(f'A megadott szám ({szam}), a nulla')
elif(szam>0 and szam%2==0):
    print(f'A megadott szám ({szam}), pozitív páros')
elif(szam>0 and szam%2>0):
    print(f'A megadott szám ({szam}), pozitív páratlan')
elif(szam<0 and szam%2==0):
    print(f'A megadott szám ({szam}), negatív páros')
elif(szam<0 and szam%2>=0):
    print(f'A megadott szám ({szam}), negatív páratlan')
