# Stwórz prosty kalkulator, który prosi użytkownika o podanie dwóch liczb i operacji (+, -, *, /).
# Całość umieść w pętli while True , aby program działał do momentu przerwania.
# Użyj bloku try...except do obsługi:
# ValueError , jeśli użytkownik wpisze coś, co nie jest liczbą.
# ZeroDivisionError przy próbie dzielenia przez zero.
# Użyj bloku else , aby wyświetlić wynik tylko wtedy, gdy nie było błędu.
# Użyj bloku finally , aby na koniec każdej iteracji pętli wyświetlić komunikat "Koniec
# obliczeń.".

while True:
    numa = input("Podaj pierwszą liczbę: \n")
    if numa == "koniec":
        break
    
    numb = input("Podaj drugą liczbę: \n")
    if numb == "koniec":
        break

    oper = input("Podaj operator + - * / \n")
    if oper == "koniec":
        break
    
    
    try:
        

        num1 = float(numa)
        num2 = float(numb)
        if oper == "+":
            res = num1 + num2
        elif oper == "-":
            res = num1 - num2
        elif oper == "*":
            res = num1 * num2
        elif oper == "/":
            res = num1 / num2

    except ZeroDivisionError:
        print("Nie można dzielić przez 0")
    except ValueError:
        print("Podaj liczby")
    else:
        print(f"Wynik: {res}")
    finally:
        print("Koniec obliczeń")
