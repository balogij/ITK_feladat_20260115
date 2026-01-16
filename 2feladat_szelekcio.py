szamok = []
for i in range(3):
    szam = int(input('Adjon meg egy egész számot: '))
    szamok.append(szam)

paros = 0
for szam in szamok:
    if(szam%2==0):
        paros = paros+1
    else:
        paros = paros-1

if(paros==3):
    print(f'Mindhárom szám {szamok} páros')
elif(paros==-3):
    print(f'Mindhárom szám {szamok} páratlan')
else:
    print(f'A három szám {szamok} között van páros és páratlan is.')