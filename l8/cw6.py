# Napisz funkcję przetworz_dane(dane) , która w bloku
# try...except łapie KeyError (np. przy próbie dostępu do nieistniejącego klucza w
# słowniku), loguje go, a następnie rzuca ( raise ) nowy, własny wyjątek
# BladPrzetwarzaniaDanychError z informacją, którego klucza brakowało.
class BladPrzetwarzania(Exception):
     pass

slownik = {"Kot": 1, "Pies": 2, "Mrówka": 3, "Słoń": 4, "Lew": 5}

def przetworz_dane(dane, key):
    try:            
        print(dane[key])
    except KeyError as e:
        print(f"Błąd")
        raise BladPrzetwarzania(f"Brak klucza {key}") from e
        

    
try:
    przetworz_dane(slownik, "Piess")    
except BladPrzetwarzania as e:
    print(e)
