number = input("Podaj liczbę arabską: \n")
lenght = len(number)
number1 = 0
number2 = 0
number3 = 0
number4 = 0

if lenght >= 1:
    number1 = int(number[len(number) - 1])
if lenght >= 2:
    number2 = int(number[len(number) - 2])
if lenght >= 3:
    number3 = int(number[len(number) - 3])
if lenght >= 4:
    number4 = int(number[len(number) - 4])

if 1 <= number1 <=  3:
    rome1 = "I"
    rome1_result = number1 * rome1
elif number1 == 4:
    rome1_result = "IV"
elif number1 == 5:
    rome1_result = "V"
elif 5 < number1 <= 8:
    rome1 = "I"
    rome1_result = "V" + (rome1 * (number1 -5 ))
elif number1 == 9:
    rome1_result = "IX"
else:
    rome1_result = ""

if 1 <= number2 <= 3:
    rome2 = "X"
    rome2_result = number2 * rome2
elif number2 == 4:
    rome2_result = "XL"
elif number2 == 5:
    rome2_result = "L"
elif 5 < number2 <= 8:
    rome2 = "X"
    rome2_result = "L" + (rome2 * (number2 -5 ))
elif number2 == 9:
    rome2_result = "XC"
else:
    rome2_result = ""

if 1 <= number3 <= 3:
    rome3 = "C"
    rome3_result = number3 * rome3
elif number2 == 4:
    rome3_result = "CD"
elif number3 == 5:
    rome3_result = "D"
elif 5 < number3 <= 8:
    rome3 = "C"
    rome3_result = "D" + (rome3 * (number3 -5 ))
elif number3 == 9:
    rome3_result = "CM"
else:
    rome3_result = ""

if 1 <= number4 <= 3:
    rome4 = "D"
    rome4_result = number4 * rome4
else:
    rome4_result = ""



if int(number) < 4000:
    if len(number) == 1:
        print(rome1_result)        
    elif len(number) == 2:
        print(rome2_result, rome1_result, sep="")
    elif len(number) == 3:
        print(rome3_result, rome2_result, rome1_result, sep="")
    elif len(number) == 4:
        print(rome4_result, rome3_result, rome2_result, rome1_result, sep="")
else:
    print("Liczba jest zbyt duża")


