# Napisz funkcję kalkulator(a, b, operacja) , która przyjmuje dwie liczby i
# string z operacją ( "+" , "-" , "*" lub / "). Funkcja powinna zwracać wynik
# odpowiedniego działania.

def calculator(a, b, operation):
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

num_a = float(input("Podaj pierwszą liczbę: \n"))
num_b = float(input("Podaj drugą liczbę: \n"))
operation = input("Podaj operator -, +, *, /: \n")

print(f"Wynik {operation} podanych liczb to {calculator(num_a, num_b, operation)}")