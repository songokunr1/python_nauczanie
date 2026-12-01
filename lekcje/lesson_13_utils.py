# ============================================================
# LEKCJA 13 - NARZEDZIA (plik helpera, nie lekcja)
#
# Skad wziac plik, ktory czytamy na lekcji? Nie musimy nic
# sciagac ani klikac recznie. lesson_13.py pozycza to narzedzie
# tak samo, jak w L8 pozyczylismy 'random':
#
#     import lesson_13_utils
#     lesson_13_utils.przygotuj_dane()
#
# I pliki w katalogu 'dane/' zostaja WYGENEROWANE przy kazdym
# uruchomieniu. Dwie korzysci:
#   1) lekcja dziala na kazdym komputerze i z kazdego katalogu,
#   2) dane sa ZAWSZE takie same (czyste) - wiec '# oczekiwane:'
#      w zadaniach zgadza sie nawet, jesli wczesniej cos
#      w nich nadpiszesz albo popsuješ.
#
# TO JESZCZE NIE JEST CZESC LEKCJI - 'zapis do pliku' ('w' i 'a')
# pokazujemy oficjalnie w punkcie 7. Tu tylko pozyczamy narzedzie.
# ============================================================

import os

# katalog, w ktorym lezy TEN plik - dzieki temu nie ma znaczenia,
# skad odpalasz pythona (to czesty blad: 'przeciez ten plik istnieje!')
KATALOG = os.path.dirname(os.path.abspath(__file__))
DANE = os.path.join(KATALOG, "dane")

# ----------------------------------------------------------------
# tresci plikow (tekst + znaki '\n' = konie linii)
# ----------------------------------------------------------------

# 5 linii, w tym 2 zaczynaja sie od 'Kupic', 3 zawieraja 'do'
NOTATKI = (
    "Kupic mleko i chleb\n"
    "Odpisac na maila do pana Marka\n"
    "Przeczytac rozdzial 3\n"
    "Kupic baterie do pilota\n"
    "Zadzwonic do babci\n"
)

# produkt,cena - te same produkty i ceny co slownik 'ceny' z L9
PRODUKTY = (
    "chleb,5\n"
    "mleko,4\n"
    "jajka,7\n"
    "ser,12\n"
    "woda,4\n"
)

# imie,ocena,ocena,... - dokladnie ta sama 'klasa' co w L10 i L12
OCENY = (
    "Ania,5,5\n"
    "Bartek,3,4,4\n"
    "Kasia,6,5,4,5\n"
)

WSZYSTKIE = {
    "notatki.txt": NOTATKI,
    "produkty.txt": PRODUKTY,
    "oceny.txt": OCENY,
}


def sciezka(nazwa):
    """'notatki.txt' -> 'dane/notatki.txt'.
    Uzywamy tej funkcji, zamiast pisac sciezki recznie - mniej literowek."""
    return os.path.join("dane", nazwa)


def przygotuj_dane():
    """Tworzy (od nowa) pliki, ktore czytamy na lekcji 13.
    Zwraca liste sciezek, zeby lekcja mogla je wypisac."""
    if not os.path.isdir(DANE):
        os.mkdir(DANE)          # katalog 'dane/' - dopiero przy pierwszym runie
    utworzone = []
    for nazwa, tresc in WSZYSTKIE.items():
        docelowa = os.path.join(DANE, nazwa)
        with open(docelowa, "w", encoding="utf-8") as plik:
            plik.write(tresc)
        utworzone.append(docelowa)
    # przechodzimy do katalogu lekcji - dzieki temu w kodzie lekcji
    # wystarczy krotka sciezka: "dane/notatki.txt"
    os.chdir(KATALOG)
    return utworzone


def posprzataj():
    """Kasuje pliki _tmp_*.txt created during the lesson (np. piasek z pkt 7).
    Nie rusza katalogu 'dane/' - on jest odtwarzany przy kazdym runie."""
    usuniete = []
    for nazwa in os.listdir(KATALOG):
        if nazwa.startswith("_tmp_") and nazwa.endswith(".txt"):
            os.remove(os.path.join(KATALOG, nazwa))
            usuniete.append(nazwa)
    return usuniete
