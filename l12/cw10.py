# Stwórz metaklasę MetaWalidujMetody, która podczas tworzenia nowej klasy sprawdza, czy
# wszystkie jej metody (poza metodami "magicznymi", czyli zaczynającymi się od __) mają
# docstring. Jeśli któraś metoda go nie ma, metaklasa powinna podnieść TypeError z
# informacją, która metoda wymaga dokumentacji. Przetestuj ją, tworząc klasę z poprawnie i
# niepoprawnie udokumentowanymi metodami.

class MetaWalidujMetody(type):
    def __new__(cls, nazwa_klasy, bazy, atrybuty):
        for nazwa_atrybutu, wartosc in atrybuty.items():
            if callable(wartosc) and not nazwa_atrybutu.startswith("__"):
                if not wartosc.__doc__:
                    raise TypeError(
                        f"Metoda '{nazwa_atrybutu}' w klasie '{nazwa_klasy}' "
                        f"musi posiadać docstring!"
                    )
        return super().__new__(cls, nazwa_klasy, bazy, atrybuty)

class Kalkulator(metaclass=MetaWalidujMetody):
    def dodaj(self, a, b):
        """Zwraca sumę dwóch liczb."""
        return a + b

    def odejmij(self, a, b):
        """Zwraca różnicę dwóch liczb."""
        return a - b

# Teraz to zadziała:
print("Klasa 'Kalkulator' została utworzona poprawnie!")

try:
    class BlednaKlasa(metaclass=MetaWalidujMetody):
        def przywitanie(self):
            # Brak docstringa!
            print("Cześć!")
            
except TypeError as e:
    print(f"Przechwycono oczekiwany błąd: {e}")