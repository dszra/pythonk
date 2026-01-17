# Stwórz funkcję opis_ksiazki(tytul, autor,
# rok_wydania=2024) . Funkcja powinna zwracać sformatowany string, np. "Książka
# '[Tytuł]' została napisana przez [Autor] i wydana w roku [Rok wydania]." .
# Przetestuj ją, wywołując z argumentami pozycyjnymi i nazwanymi

def book_des(title, author, pub_year = 2024):
    return print(f"Książka {title} została napisana przez {author} i wydana w roku {pub_year}")

book_des("Pianino", "Janek", 1995)