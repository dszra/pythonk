class Produkt:
    def __init__(self, nazwa, brutto):
        self.nazwa = nazwa
        self.brutto = brutto

    @classmethod
    def z_ceny_netto(cls, netto, vat):
        cena_brutto = netto * (1 + vat)

        return cls(nazwa, cena_brutto)
    
produkt1 = Produkt("Myszka", 123)

print(produkt1.z_ceny_netto(100, 23))