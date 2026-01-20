# Stwórz klasę danych (@dataclass) o nazwie Film, która będzie przechowywać tytuł (string),
# reżysera (string) i rok_produkcji (integer). Utwórz dwie instancje tej klasy i wyświetl je.

from dataclasses import dataclass

@dataclass
class Film:
    tytul: str
    rezyser: str
    rok_produkcji: int

film1 = Film("Troja", "Berkowicz", 2004)
film2 = Film("Poranek Kojota", "Machulski", 1997)

print(film1)
print(film2)
