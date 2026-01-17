# def fabryka_mnoznikow(czynnik):
#     def mnoz(liczba):
# # Ta funkcja 'pamięta' wartość 'czynnik' z otaczającego zakresu
#         return liczba * czynnik
#     return mnoz
# # Tworzymy funkcję, która będzie mnożyć przez 3
# razy3 = fabryka_mnoznikow(3)
# # Tworzymy funkcję, która będzie mnożyć przez 10
# razy10 = fabryka_mnoznikow(10)
# # print(razy3(5))
# # print(razy10(5))

# slowa = ["jabłko", "banan", "kiwi", "gruszka", "truskawka"]

# slowa_dluzsze_niz_5 = [word for word in slowa if len(word) > 5]
# print(slowa_dluzsze_niz_5)

oceny = {"Jan": 4, "Anna": 5, "Piotr": 3, "Wasia": 4}

oceny_posortowane = sorted(oceny.items(), key=lambda ocena: ocena[1], reverse=True)

print(oceny_posortowane)