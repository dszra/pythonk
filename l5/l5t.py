# text = "Ala ma kota"
# result = ""
# for znak in text:
#     if znak != " ":
#         result += znak.upper()


# print(result)
# ------------------
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(i * j, end = "\t")
#     print()


# --------------------
# num = int(input("Podaj liczbę: \n"))

# counter = 0

# for i in range(1, num + 1):
#     if num % i == 0:
#         print(i)
#         counter += 1

# print(f"Liczba dzielników: {counter}")

# ------------------

# n = int(input("Podaj liczbę: \n"))
# i = 1
# counter = 0

# while(i <= n):
#     if n % i == 0:
#         print(i)
#         counter += 1
#     i += 1

# print(f"Liczba dzielników {counter}")

# --------------

list1 = ["a", "b", "c", "d", "e", "f", "g"]
list2 = ["a", "b", "c", "d", "e", "w", "f"]

# i = 0

# while i < len(list1):
#     if list1[i] == list2[i]:
#         print(list1[i])
#         print(i)
#     i += 1

for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[j] == list2[i]:
            print(list1[j])