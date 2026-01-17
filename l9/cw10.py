import json
from pathlib import Path

def wczytaj_zadania(nazwa_pliku):
    sciezka = Path(nazwa_pliku)
    if not sciezka.exists():
        return []
    
    try:
        with open(nazwa_pliku, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Błąd odczytu pliku. Rozpoczynanie z pustą listą.")
        return []

def zapisz_zadania(nazwa_pliku, zadania):
    """Zapisuje listę zadań do pliku JSON."""
    with open(nazwa_pliku, "w", encoding="utf-8") as f:
        json.dump(zadania, f, indent=4, ensure_ascii=False)

def main():
    plik_danych = "zadania.json"
    zadania = wczytaj_zadania(plik_danych)
    
    while True:
        print("\n--- LISTA ZADAŃ ---")
        print("1. Dodaj zadanie")
        print("2. Wyświetl zadania")
        print("3. Zapisz i wyjdź")
        
        wybor = input("Wybierz opcję (1-3): ")
        
        if wybor == "1":
            tresc = input("Wpisz treść zadania: ")
            zadania.append({"tresc": tresc, "status": "do zrobienia"})
            print("Dodano zadanie!")
            
        elif wybor == "2":
            if not zadania:
                print("Lista jest pusta.")
            else:
                print("\nTwoje zadania:")
                for i, z in enumerate(zadania, 1):
                    print(f"{i}. [{z['status']}] {z['tresc']}")
                    
        elif wybor == "3":
            zapisz_zadania(plik_danych, zadania)
            print("Zadania zostały zapisane. Do widzenia!")
            break
        else:
            print("Nieprawidłowy wybór. Spróbuj ponownie.")

if __name__ == "__main__":
    main()