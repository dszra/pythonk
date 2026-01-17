# Napisz funkcję pobierz_wartosc(slownik,
# klucz) , która bezpiecznie zwraca wartość dla danego klucza. Jeśli klucza nie ma, funkcja
# nie powinna rzucać błędu, tylko zwracać None . Zrób to bez użycia try...except
# (wskazówka: metoda .get() ). Następnie napisz drugą wersję z użyciem try...except
# KeyError 


slownik = {"Kot": 1, "Pies": 2, "Mrówka": 3, "Słoń": 4, "Lew": 5}

def pobierz_wartosc(slownik, klucz):
    print(slownik.get(klucz))

pobierz_wartosc(slownik, "Pies")
pobierz_wartosc(slownik, "Piess")

def pobierz_wartosc2(slownik, klucz):
    try:
        print(slownik[klucz])
    except KeyError:
        print("None")

pobierz_wartosc2(slownik, "Pies")
pobierz_wartosc2(slownik, "Piess")


