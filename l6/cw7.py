# Stwórz funkcję analiza_listy(lista: list[int]) , która
# przyjmuje listę liczb i zwraca krotkę zawierającą trzy wartości: minimum, maksimum i sumę
# elementów z listy.

def list_anali(list: list[int]):
    minimum = min(list)
    maximum = max(list)
    summ = sum(list)
               
    return minimum, maximum, summ

my_list = [1, 2, 3, 4, 5]

print(list_anali(my_list))


