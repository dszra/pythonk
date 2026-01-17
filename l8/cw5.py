# Zmodyfikuj zadanie 1. tak, aby każdy napotkany wyjątek (wraz z jego
# treścią) był zapisywany do pliku log.txt , a program kontynuował działanie. Użyj bloku
# finally , aby upewnić się, że plik z logami jest zawsze zamykany.

class OperationError(Exception):
    pass


while True:
    try:
        result = ""
        num_a = input("Podaj pierwszą liczbę: \n")
        if num_a == "koniec":
            break

        num_b = input("Podaj drugą liczbę: \n")
        if num_b == "koniec":
            break

        operation = input("Podaj operację do wykonania + - / lub *: \n")
        if operation == "koniec":
            break

        num_aint = int(num_a)
        num_bint = int(num_b)

        if operation == "+":
            result = num_aint + num_bint
        elif operation == "-":
            result = num_aint - num_bint
        elif operation == "*":
            result = num_aint * num_bint
        elif operation == "/":
            result = num_aint / num_bint
        else:
            raise OperationError("Niepoprawna operacja\n")
        

        
    except ValueError:
        x = "Podaj poprawną liczbę\n"
        with open("log.txt", "a", encoding="utf-8") as plik:
             plik.write(x)
        print(x)
    except ZeroDivisionError:
        x = "Nie można dzielić przez 0\n"
        with open("log.txt", "a", encoding="utf-8") as plik:
             plik.write(x)
        print(x)
    except OperationError as e:
        with open("log.txt", "a", encoding="utf-8") as plik:
             plik.write(str(e))
        print(e)
    else:
        print(result)
    finally:
         print("Kolejna operacja... \n")