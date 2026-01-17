# Stwórz funkcję rejestruj_uzytkownika(wiek) , która rzuca własnym,
# zdefiniowanym przez Ciebie wyjątkiem WiekNiepoprawnyError , jeśli wiek jest mniejszy niż
# 18. Napisz kod, który wywołuje tę funkcję i obsługuje ten wyjątek
class WiekNiepoprawnyError(Exception):
    pass

def rejestruj_uzytkownika(wiek):
    if wiek < 18:
        raise WiekNiepoprawnyError("Wiek mniejszy niż 18")
    
age = int(input("Podaj wiek: \n"))
try:
    rejestruj_uzytkownika(age)
except WiekNiepoprawnyError as e:
    print(e)
