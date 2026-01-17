age = int(input("Podaj wiek psa: \n"))

if age == 1:
    dog_age = 15
elif age == 2:
    dog_age = 15 + 9
elif age > 2:
    dog_age = 15 + 9 + ((age - 2 ) * 5)
else:
    print("Błąd")
    

print(dog_age)

