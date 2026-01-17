def sumuj_liczby_z_pliku():
    nazwa_pliku = input("Podaj nazwę pliku do odczytu: ")
    suma = 0

    try:
        with open(nazwa_pliku, "r") as plik:
            for linia in plik:
                try:
                    liczba = float(linia.strip())
                    suma += liczba
                except ValueError:
                    continue 

    except FileNotFoundError:
        print(f"Błąd: Plik '{nazwa_pliku}' nie istnieje.")
    except PermissionError:
        print("Błąd: Brak uprawnień do odczytu pliku.")
    
    finally:
        print(f"Obliczona suma: {suma}")


sumuj_liczby_z_pliku()