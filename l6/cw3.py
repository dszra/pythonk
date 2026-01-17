# Napisz funkcję oblicz_srednia(*args) , która przyjmuje dowolną liczbę
# ocen (argumentów pozycyjnych) i zwraca ich średnią arytmetyczną. Jeśli nie podano żadnej
# oceny, powinna zwrócić 0

def cal_aver(*args):
    i = 0
    result = 0
    if not args:
        return 0
    else:
        while i < len(args):
            result = result + args[i]
            i += 1
        result /= i
    
        return result

print(cal_aver(5, 3, 6, 2, 3, 6, 2, 1, 5, 5))