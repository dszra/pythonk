# Rozbuduj funkcję do walidacji hasła. Powinna ona zwracać listę
# wszystkich błędów walidacji, zamiast rzucać wyjątkiem po pierwszym napotkanym
# problemie. Jeśli lista błędów nie jest pusta, rzuć własnym wyjątkiem BladWalidacjiError ,
# przekazując do niego tę listę.

class BladWalidacjiHaslaError(Exception):
    """Wyjątek zgłaszany, gdy hasło nie spełnia wymagań."""
    pass

class BladWalidacjiError(Exception):
    """Wyjątek zawierający listę wszystkich błędów."""
    def __init__(self, lista_bledow):
        self.lista_bledow = lista_bledow
        super().__init__(f"Znaleziono błędy: {', '.join(lista_bledow)}")

def sprawdz_haslo(haslo: str):
    bledy = []

    if len(haslo) < 8:
        bledy.append("Hasło jest za krótkie (minimum 8 znaków).")
    
    if not any(char.isdigit() for char in haslo):
        bledy.append("Hasło musi zawierać co najmniej jedną cyfrę.")

    # Jeśli lista nie jest pusta, rzucamy zbiorczym wyjątkiem
    if bledy:
        raise BladWalidacjiError(bledy)
    
    print("Hasło jest poprawne.")

# Testowanie
try:
    sprawdz_haslo("abc") # Mało znaków i brak cyfry
except BladWalidacjiError as e:
    print(f"Złapano błędy: {e.lista_bledow}")