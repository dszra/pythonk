# Napisz program, który w pętli prosi użytkownika o podanie dwóch
# liczb i operacji ( + , - , * , / ). Zaimplementuj pełną obsługę błędów ValueError (gdy
# dane nie są liczbami) i ZeroDivisionError . Dodaj blok else do wyświetlania wyniku i
# finally z komunikatem "Kolejna operacja...".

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
            raise OperationError("Niepoprawna operacja")
        

        
    except ValueError:
        print("Podaj poprawną liczbę")
    except ZeroDivisionError:
        print("Nie można dzielić przez 0")
    except OperationError as e:
        print(e)
    else:
        print(result)
    finally:
         print("Kolejna operacja... \n")

        