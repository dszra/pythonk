# Tylko samogłoski: Poproś użytkownika o zdanie. Użyj pętli for oraz instrukcji continue ,
# aby wyświetlić tylko samogłoski z tego zdania. (Wskazówka: if litera not in
# "aeiouy": continue ).

word = input("Wpisz zdanie: \n")

for char in word:
    if char not in "aeiouy":
        continue
    
    print(char)