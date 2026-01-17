# Stwórz funkcję oblicz_srednia(lista_ocen) , która zwraca średnią z
# listy. Użyj assert , aby upewnić się, że przekazana lista nie jest pusta

def oblicz_srednia(lista_ocen):
    assert lista_ocen is not None, "Lista pusta"
    assert len(lista_ocen) != 0, "Nie dziel przez 0"

    return sum(lista_ocen) / len(lista_ocen)

lista_ocen1 = [1, 2, 3, 4, 5, 6]
lista_ocen2 = []

print(oblicz_srednia(lista_ocen1))
print(oblicz_srednia(lista_ocen2))
    
