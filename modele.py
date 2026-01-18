from exceptions import MiejsceZajeteError

class MiejsceParkingowe:
    def __init__(self, pietro, rzad, numer):
        self.__pietro = pietro
        self.__rzad = rzad
        self.__numer = numer
        self.__pojazd = None

    @property
    def zajete(self):
        return self.__pojazd is not None

    def zaparkuj(self, pojazd):
        if self.zajete:
            raise MiejsceZajeteError(f"Miejsce R{self.__rzad}M{self.__numer} jest zajęte.")
        self.__pojazd = pojazd

    def __str__(self):
        return f"[{self.__pojazd.nr_rejestracyjny[:3]}]" if self.zajete else f"[{self.__numer}]"

class Pietro:
    def __init__(self, poziom, rzedy, miejsca_w_rzedzie):
        self.poziom = poziom
        self.uklad = [[MiejsceParkingowe(poziom, r + 1, m + 1) for m in range(miejsca_w_rzedzie)] 
                        for r in range(rzedy)]

    def wyswietl_pietro(self):
        print(f"\n--- MAPA PARKINGU: PIĘTRO {self.poziom} ---")
        for i, rzad in enumerate(self.uklad):
            print(f"Rząd {i+1:2}: ", " ".join([str(m) for m in rzad]))
        print("-" * 40)