from modele import Pietro
from pojazdy import PojazdFactory
from exceptions import ParkingError

class ParkingApp:
    def __init__(self):
        # 3 piętra, każde ma 4 rzędy po 6 miejsc
        self.garaz = [Pietro(0, 4, 6), Pietro(1, 4, 6), Pietro(2, 4, 6)]
        self.historia = []

    def wyswietl_raport(self):
        print("\n" + "="*50)
        print("RAPORT KOŃCOWY - ZAKOŃCZENIE PRACY")
        print("="*50)
        suma = 0
        for h in self.historia:
            koszt = h['pojazd'].stawka_godzinowa() * h['godziny']
            print(f"Rej: {h['pojazd'].nr_rejestracyjny:8} | P:{h['pietro']} R:{h['rzad']}M:{h['miejsce']} | Koszt: {koszt:.2f} PLN")
            suma += koszt
        print("-" * 50)
        print(f"SUMA PRZYCHODÓW: {suma:.2f} PLN")
        print("="*50)

    def menu(self):
        while True:
            print("\n=== SYSTEM PARKINGOWY 2.0 ===")
            for i, p in enumerate(self.garaz):
                print(f"Piętro {p.poziom}")
            print("x. Wyjście i Raport")

            wybor = input("Wybierz piętro: ")
            if wybor == "x":
                self.wyswietl_raport()
                break

            try:
                pietro = self.garaz[int(wybor)]
                self.parkuj_pojazd(pietro)
            except (ValueError, IndexError):
                print("Błąd: Nieprawidłowy wybór piętra.")

    def parkuj_pojazd(self, pietro):
        try:
            # 1. Dane o pojeździe
            print("\n1. Osobowy | 2. Motocykl | 3. Dostawczy")
            typ = input("Typ pojazdu: ")
            rej = input("Nr rejestracyjny: ").upper()
            czas = int(input("Ile godzin postoju? "))
            pojazd = PojazdFactory.stworz_pojazd(typ, rej)

            # 2. Wybór miejsca (układ kinowy)
            pietro.wyswietl_pietro()
            koordynaty = input("Podaj RZĄD i MIEJSCE (np. 1 5): ").split()
            r_idx, m_idx = int(koordynaty[0]) - 1, int(koordynaty[1]) - 1

            # 3. Akcja
            pietro.uklad[r_idx][m_idx].zaparkuj(pojazd)
            
            # Zapis do historii
            self.historia.append({
                'pojazd': pojazd, 'pietro': pietro.poziom, 
                'rzad': r_idx + 1, 'miejsce': m_idx + 1, 'godziny': czas
            })

            print("\n>>> MIEJSCE ZAREZERWOWANE! <<<")
            pietro.wyswietl_pietro()
            input("Naciśnij Enter...")

        except ParkingError as e:
            print(f"\n[BŁĄD] {e}")
        except Exception as e:
            print(f"\n[SYSTEM BŁĄD] {e}")

if __name__ == "__main__":
    app = ParkingApp()
    app.menu()