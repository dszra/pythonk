# Zaprojektuj hierarchię klas: Instrument -> Strunowy i Dety. Następnie Gitara (dziedziczy po
# Strunowy) i Trabka (dziedziczy po Dety). Klasa Instrument powinna mieć metodę graj(),
# która zwraca ogólny komunikat. Każda kolejna klasa w hierarchii powinna nadpisywać tę
# metodę, dodając coś od siebie i wywołując wersję z klasy nadrzędnej za pomocą
# super().graj().
# Instrument.graj() -> "Wydaje dźwięk."
# Strunowy.graj() -> "Wydaje dźwięk. [Szarpnięcie struny]"
# Gitara.graj() -> "Wydaje dźwięk. [Szarpnięcie struny] [Akord G-dur]" (challenge)

class Instrument:
    def graj(self):
        return "Wydaje dźwięk"

class Strunowy(Instrument):
    def graj(self):
        baza = super().graj()
        return f"{baza} [szarpnięcie struny]"
    
class Gitara(Strunowy):
    def graj(self):
        baza = super().graj()
        return f"{baza} [akord 6]"
    
class Dety(Instrument):
    def graj(self):
        baza = super().graj()
        return f"{baza} [dęcie]"
    
class Trabka(Dety):
    def graj(self):
        baza = super().graj()
        return f"{baza} [akord 2]"
    
wszystko = Instrument()
print(wszystko.graj())

struna = Strunowy()
print(struna.graj())

gitara = Gitara()
print(gitara.graj())

dety = Dety()
print(dety.graj())

trabka = Trabka()
print(trabka.graj())



        