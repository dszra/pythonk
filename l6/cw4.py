# Zdefiniuj zmienną globalną POZIOM_DOSTEPU = "user" . Napisz
# funkcję, która próbuje zmienić tę zmienną na "admin" bez użycia słowa kluczowego
# global . Wewnątrz funkcji stwórz zmienną lokalną o tej samej nazwie. Wyświetl wartość
# zmiennej wewnątrz i na zewnątrz funkcji, aby zobaczyć różnicę

acc_lvl = "user"
print(f"Przed funkcją: {acc_lvl}")
def change():
    acc_lvl = "admin"
    print(f"Wewnątrz funkcji: {acc_lvl}")
    return acc_lvl
    

print(f"Po funkcji, ale przed wywołaniem: {acc_lvl}")

change()
print(f"Po wywołaniu ale przed przypisaniem: {acc_lvl}")

acc_lvl = change()

print(f"Po fprzypisaniu: {acc_lvl}")