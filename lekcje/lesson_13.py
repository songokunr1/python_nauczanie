# ============================================================
# LEKCJA 13 - Pliki: czytamy dane z dysku
# (nowe: with open(...), read(), readlines(), for linia in plik)
#
# Do teraz dane wpisywales w kod:  oceny = [5, 4, 3]
# Dane moga mieszkac w pliku na dysku. Ten plik umiemy otworzyc
# i przeczytac.
#
# Linia z pliku to zwykly tekst (L1). Dalej uzywamy tego, co juz
# umiesz: strip() i split() (L4-L5), if (L3), petla i akumulator (L7).
# ============================================================

# ------------------------------------------------------------
# 0. Pliki do lekcji tworzy helper (jak 'import random' z L8)
#    Nie musisz jego kodu rozumiec - zapis plików pokazujemy w pkt 7.
# ------------------------------------------------------------

import lesson_13_utils
utworzone = lesson_13_utils.przygotuj_dane()
print("===== 0. pliki gotowe =====")
for sciezka in utworzone:
    print("  utworzono:", sciezka)

# Mamy trzy pliki:
#   dane/notatki.txt   - 5 linii tekstu
#   dane/produkty.txt  - produkt,cena (te same ceny co w L9)
#   dane/oceny.txt     - imie,ocena,ocena (ta sama 'klasa' co w L12)

# ------------------------------------------------------------
# 1. with open(...) - otwieramy plik
#    with open(SCIEZKA, "r", encoding="utf-8") as plik:
#      "r"              = czytaj
#      encoding="utf-8" = polskie znaki sie nie zepsuja
#      as plik          = 'plik' to uchwyt do otwartego pliku
#    'with' sam zamyka plik. Wciecie dziala jak pod 'if' (L3).
# ------------------------------------------------------------
print("===== 1. czytam caly plik =====")

with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    tresc = plik.read()          # caly plik jako JEDEN tekst

print(tresc)
print(type(tresc))               # <class 'str'> - to tekst
print(len(tresc))                # 116 - tyle znakow ma caly plik

# read() zwraca jeden dlugi tekst. Znaki '\n' (koniec linii) sa w srodku.
# Dlatego czyta sie liniami - punkt 2.

# ------------------------------------------------------------
# 2. Czytamy liniami
#    Otwarty plik mozna czytac linia po linii - jak liste z L5.
# ------------------------------------------------------------
print("===== 2. czytam liniami =====")

with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    wiersze = plik.readlines()   # lista linii - to LISTA z L5

print(len(wiersze))              # 5 - plik ma 5 linii
print(wiersze[0])                # Kupic mleko i chleb  (na koncu jest '\n')
print(repr(wiersze[0]))          # 'Kupic mleko i chleb\n' - repr() pokazuje '\n'
print(repr(wiersze[0].strip()))  # 'Kupic mleko i chleb' - strip() usuwa '\n' (L4)

# repr() = 'pokaz tekst tak, jak widzi go Python'. Inaczej '\n' jest niewidoczne.

# prosciej: petla bez zapisywania do listy
with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    for linia in plik:                       # plik jak lista z L5
        print("* " + linia.strip())          # strip() zdejmie '\n'

# Ten zapis (for linia in plik) uzywamy najczesciej.

# ------------------------------------------------------------
# 3. Od linii do danych - split() i int() (L5 + L2)
#    Linia 'chleb,5' to tekst. Zeby liczyc, trzeba ja podzielic.
# ------------------------------------------------------------
print("===== 3. jedna linia -> kawalki =====")

