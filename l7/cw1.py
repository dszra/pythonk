# Mając listę słów slowa = ["jabłko", "banan", "kiwi", "gruszka",
# "truskawka"] , użyj list comprehension, aby stworzyć nową listę zawierającą tylko te
# słowa, które mają więcej niż 5 liter

slowa = ["jabłko", "banan", "kiwi", "gruszka", "truskawka", "poziomka", "mandarynka", "lichi", "ananas"]

sl_dl_5 = [i for i in slowa if len(i) > 5]
print(sl_dl_5)