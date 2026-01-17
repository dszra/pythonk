# Napisz funkcję, która próbuje otworzyć i odczytać plik o podanej nazwie.
# Obsłuż wyjątki FileNotFoundError (gdy pliku nie ma) oraz PermissionError (gdy nie
# ma uprawnień do odczytu)
def file_reader(file_name):
    try:
        plik = open(file_name, "r")
        print(plik.read())
        
    except FileNotFoundError:
        print("Nie znaleziono pliku")
    except PermissionError:
        print("Błąd uprawnień")
    finally:
        if plik:
            plik.close()
            print("Plik został zamknięty")

        
file_reader("log.txt")
