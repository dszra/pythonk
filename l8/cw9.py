# Pokaż, jak instrukcja with open(...) as f: upraszcza
# kod z zadania 3, eliminując potrzebę jawnego używania bloku finally do zamykania
# pliku

def file_reader_with(file_name):
    try:
        with open(file_name, "r") as plik:
            print(plik.read())
            
    except FileNotFoundError:
        print("Nie znaleziono pliku")

file_reader_with("log.txt")