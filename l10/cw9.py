# Stwórz klasę RejestracjaUzytkownika. W konstruktorze init przyjmuj email i haslo.
# Wewnątrz konstruktora dodaj walidację:
# Sprawdź, czy email zawiera znak @ . Jeśli nie, podnieś wyjątek ValueError z
# odpowiednim komunikatem.
# Sprawdź, czy haslo ma co najmniej 8 znaków. Jeśli nie, podnieś ValueError. Użyj bloku
# try...except, aby przetestować tworzenie obiektów z poprawnymi i niepoprawnymi
# danymi. (challenge)

class RejestracjaUzytkownika:
    def __init__(self, email, haslo):
        self.email = email
        self.haslo = haslo
    
        if "@" not in email:
            raise ValueError("Nieprawidłowy adres email")
        
        if len(haslo) < 8:
            raise ValueError("Hasło zbyt krótkie")
        print(f"Użytkownik {self.email} został zarejestrowany")

try:        
    uzytkownik1 = RejestracjaUzytkownika("dom@dd.pl", "123456789")
    uzytkownik2 = RejestracjaUzytkownika("dom@dd.pl", "12345678")
    uzytkownik3 = RejestracjaUzytkownika("dom@dd.pl", "1234567")
    uzytkownik4 = RejestracjaUzytkownika("domdd.pl", "123456789")
except ValueError as e:
    print(f"Błąd: {e}")
