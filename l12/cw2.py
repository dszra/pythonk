# Stwórz klasę Uzytkownik z atrybutem _wiek. Użyj dekoratora @property, aby stworzyć
# właściwość wiek. Getter powinien zwracać wiek, a setter powinien sprawdzać, czy podany
# wiek jest w zakresie od 0 do 120. Jeśli nie jest, powinien wyświetlić komunikat błędu i nie
# zmieniać wartości.

class Uzytkownik:
    def __init__(self, wiek):
        self._wiek = wiek
        
    @property
    def wiek_uzytkownika(self):
        return self._wiek
    
    @wiek_uzytkownika.setter
    def wiek_uzytkownika(self, nowa_wartosc):
            if 0 <= nowa_wartosc <= 120:
                self._wiek = nowa_wartosc
                return "wiek prawidłowy"
            else:
                 raise ValueError("Wiek poza zakresem 0-120")
            
            
uzytkownik1 = Uzytkownik(50)
print(uzytkownik1.wiek_uzytkownika)
uzytkownik2= Uzytkownik(30)
try:
    uzytkownik1.wiek_uzytkownika = 180
    print(uzytkownik1.wiek_uzytkownika)
except ValueError as e:
     print(e)

print(uzytkownik1.wiek_uzytkownika)

try:
    uzytkownik2.wiek_uzytkownika = 100
    print(uzytkownik2.wiek_uzytkownika)
except ValueError as e:
     print(e)
    
print(uzytkownik2.wiek_uzytkownika)