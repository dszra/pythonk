class Kalkulator:

    def __init__(self, a, b):
        self.a = a
        self.b = b

    
    def dodaj(self, c):
        return self.a + self.b + c
    
    
    def odejmij(a, b):
        return a - b
    
    
    def pomnoz(a, b):
        return a * b
    
   
    def podziel(a, b):
        if b == 0:
            return "nie można dzielić przez 0"
        else:
            return a / b
        
# print(Kalkulator.dodaj(5,3))
print(Kalkulator.odejmij(5, 3))
print(Kalkulator.pomnoz(5, 3))
print(Kalkulator.podziel(5, 3))

kalk = Kalkulator(5, 3)
print(kalk.dodaj(6))
print(kalk.odejmij(5, 3))
