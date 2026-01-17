def rzymska_na_arabska(liczba_rzymska):
    # Słownik przechowujący wartości symboli
    symbole = {
        'i': 1, 'v': 5, 'x': 10, 'l': 50,
        'c': 100, 'd': 500, 'm': 1000
    }

    # Zamiana na małe litery, aby obsłużyć różne przypadki
    liczba_rzymska = liczba_rzymska.lower()
    wynik = 0
    i = 0

    # Iteracja po symbolach
    while i < len(liczba_rzymska):
        obecny_symbol = liczba_rzymska[i]
        obecna_wartosc = symbole.get(obecny_symbol, 0) # Użycie .get() dla bezpieczeństwa

        # Sprawdzenie, czy jest następny symbol
        if i + 1 < len(liczba_rzymska):
            nastepny_symbol = liczba_rzymska[i + 1]
            nastepna_wartosc = symbole.get(nastepny_symbol, 0)

            # Zasada odejmowania (np. IV = 5 - 1 = 4, IX = 10 - 1 = 9)
            if obecna_wartosc < nastepna_wartosc:
                wynik += nastepna_wartosc - obecna_wartosc
                i += 2  # Przeskok o 2 symbole
                continue # Idź do kolejnej iteracji pętli
        
        # Zasada dodawania (jeśli nie ma odejmowania lub jest to ostatni symbol)
        wynik += obecna_wartosc
        i += 1
        
    return wynik

# --- Użycie ---

# Pobieranie danych od użytkownika
num = input("Podaj liczbę rzymską (np. MCMXCIV): \n")

# Konwersja
num_arab = rzymska_na_arabska(num)

# Proste sprawdzenie poprawności symboli (opcjonalne, ale bardzo przydatne)
dozwolone_symbole = set('ivxlcdm')
if not all(c.lower() in dozwolone_symbole for c in num):
     print("Błąd: Liczba zawiera nieprawidłowe symbole rzymskie.")
elif num_arab > 3999:
    print("Błąd: Liczba jest poza dozwolonym zakresem (I do MMMCMXCIX).")
else:
    print(f"Liczba arabska: {num_arab}")