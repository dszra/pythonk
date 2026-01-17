# Użyj funkcji filter() , aby z listy liczb od 1 do 30 wybrać
# tylko liczby pierwsze. (Wskazówka: napisz pomocniczą funkcję czy_pierwsza(n) , która
# sprawdza, czy liczba jest pierwsza)

num = []
for i in range(30):
    num.append(i + 1)

def prime(x: int) -> bool:
    if x < 2:
        return False
    for i in range(2, x):
        if x % i == 0:
            return False
    return True
    
num_filt = list(filter(prime, num))

print(num_filt)