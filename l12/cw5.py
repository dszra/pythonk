# Napisz program, który próbuje otworzyć i odczytać plik o nazwie nieistniejacy.txt. Użyj bloku
# try...except, aby obsłużyć wyjątek FileNotFoundError i wyświetlić przyjazny komunikat
# użytkownikowi

try:
    with open('nieistniejacy.txt', "r", encoding="utf-8") as f:
    
        plik = f.read()
except FileNotFoundError as e:
    print(f"Błąd, nie znaleziono pliku. {e}")