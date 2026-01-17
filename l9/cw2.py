# Licznik słów: Stwórz program, który pyta o nazwę pliku, odczytuje go, a następnie zlicza i
# wyświetla całkowitą liczbę słów w tym pliku. Obsłuż błąd FileNotFoundError , jeśli plik nie
# istnieje.

file = input("Podaj nazwę pliku: \n")
try:
    with open(file, "r", encoding="utf-8") as f:
    
        words = f.read().split()
        lenght = len(words)
        print(lenght)
except(FileNotFoundError):
    print("nie znaleziono pliku")

    