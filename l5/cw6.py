# Program "myśli" o liczbie (np. sekret = 42 ).
# Użyj pętli while True , aby w nieskończoność prosić użytkownika o podanie liczby.
# Wewnątrz pętli, sprawdź, czy podana liczba jest równa sekretnej. Jeśli tak, wyświetl
# gratulacje i użyj break , aby zakończyć grę. Jeśli nie, poinformuj, że to zła liczba.

number = 16

while True:
    user_number = int(input("Podaj liczbę: \n"))
    if user_number == number:
        print("Gratulacje")
        break
    else:
        print("Zła liczba, spróbuj ponownie")
