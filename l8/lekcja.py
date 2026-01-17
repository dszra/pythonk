# num_a = int(input("Podaj liczbę pierwszą: \n"))
# num_b = int(input("Podaj liczbę drugą: \n"))

# try:
#     result = num_a / num_b
# except ValueError:
#     print("Błąd wartości")
# else:
#     print(result)

def oblicz_znizke(cena, procent_znizki):
# Sprawdzamy założenie programisty: zniżka musi być sensowna
    assert 0 <= procent_znizki <= 100, "Procent zniżki musi być między 0 a 100"
    return cena * (procent_znizki / 100)
# To zadziała
print(oblicz_znizke(100, 20))
# To rzuci AssertionError
print(oblicz_znizke(100, 110))