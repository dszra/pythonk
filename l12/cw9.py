# Stwórz klasę KontoBankowe za pomocą @dataclass, która ma atrybut _saldo (prywatne).
# Stwórz właściwość ( @property ) saldo , która tylko odczytuje wartość _saldo .
# Stwórz metodę wplac(kwota) , która dodaje kwotę do salda. Metoda powinna podnosić
# ValueError , jeśli kwota jest ujemna.
# Stwórz metodę wyplac(kwota) , która odejmuje kwotę od salda. Metoda powinna
# podnosić ValueError , jeśli kwota do wypłaty jest ujemna, oraz własny wyjątek
# BrakSrodkowError , jeśli saldo jest niewystarczające.
# Przetestuj działanie klasy, obsługując wszystkie możliwe wyjątki

from dataclasses import dataclass

class BrakSrodkowError(Exception):
    pass


@dataclass
class KontoBankowe:
    _saldo: int

    @property
    def saldo(self):
        return self._saldo
    @saldo.setter
    def saldo(self, kwota):
        if kwota >= 0:
            self._saldo += kwota
            return self._saldo
        else:
            raise ValueError("kwota nie może być ujemna")
    @saldo.setter
    def wyplac(self, kwota):
        if self._saldo <= 0:
            raise BrakSrodkowError("Brak środków na koncie")
        
        if kwota >= 0:            
            test = self._saldo -kwota
            if test < 0:
                raise BrakSrodkowError("Za mało środków na koncie, aby wypłacić taką kwotę")
            else:
                self._saldo = test
                return self._saldo
        else:
            raise ValueError("kwota nie może być ujemna")

try:        
    kwota = KontoBankowe(300)
    print(kwota.saldo)
    kwota.saldo = 10
    print(kwota.saldo)
    kwota.wyplac = 10
    print(kwota.saldo)
    kwota.wyplac = 310
    print(kwota.saldo)


except ValueError as e:
    print(e)
except BrakSrodkowError as e:
    print(e)