from abc import ABC, abstractmethod


class Samochod(ABC):
    def __init__(self, id, marka, model, cena):
        self.id = id
        self.marka = marka
        self.model = model
        self.cena = cena
        self.__dostepny = True

    def czy_dostepny(self):
        return self.__dostepny

    def wypozycz(self):
        if self.__dostepny:
            self.__dostepny = False
            return True
        return False

    def zwroc(self):
        self.__dostepny = True

    @abstractmethod
    def oblicz_koszt(self, dni):
        pass


class SamochodEkonomiczny(Samochod):
    def oblicz_koszt(self, dni):
        return self.cena * dni


class SamochodSportowy(Samochod):
    def __init__(self, id, marka, model, cena, oplata):
        super().__init__(id, marka, model, cena)
        self.oplata = oplata

    def oblicz_koszt(self, dni):
        return self.cena * dni + self.oplata


class Klient:
    def __init__(self, id, imie, nazwisko):
        self.id = id
        self.imie = imie
        self.nazwisko = nazwisko

    def pokaz_dane(self):
        return self.imie + " " + self.nazwisko


class Wypozyczenie:
    def __init__(self, id, klient, samochod, dni):
        self.id = id
        self.klient = klient
        self.samochod = samochod
        self.dni = dni
        self.__aktywne = True

    def pokaz_wypozyczenie(self):
        print("Numer wypożyczenia:", self.id)
        print("Klient:", self.klient.pokaz_dane())
        print("Samochód:", self.samochod.marka, self.samochod.model)
        print("Liczba dni:", self.dni)
        print("Koszt:", self.samochod.oblicz_koszt(self.dni), "zł")

    def zakoncz(self):
        if self.__aktywne:
            self.samochod.zwroc()
            self.__aktywne = False
            return True
        return False


class Wypozyczalnia:
    def __init__(self, nazwa, samochody):
        self.nazwa = nazwa
        self.samochody = samochody
        self.klienci = []
        self.wypozyczenia = []

    def pokaz_samochody(self):
        print("\nDOSTĘPNE SAMOCHODY")
        dostepne = False

        for s in self.samochody:
            if s.czy_dostepny():
                dostepne = True
                print(s.id, s.marka, s.model, "-", s.cena, "zł/dzień")
                oplata = s.oblicz_koszt(1) - s.cena

                if oplata > 0:
                    print("  Opłata jednorazowa:", oplata, "zł")

        if not dostepne:
            print("Brak dostępnych samochodów.")

    def znajdz_samochod(self, id):
        for s in self.samochody:
            if s.id == id:
                return s
        return None

    def wypozycz_samochod(self, samochod, dni, imie, nazwisko):
        if dni <= 0 or not imie.strip() or not nazwisko.strip():
            print("Niepoprawne dane.")
            return

        if samochod.wypozycz():
            klient = Klient(len(self.klienci) + 1, imie, nazwisko)
            self.klienci.append(klient)

            w = Wypozyczenie(len(self.wypozyczenia) + 1, klient, samochod, dni)
            self.wypozyczenia.append(w)

            print("\nWypożyczenie potwierdzone!")
            w.pokaz_wypozyczenie()
        else:
            print("Samochód jest już wypożyczony.")

    def zwroc_samochod(self, id):
        for w in self.wypozyczenia:
            if w.id == id and w.zakoncz():
                print("Samochód został zwrócony.")
                return

        print("Brak aktywnego wypożyczenia o tym numerze.")


def podaj_liczbe(tekst):
    try:
        return int(input(tekst))
    except ValueError:
        return 0


samochody = [
    SamochodEkonomiczny(1, "Skoda", "Fabia", 120),
    SamochodEkonomiczny(2, "Toyota", "Corolla", 160),
    SamochodSportowy(3, "Ford", "Mustang", 350, 100),
    SamochodSportowy(4, "Hyundai", "i30 N", 280, 100)
]

wypozyczalnia = Wypozyczalnia("AutoRent", samochody)

while True:
    print("\n===", wypozyczalnia.nazwa, "===")
    print("1. Dostępne samochody i cennik")
    print("2. Kalkulator kosztu wynajmu")
    print("3. Wypożycz samochód")
    print("4. Zwróć samochód")
    print("0. Zakończ")

    wybor = input("Wybierz opcję: ")

    if wybor == "1":
        wypozyczalnia.pokaz_samochody()

    elif wybor == "2" or wybor == "3":
        wypozyczalnia.pokaz_samochody()

        id = podaj_liczbe("Podaj numer samochodu: ")
        auto = wypozyczalnia.znajdz_samochod(id)

        if auto is None or not auto.czy_dostepny():
            print("Samochód jest niedostępny lub nie istnieje.")
            continue

        dni = podaj_liczbe("Podaj liczbę dni: ")

        if dni <= 0:
            print("Podaj poprawną liczbę dni.")
            continue

        print("Wybrany samochód:", auto.marka, auto.model)
        print("Liczba dni:", dni)
        print("Całkowity koszt wynajmu:", auto.oblicz_koszt(dni), "zł")

        if wybor == "3":
            imie = input("Podaj imię: ")
            nazwisko = input("Podaj nazwisko: ")
            zgoda = input("Potwierdzasz wypożyczenie? (t/n): ")

            if zgoda.lower() == "t":
                wypozyczalnia.wypozycz_samochod(auto, dni, imie, nazwisko)
            else:
                print("Anulowano wypożyczenie.")

    elif wybor == "4":
        id = podaj_liczbe("Podaj numer wypożyczenia: ")
        wypozyczalnia.zwroc_samochod(id)

    elif wybor == "0":
        print("Dziękujemy za skorzystanie z AutoRent!")
        break

    else:
        print("Niepoprawna opcja.")