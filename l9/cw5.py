# Masz listę słowników: produkty = [{"nazwa": "Mleko", "cena":
# 3.50}, {"nazwa": "Chleb", "cena": 4.20}] . Zapisz te dane do pliku produkty.csv ,
# gdzie pierwszy wiersz to nagłówki ("nazwa", "cena").

import csv

produkty = [{"nazwa": "Mleko", "cena": 3.50}, {"nazwa": "Chleb", "cena": 4.20}]

pola = ["nazwa", "cena"]

with open("produkty.csv", "w", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=pola, delimiter=";")
    writer.writeheader()
    writer.writerows(produkty)
