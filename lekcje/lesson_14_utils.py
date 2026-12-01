# ============================================================
# LEKCJA 14 - NARZEDZIA (plik helpera, nie lekcja)
#
# Lekcja 14 uczy try/except, czyli obslugi bledow. Zeby bylo co
# obslugiwac, potrzebujemy dwoch rzeczy:
#   1) pliku, ktorego NIE MA        -> plik 'dane/tego_nie_ma.txt'
#   2) pliku z BRUDNYMI danymi      -> 'dane/oceny_uszkodzone.txt'
#
# Brudne dane = plik, w ktorym czesc wierszy da sie przepisac
# na liczby, a czesc nie. Tak wlasnie wygladaja pliki z zycia:
# ktos wpisal "cztery" zamiast 4, ktos zapisal samo imie.
#
# Narzedzia z L13 pozycza sie ponownie - dokladnie po to pisze
# sie funkcje (L11/L12): raz napisane, uzywane wszedzie.
# ============================================================

import os

import lesson_13_utils

# te same co w L13, ale dwie linie sa 'brudne':
#   'Bartek,3,cztery'  -> int('cztery') = ValueError  (nie da sie na liczbe)
#   'Marek'            -> po podzialu zostaje samo imie, brak ocen
OCENY_USZKODZONE = (
    "Ania,5,5\n"
    "Bartek,3,cztery\n"
    "Kasia,6,5\n"
    "Marek\n"
)

PLIKI_L14 = {
    "oceny_uszkodzone.txt": OCENY_USZKODZONE,
}

# sciezka do pliku, ktory NIGDY nie zostaje utworzony -
# sluzzy do pokazu FileNotFoundError
BRAK = lesson_13_utils.sciezka("tego_nie_ma.txt")


def sciezka(nazwa):
    """Tez co w L13: 'oceny.txt' -> 'dane/oceny.txt'."""
    return lesson_13_utils.sciezka(nazwa)


def przygotuj_dane():
    """Dane z L13 (czyste) + brudne dane L14. Zwraca liste sciezek."""
    sciezki = lesson_13_utils.przygotuj_dane()
    for nazwa, tresc in PLIKI_L14.items():
        docelowa = os.path.join(lesson_13_utils.DANE, nazwa)
        with open(docelowa, "w", encoding="utf-8") as plik:
            plik.write(tresc)
        sciezki.append(docelowa)
    return sciezki


def posprzataj():
    """Sprzatanie plikow _tmp_*.txt po lekcji (patrz L13, pkt 7)."""
    return lesson_13_utils.posprzataj()
