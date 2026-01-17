# Napisz funkcję wielokrotne_powitanie(imie: str, ilosc:
# int) -> None , która wyświetla powitanie f"Cześć, {imie}!" tyle razy, ile wynosi
# ilosc . Ta funkcja nie powinna niczego zwracać.

def multi_welcome(name: str, quantity: int) -> None:
    i = 0
    while i < quantity:
        print(f"Cześć, {name}")
        i += 1


multi_welcome("Dominik", 5) 