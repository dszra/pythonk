# Poproś użytkownika o podanie słowa. Użyj pętli for , aby wyświetlić
# każdą literę tego słowa w osobnej linii, poprzedzoną jej indeksem. Przykład dla "Kot": 0:
# K , 1: o , 2: t 

word = input("Podaj słowo: \n")
i = 0

for char in word:
    print(f"{i}: {char}")
    i += 1