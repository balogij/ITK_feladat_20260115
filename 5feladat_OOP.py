class Diak:
    def __init__(self,nev = '',eletkor = 0,jegyek=[0]):
        self.nev = nev
        self.eletkor = eletkor
        self.jegyek = jegyek
    
    def atlag(self):
        db = len(self.jegyek)
        if(db>0):
            ossz = 0;
            for i in self.jegyek:
                ossz += i
            return ossz/db
        else:
            return 'Nincs jegye!'
    def bemutatkozas(self):
        print(f'Szia {self.nev} vagyok, {self.eletkor} éves.')
    def szinten(self):
        if(self.atlag() == 'Nincs jegye!'):
            print(f'{self.nev} diáknak nincs jegye! Nem értékelhető.')
        elif(self.atlag()>3.0):
            print(f'{self.nev} a(z) {self.atlag()} átlagja alapján Jó minősítést kapott.')
        elif(self.atlag()>2.0):
            print(f'{self.nev} a(z) {self.atlag()} átlagja alapján Közepes minősítést kapott.')
        elif(self.atlag()<3.0):
            print(f'{self.nev} a(z) {self.atlag()} átlagja alapján Gyenge minősítést kapott.')

tanulo1 = Diak('Atilla',12,[3,4,5,3,5])
tanulo2 = Diak('Rita',11,[3,4,2,3,1])
tanulo3 = Diak('Dezső',14,[])

tanulo1.bemutatkozas()
tanulo1.szinten()

tanulo2.bemutatkozas()
tanulo2.szinten()

tanulo3.bemutatkozas()
tanulo3.szinten()