with open("dane/produkty.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czesci = linia.strip().split(",")    # tniesz po przecinku (L5)
        print(czesci)                        # ['chleb', '5']

# '5' to tu nadal NAPIS, nie liczba. Proba 5 + "5" to TypeError (L2).

with open("dane/produkty.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czesci = linia.strip().split(",")
        nazwa = czesci[0]                    # indeks z L6
        cena = int(czesci[1])                # int() z L2: '5' -> 5
        print(f"{nazwa} kosztuje {cena} zl")

# Trzy kroki, ktore warto pamietac:
#   linia.strip()   -> 'chleb,5'
#   .split(",")     -> ['chleb', '5']   (dwa NAPISY)
#   int(czesci[1])  -> 5                (LICZBA)

# co, gdy w pliku zamiast 5 stoi 'cztery'?
# int("cztery")
# blad: ValueError: invalid literal for int() with base 10: 'cztery'
# O to zadbasz w lekcji 14 (try/except).

# ------------------------------------------------------------
# 4. Liczenie po pliku - akumulator z L7
#    Schemat: PRZED petla licznik -> w petli czytamy i dodajemy -> PO petli wypisujemy.
# ------------------------------------------------------------
print("===== 4. liczenie po pliku =====")

ile_linii = 0
ile_kupic = 0
with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        ile_linii += 1                       # akumulator z L7
        if "Kupic" in linia:                 # 'in' z L1 - czy tekst zawiera?
            ile_kupic += 1
print(f"Linii: {ile_linii}, z 'Kupic': {ile_kupic}")
# Linii: 5, z 'Kupic': 2

# suma liczb z pliku: split + int + akumulator
suma = 0
with open("dane/produkty.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czesci = linia.strip().split(",")
        suma += int(czesci[1])               # tu juz NAPRAWDE liczymy
print(f"Suma cen: {suma} zl")
# Suma cen: 32 zl

# najdluzsza linia - akumulator na TEKST (porownanie dlugosci len z L4)
najdluzsza = ""
with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czysta = linia.strip()
        if len(czysta) > len(najdluzsza):
            najdluzsza = czysta              # akumulator z L7, ale na stringu
print("Najdluzsza: " + najdluzsza)
# Najdluzsza: Odpisac na maila do pana Marka

# break (L7): wystarczy PIERWSZE trafienie
with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        if "do" in linia:
            print("Pierwsze trafienie: " + linia.strip())
            break                            # konczymy petle - reszty nie czyta
# Pierwsze trafienie: Odpisac na maila do pana Marka

# (bez break przeszlibysmy caly plik i wypisali TRZY linie z 'do')

# ------------------------------------------------------------
# 5. Plik -> slownik z listami (L10)
#    'imie,ocena,ocena' to dokladnie ksztalt 'klasa' z L10 i L12.
#    Wczoraj ten slownik wpisales recznie, dzisiaj go budujesz z pliku.
# ------------------------------------------------------------
print("===== 5. buduje slownik z pliku =====")

dziennik = {}                                # pusty slownik (L9)
with open("dane/oceny.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czesci = linia.strip().split(",")
        imie = czesci[0]
        oceny = []                           # pusta lista na oceny (L5)
        for tekst in czesci[1:]:             # slicing z L6: bez pierwszego
            oceny.append(int(tekst))         # append z L5 + int z L2
        dziennik[imie] = oceny               # slownik z listami (L10)

print(dziennik)
# {'Ania': [5, 5], 'Bartek': [3, 4, 4], 'Kasia': [6, 5, 4, 5]}

# od tutaj to DOKLADNIE lekcja 12, punkt 5 - nic nowego:
def srednia(lista_ocen):
    suma = 0
    for ocena in lista_ocen:
        suma += ocena
    return suma / len(lista_ocen)

for imie, oceny in dziennik.items():         # .items() z L9
    print(f"{imie}: {srednia(oceny):.2f}")
# Ania: 5.00
# Bartek: 3.67
# Kasia: 5.00

# Ten sam wynik dal program z L12, w ktorym oceny byly wpisane w kod.
# Zmiana zrodla danych (kod -> plik) nie zmienia logiki programu.

# ------------------------------------------------------------
# 6. A gdy pliku NIE MA? - FileNotFoundError
#    Najczestszy blad przy plikach. Na razie go rozpoznajemy,
#    w L14 dostanie ochrone try/except.
# ------------------------------------------------------------
print("===== 6. kiedy pliku nie ma =====")

import os                                    # 'os' = narzedzia na pliki i katalogi

print(os.path.exists("dane/oceny.txt"))          # True  - plik jest
print(os.path.exists("dane/tego_nie_ma.txt"))    # False - pliku nie ma

# 'if' z L3 robi tu robote ochroniarza:

if os.path.exists("dane/tego_nie_ma.txt"):
    with open("dane/tego_nie_ma.txt", "r", encoding="utf-8") as plik:
        print(plik.read())
else:
    print("Nie ma tego pliku - nic nie czytam, program idzie dalej")

# jak spróbujesz przeczytac bez sprawdzenia:
# with open("dane/tego_nie_ma.txt", "r", encoding="utf-8") as plik:
#     print(plik.read())
# blad: FileNotFoundError: [Errno 2] No such file or directory:
#       'dane/tego_nie_ma.txt'
#
# DRUGI czesty powod tego bledu: zly katalog, z ktorego odpalono pythona.
# 'dane/oceny.txt' to sciezka liczona od miejsca uruchomienia programu.
# Dlatego lesson_13_utils sam przechodzi do wlasciwego katalogu.


# ------------------------------------------------------------
# 7. Krotki pokaz zapisu: 'w' i 'a'
#    Ten sam 'with open', tylko inny tryb:
#      "r" = czytaj
#      "w" = nadpisz caly plik
#      "a" = dopisz na koncu
# ------------------------------------------------------------
print("===== 7. krotki pokaz zapisu =====")

with open("dane/tmp_piasek.txt", "w", encoding="utf-8") as plik:
    plik.write("linia A\n")                  # write() NIC nie wypisuje -
    plik.write("linia B\n")                  # zapisuje do pliku
with open("dane/tmp_piasek.txt", "r", encoding="utf-8") as plik:
    print(plik.read(), end="")               # end='' - nie dodawaj pustej linii

with open("dane/tmp_piasek.txt", "a", encoding="utf-8") as plik:
    plik.write("linia C (dopisana)\n")       # 'a' nie rusza tego, co juz jest
with open("dane/tmp_piasek.txt", "r", encoding="utf-8") as plik:
    print(plik.read(), end="")

# 'w' kasuje to, co bylo wczesniej. 'a' tylko doklada.
# Najczestszy wypadek: chciala dopisac jedna notatke, uzyla 'w'
# i tracila caly plik.

print("Usuniete pliki:", lesson_13_utils.posprzataj())   # kasuje pliki '_tmp_*'

# Teraz wiesz, co robi lesson_13_utils.przygotuj_dane():
# otwiera pliki w trybie 'w' i wklada do nich gotowy tekst.

# CO DALEJ - lekcja 14: try/except, czyli blad to nie koniec programu
# Dwa razy widzielismy blad, ktory zatrzymal program:
#     int("cztery")              -> ValueError
#     otwarcie pliku, ktorego nie ma -> FileNotFoundError
# W plikach od ludzi to normalne. Lekcja 14 pokazuje plan B na blad.

# ------------------------------------------------------------
# 8. ZADANIA (odkomentuj i sprawdz)
#    Kazde zadanie piszesz od nowa. Dane sa w plikach z 'dane/'.
# ------------------------------------------------------------
print("===== 8. zadania =====")

# zad 1 (pkt 2): wypisz wszystkie notatki z pliku.
# Kroki:
#   1. 'with open("dane/notatki.txt", "r", encoding="utf-8") as plik:'
#   2. w srodku: 'for linia in plik:'
#   3. w petli: print(linia.strip())
# # oczekiwane:
# # Kupic mleko i chleb
# # Odpisac na maila do pana Marka
# # Przeczytac rozdzial 3
# # Kupic baterie do pilota
# # Zadzwonic do babci

# zad 2 (pkt 2 + if z L3): wypisz tylko notatki, ktora maja slowo 'Kupic'.
# Kroki:
#   1. 'with open("dane/notatki.txt", "r", encoding="utf-8") as plik:'
#   2. 'for linia in plik:'
#   3. 'if "Kupic" in linia:' i wowczas print(linia.strip())
# # oczekiwane:
# # Kupic mleko i chleb
# # Kupic baterie do pilota

# zad 3 (pkt 3): wypisz produkty, ktore kosztuja wiecej niz 6 zl.
# Plik dane/produkty.txt ma linie jak 'chleb,5'.
# Kroki:
#   1. 'with open("dane/produkty.txt", "r", encoding="utf-8") as plik:'
#   2. 'for linia in plik:'
#   3. 'czesci = linia.strip().split(",")'
#   4. 'cena = int(czesci[1])'   - bez int() porownanie nie zadziala
#   5. 'if cena > 6:' i wowczas print(f"{czesci[0]} kosztuje {cena} zl")
# # oczekiwane:
# # jajka kosztuje 7 zl
# # ser kosztuje 12 zl

# zad 4 (BONUS, pkt 3 + akumulator z L7): policz sume wszystkich cen.
# Kroki:
#   1. PRZED 'with': suma = 0
#   2. w petli: 'czesci = linia.strip().split(",")' i 'suma += int(czesci[1])'
#   3. PO 'with' (nie w srodku!): print(f"Suma: {suma} zl")
# # oczekiwane: Suma: 32 zl

