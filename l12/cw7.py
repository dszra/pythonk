# Stwórz klasę Data z atrybutami dzien, miesiac, rok. Dodaj metodę klasy (@classmethod) o
# nazwie ze_stringa, która przyjmuje datę w formacie "DD-MM-RRRR" (np. "25-12-2023") i
# tworzy na jej podstawie obiekt klasy Data. Pamiętaj o konwersji typów na int.

class Data:
    def __init__(self, dzien, miesiac, rok):
        self.dzien = dzien
        self.miesiac = miesiac
        self.rok = rok
        
    @classmethod
    def ze_string(cls, data_str: str):
        rozbite = data_str.split("-")
        dd = int(rozbite[0])
        mm = int(rozbite[1])
        rr = int(rozbite[2])

        return cls(dd, mm, rr)
    def wyswietlenie(self):
        return f"{self.dzien:02d}.{self.miesiac:02d}.{self.rok}"
    
data1 = Data(15, 10, 1995)
data2 = Data.ze_string("14-10-1996")

print(Data.wyswietlenie(data1))
print(Data.wyswietlenie(data2))