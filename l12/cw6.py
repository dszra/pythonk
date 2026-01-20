# Stwórz własny wyjątek InvalidPasswordError. Następnie napisz funkcję ustaw_haslo(haslo),
# która sprawdza, czy hasło ma co najmniej 8 znaków. Jeśli nie, funkcja powinna podnieść
# (raise) wyjątek InvalidPasswordError z odpowiednim komunikatem. Napisz kod, który
# testuje tę funkcję w bloku try...except

class InvalidPasswordError(Exception):
    pass

def ustaw_haslo(haslo):
    if len(haslo) >= 8:
        return "hasło zapisane"
    else:
        raise InvalidPasswordError("Hasło za krótkie, powinno mieć co najmniej 8 znaków")
    
try:
    print(ustaw_haslo(input("Podaj hasło mający przynajmniej 8 znaków: ")))
except InvalidPasswordError as e:
    print(e)