# Napisz funkcję stworz_profil(imie, **dane_dodatkowe) , która
# przyjmuje imię oraz dowolną liczbę nazwanych argumentów (np. wiek=30 ,
# miasto="Warszawa" ). Funkcja powinna zwrócić słownik z profilem użytkownika, gdzie
# klucz 'imie' jest obowiązkowy, a reszta danych jest pobierana z **dane_dodatkowe 

def create_profile(name, **add_info):
    profile = {name}
    profile.update(add_info)
    # return name, add_info
    return {"name": name, **add_info}
    # return profile


print(create_profile("Jan", age = 30, prof = "mechanik", country = "Polska"))