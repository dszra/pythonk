# Podanie liczby rzymskiej i od razu konwersja jej na małe litery
num = input("Podaj liczbę rzymską od I do MMMCMXCIX: \n").lower()

i = 0 # Zmienna do działania pętli przeliczania liczby rzymskiej na arabską
j = 0 # Zmienna do działania pętli sprawdzającej poprawność liczby
w = 1 # Zmienna do sprawdzania czy nie ma za dużo powtórzeń obok siebie
e = 0 # Zmienna do kontroli czy błąd
num_arab = 0 # Liczba arabska

# Pętla do przeliczania liczby z rzymskiej na arabską
while i < len(num):
    if num[i] == "i":
        if (i + 1) < len(num):
            if num[i + 1] == "v":
                num_arab += 4
                i += 2
                continue
            if num[i + 1] == "x":
                num_arab += 9
                i += 2
                continue
        num_arab += 1  
    
    if num[i] == "v":
        num_arab += 5

    if num[i] == "x":
        if(i + 1) < len(num):
            if num[i + 1] == "l":
                num_arab += 40
                i += 2
                continue
            if num[i + 1] == "c":
                num_arab += 90
                i += 2
                continue
        num_arab += 10

    if num[i] == "l":
        num_arab += 50

    if num[i] == "c":
        if(i + 1) < len(num):
            if num[i + 1] == "d":
                num_arab += 400
                i += 2
                continue
            if num[i + 1] == "m":
                num_arab += 900
                i += 2
                continue
        num_arab += 100

    if num[i] == "d":
        num_arab += 500

    if num[i] == "m":
        num_arab += 1000
    i += 1

# Pętla do kontroli czy liczba rzymska składa się ze znaków I, V, X, L, C, D, M oraz czy nie postawiliśmy za dużo znaków tego samego typu obok siebie
while j < len(num):
    if num[j] == "i" or num[j] == "v" or num[j] == "x" or num[j] == "l" or num[j] == "c" or num[j] == "d" or num[j] == "m":
        if (j + 1) < len(num):
            if num[j] == "i" or num[j] == "x" or num[j] == "c" or num[j] == "m":
                if num[j] == num[j + 1]:
                    w += 1
                    if w > 3:                        
                        e = 1
                        break
                else:
                    w = 1
            else:
                if num[j] == num[j + 1]:
                    e = 1
                    break
        j += 1
    else:
        e = 1
        break

if num_arab > 3999 or e == 1:
    print("Błąd, nieprawidłowa liczba")
else:
    print(num_arab)
