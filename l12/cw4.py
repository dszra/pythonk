# Napisz funkcję bezpieczne_dzielenie(a, b), która zwraca wynik dzielenia a / b. Użyj bloku
# try...except, aby obsłużyć błąd ZeroDivisionError. Jeśli wystąpi ten błąd, funkcja powinna
# zwrócić None i wyświetlić komunikat "Błąd: Dzielenie przez zero!"

def bezpieczne_dzielenie(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        print("Błąd: dzielenie przez zero")
        return None
        
# try:
#     print(bezpieczne_dzielenie(4, 0))
# except ZeroDivisionError as e:
#     print(e)

wynik = bezpieczne_dzielenie(4, 0)
print(wynik)


    
    