from abc import ABC, abstractmethod

class Pojazd(ABC):
    def __init__(self, nr_rejestracyjny):
        self.nr_rejestracyjny = nr_rejestracyjny

    @abstractmethod
    def nazwa_kategorii(self): pass

    @abstractmethod
    def stawka_godzinowa(self): pass

class Osobowy(Pojazd):
    def nazwa_kategorii(self): return "Osobowy"
    def stawka_godzinowa(self): return 5.0

class Motocykl(Pojazd):
    def nazwa_kategorii(self): return "Motocykl"
    def stawka_godzinowa(self): return 3.0

class Dostawczy(Pojazd):
    def nazwa_kategorii(self): return "Dostawczy"
    def stawka_godzinowa(self): return 10.0

class PojazdFactory:
    @staticmethod
    def stworz_pojazd(typ, rejestracja):
        opcje = {"1": Osobowy, "2": Motocykl, "3": Dostawczy}
        if typ in opcje:
            return opcje[typ](rejestracja)
        raise ValueError("Nieznany typ pojazdu.")