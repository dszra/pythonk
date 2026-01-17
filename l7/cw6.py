# Stwórz domknięcie (closure). Napisz funkcję stworz_licznik() , która
# zwraca funkcję. Każde wywołanie zwróconej funkcji powinno zwiększać wewnętrzny licznik i
# zwracać jego aktualną wartość.

def stworz_licznik():
    counter = 0
    def new_f():
        nonlocal counter
        counter += 1
        return counter
    return new_f


liczba = stworz_licznik()
print(liczba())
print(liczba())
print(liczba())