def oblicz_pole_prostokata(a, b):
    """
    Powyższa funkcja przyjmuje dwie wartości do przetworzenia wewnątrz
    """
    pole = a * b # Tutaj obliczane jest pole na podstawie wartości pobranych przez funkcję
    return pole # Tutaj zwracana jest wartość zmiennej pole obliczonej wewnątrz funkcji
"""
Zmienne bok_a i bok_b to wartości podawane następnie do funkcji
"""
bok_a = 10
bok_b = 20


wynik = oblicz_pole_prostokata(bok_a, bok_b) #Przypisujemy funkcję do zmiennej wynik. Funkcja otrzymuje dwa argumenty bok_a i bok_b
print(f"Pole prostokąta o bokach {bok_a} i {bok_b} wynosi {wynik}.") #Wyświetlamy wynik powyższych działań na ekranie