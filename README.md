AutoRent – wypożyczalnia samochodów

1. Opis projektu

Aplikacja została napisana w języku Python i działa w konsoli. Program pozwala sprawdzić dostępne samochody i ich ceny, obliczyć koszt wynajmu na wybraną liczbę dni, wypożyczyć samochód oraz go zwrócić.

2. Klasy

Samochod – przechowuje ID, markę, model, cenę i dostępność samochodu. Umożliwia wypożyczanie, zwracanie i sprawdzanie dostępności.

SamochodEkonomiczny – dziedziczy dane samochodu i oblicza koszt wynajmu.

SamochodSportowy – dziedziczy dane samochodu i oblicza koszt wynajmu z dodatkową opłatą.

Klient - przechowuje ID, imię i nazwisko klienta oraz wyświetla jego dane.

Wypozyczenie – przechowuje ID, dane klienta, samochód, liczbę dni i status wypożyczenia. Umożliwia wyświetlenie i zakończenie wypożyczenia.

Wypozyczalnia – przechowuje nazwę oraz listy samochodów, klientów i wypożyczeń. Odpowiada za wyszukiwanie, wyświetlanie, wypożyczanie i zwracanie samochodów.

Do tworzenia obiektów wykorzystano konstruktory.

3. Relacje między klasami

Dziedziczenie – samochody ekonomiczne i sportowe dziedziczą po klasie Samochod.

Agregacja – samochody mogą istnieć niezależnie od wypożyczalni.

Kolekcja – wypożyczalnia przechowuje listy obiektów.

Właściwość – wypożyczenie zawiera obiekt klienta i samochodu.

4. Cztery zasady OOP

Enkapsulacja – dostępność samochodu i aktywność wypożyczenia są polami prywatnymi, zmienianymi za pomocą metod.

Dziedziczenie – dwa rodzaje samochodów dziedziczą po klasie Samochod.

Polimorfizm – metoda oblicz_koszt() działa inaczej dla samochodu ekonomicznego i sportowego.

Abstrakcja – klasa Samochod jest klasą abstrakcyjną i posiada metodę abstrakcyjną oblicz_koszt().

5. Uruchomienie programu

Program można uruchomić w Visual Studio Code. Użytkownik obsługuje aplikację poprzez wybieranie opcji z menu w konsoli.

6. Wykorzystanie AI

AI wykorzystano do usprawnienia aplikacji oraz stworzenia opisu README.
