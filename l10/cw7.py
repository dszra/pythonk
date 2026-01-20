# Stwórz klasę Telewizor. Użyj enkapsulacji, aby ukryć następujące atrybuty: kanal
# (domyślnie 1), glosnosc (domyślnie 10), __wlaczony (domyślnie False). Stwórz publiczne
# metody do zarządzania telewizorem:
# wlacz() i wylacz()
# zmien_kanal(numer) : kanał można zmienić tylko, gdy TV jest włączony.
# glosniej() i ciszej() : głośność można regulować w zakresie 0-100 i tylko, gdy TV
# jest włączony.
# info(): wyświetla aktualny stan (włączony/wyłączony, kanał, głośność). Przetestuj, czy
# nie da się zmienić kanału na wyłączonym telewizorze lub ustawić głośności powyżej
# 100. (challenge)

class Telewizor:
    def __init__(self, kanal=1, glosnosc=10, wlaczony=False):
        self.__kanal = kanal
        self.__glosnosc = glosnosc
        self.__wlaczony = wlaczony

    def glosniej(self):
        if self.__wlaczony == True and self.__glosnosc < 100:
            self.__glosnosc += 1
            return print(f"Głośność zwiększona, obecnie wynosi: {self.__glosnosc}")
        elif self.__wlaczony == True:
            return print("Głośność maksymalna, wynosi 100")
        return print("Telewizor wyłączony, musisz najpierw go włączyć")
    
    def ciszej(self):
        if self.__wlaczony == True and self.__glosnosc > 0:
            self.__glosnosc -= 1
            return print(f"głośność zmniejszona, obecnei wynosi {self.__glosnosc}")
        elif self.__wlaczony == True:
            return print("Głośność wynosi 0, nie można bardziej sciszyć")
        return print("Telewizor wyłączony, musisz najpierw go włączyć")
    
    def wlacz(self):
        self.__wlaczony = True
        return print("Telewizor włączony")
    
    def wylacz(self):
        self.__wlaczony = False
        return print("Telewizor wyłączony")
    
    def zmien_kanal(self, nkanal):
        if self.__wlaczony == True:
            self.__kanal = nkanal
            return print(f"nowy kanał: {self.__kanal}")
        return print("Telewizor wyłączony, musisz najpierw go włączyć")
        

    def info(self):
        if self.__wlaczony == False:
            return print("Telewizor wyłączony")
        return print(f"Telewizor włączony: {self.__wlaczony}, kanał: {self.__kanal}, głośność: {self.__glosnosc}")
    

    

tv = Telewizor()
tv.info()
tv.glosniej()
tv.zmien_kanal(8)
tv.wlacz()
tv.info()
tv.glosniej()
for i in range(90):
    tv.glosniej()
tv.zmien_kanal(50)
tv.ciszej()
tv.info()

