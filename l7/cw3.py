# Użyj funkcji map() , aby przekształcić listę imion imiona =
# ["anna", "piotr", "kasia"] w listę imion pisanych wielką literą

imiona = ["anna", "piotr", "kasia"]

imiona_duza = list(map(lambda x: x.capitalize(), imiona))

print(imiona_duza) 