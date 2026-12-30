import random


class Pirat:

    piratov = 1
    maxgold = [0,0]
    maxbol = [0,0]
    pustih = [15,0]

    def __init__(self,name,shlupka):
        self.n = Pirat.piratov
        Pirat.piratov += 1
        self.name = name
        self.bagajSoderj = []
        if shlupka<=60:
            self.shlupka = shlupka
        else:
            self.shlupka = 60

    def poshel(self):
        print(str(self.n)+' POSHOL!')
        self.grabej()
        self.pidschet()

    def grabej(self):
        while self.shlupka > 3:
            a = random.randint(4,10)
            if a <= self.shlupka:
                self.shlupka -= a
                self.bagajSoderj.append(Sunduk().sod)
        print('Pirat '+str(self.name)+' uehal')

    def pidschet(self):
        self.gold = 0
        self.bol = 0
        self.pustih = 0
        for i in range(len(self.bagajSoderj)):
            if self.bagajSoderj[i]:
                print(self.bagajSoderj[i])
                if self.bagajSoderj[i][1]=='b':
                    self.bol += self.bagajSoderj[i][0]
                if self.bagajSoderj[i][1]=='z':
                    self.gold += self.bagajSoderj[i][0]
            else:
                self.pustih += 1

        Pirat.maxbol = self.stata(Pirat.maxbol,self.bol)

        Pirat.maxgold = self.stata(Pirat.maxgold,self.gold)

        Pirat.pustih = self.stata(Pirat.pustih,self.pustih,True)

    def stata(self,a,b,m = False):
        if a[0] == b:
            a.append(self.name)
        if m:
            if a[0] > b:
                a = [b,self.name]
        else:
            if a[0] < b:
                a = [b,self.name]
        return a

    def __str__(self):
        return str(self.name)+': '+str(len(self.bagajSoderj))+'\n'+'bolezniy: '+str(self.bol)+'\n'+'goldiy: '+str(self.gold)+'\n'+'pustih: '+str(self.pustih)+'\n'


class Sunduk:
    def __init__(self):
        self.sod = None
        a = random.randint(0,2)
        if a == 0:
            self.sod = (random.randint(15,100),'z')
        if a == 1:
            self.sod = (random.randint(3,10),'b')

if input()=='A':
    pirat1 = Pirat('Grr',60)
    pirat2 = Pirat('Arr',60)
    pirat3 = Pirat('Brr',60)
    pirat4 = Pirat('Trr',60)
else:
    pirat1 = Pirat(input(),int(input()))
    pirat2 = Pirat(input(),int(input()))
    pirat3 = Pirat(input(),int(input()))
    pirat4 = Pirat(input(),int(input()))

pirat1.poshel()
pirat2.poshel()
pirat3.poshel()
pirat4.poshel()

print(pirat1)
print(pirat2)
print(pirat3)
print(pirat4)

print('max bolezniy '+str(Pirat.maxbol[0])+' y '+str(Pirat.maxbol[1:]))
print('max goldiy '+str(Pirat.maxgold[0])+' y '+str(Pirat.maxgold[1:]))
print('min pustiyh '+str(Pirat.pustih[0])+' y '+str(Pirat.pustih[1:]))

print('esli vi zapustili mou programmu i vpisali 8 poley dliy vvoda to navernoe vam ne vseravno, pomogite i skajite chego nehvataet')
pomosh = input()
print("kstati vi mogli vvesti 'A' i pirati bi sozdalisi Automatom")
f=open('pomogite.txt', 'w')
f.write(pomosh)
f.close()