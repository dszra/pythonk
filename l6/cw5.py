# Weź funkcję kalkulator. Dodaj do niej pełne
# adnotacje typów dla wszystkich parametrów i wartości zwracanej. Napisz również
# kompletny docstring opisujący jej działanie

def calculator(a: float, b: float, operation: str):
    """
    Funkcja wykonuje podstawowe działania matematyczne na dwóch liczbach.

    Na podstawie przekazanego operatora wykonuje dodawanie, odejmowanie,
    mnożenie lub dzielenie. W przypadku próby dzielenia przez 0
    zwraca komunikat błędu. Jeśli operator jest niepoprawny,
    wypisuje informację o błędnych danych.

    Parametry:
    a (float): pierwsza liczba
    b (float): druga liczba
    operation (str): operator matematyczny ("+", "-", "*", "/")

    Zwraca:
    wynik działania matematycznego lub komunikat błędu
    """
    if operation == "-":
        return a - b
    elif operation == "+":
        return a + b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "błąd, nie dziel przez 0"
        else:
            return a / b
    else:
        print("Złe dane")
