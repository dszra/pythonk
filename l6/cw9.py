# Napisz funkcję silnia(n: int) -> int , która oblicza silnię liczby n
# w sposób rekurencyjny (czyli wywołując samą siebie). Pamiętaj o warunku bazowym: silnia
# z 0 to 1. (Wzór: n! = n * (n-1)! ).

def fact(n: int) -> int:
    i = 1
    result = 1
    if n == 0:
        return result
    else:
        while i <= n:
            result = result * i
            i += 1
        return result

print(fact(32))