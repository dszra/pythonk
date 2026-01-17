num1 = float(input("Podaj liczbę 1: \n"))
num2 = float(input("Podaj liczbę 2: \n"))

print(f"Wynik dodawania to {num1 + num2}")
print(f"Wynik odejmowania liczby pierwszej od drugiej to {num2 - num1}")
print(f"Wynik odejmowania liczby drugiej od pierwszej to {num1 - num2}")
print(f"Wynik mnożenia to {num1 * num2}")
if num2 == 0:
    print("Liczba druga wynosi 0, nie można dzielic przez 0")
else:
    print(f"Wynik dzielenia liczby pierwszej przez drugą to {num1 / num2}")

if num1 == 0:
    print("Liczba pierwsza wynosi 0, nie można dzielic przez 0")
else:
    print(f"Wynik dzielenia liczby drugiej przez pierwszą to {num2 / num1}")