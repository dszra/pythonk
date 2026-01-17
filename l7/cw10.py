# Masz listę słowników reprezentujących
# użytkowników:
# Napisz jednolinijkowy kod (używając kombinacji filter , map lub list comprehension),
# który zwróci listę imion aktywnych użytkowników, którzy mają 18 lat lub więcej, pisanych
# wielkimi literami.
# uzytkownicy = [
# {"imie": "Jan", "wiek": 30, "aktywny": True},
# {"imie": "Anna", "wiek": 17, "aktywny": False},
# {"imie": "Piotr", "wiek": 25, "aktywny": True}


uzytkownicy = [
{"imie": "Jan", "wiek": 30, "aktywny": True},
{"imie": "Anna", "wiek": 17, "aktywny": False},
{"imie": "Piotr", "wiek": 25, "aktywny": True},
{"imie": "Zofia", "wiek": 18, "aktywny": False},
{"imie": "Karol", "wiek": 25, "aktywny": False},
{"imie": "Adam", "wiek": 33, "aktywny": True},
{"imie": "Krzysztof", "wiek": 19, "aktywny": False}]

active18 = list(map(lambda i: i["imie"].upper(), filter(lambda y: y["wiek"] >= 18 and y["aktywny"], uzytkownicy)))

print(active18)
