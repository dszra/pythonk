# Używając openpyxl , stwórz plik finanse.xlsx . W
# pierwszej kolumnie umieść nazwy wydatków (np. "Czynsz", "Jedzenie"), a w drugiej ich
# wartości. W komórce poniżej wartości oblicz i wstaw sumę wszystkich wydatków, używając
# formuły Excela (np. =SUM(B1:B2) )


from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Wydatki"

wydatki = [
    ["Czynsz", 2500],
    ["Jedzenie", 1200],
    ["Paliwo", 450],
    ["Internet", 60],
    ["Siłownia", 150]
]

for row in wydatki:
    ws.append(row)

ostatni_wiersz = len(wydatki)
wiersz_sumy = ostatni_wiersz + 1


ws[f"A{wiersz_sumy}"] = "SUMA:"
ws[f"B{wiersz_sumy}"] = f"=SUM(B1:B{ostatni_wiersz})"

wb.save("finanse.xlsx")
