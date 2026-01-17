# def name(name):
#     print(f"Cześć {name}")
          
# wynik = name("Anna")

# def higher_number(a , b):
#     if a > b:
#         return a
#     else:
#         return b
    
# number_a = int(input("Podaj pierwszą liczbę: \n"))
# number_b = int(input("Podaj drugą liczbę: \n"))

# result = higher_number(number_a, number_b)
    
# print(f"Większa jest liczba {result}")

# def string_lenght(user_string):
#     return len(user_string)

# word = input("Podaj słowo: \n")

# print(f"długość twojego słowa to: {string_lenght(word)}")

z = "tak"
def f():
    global z
    z = "zmień"
    print(z)

print(z)
f()
print(z)