# ============================================================
# LEKCJA 4 - Stringi: metody (co string potrafi)
# (nowe: .upper(), .lower(), .title(), .strip()/.lstrip()/.rstrip(),
#        .replace(), .count(), .startswith(), .endswith(), len())
#
# WAZNA ZASADA: zadna metoda NIE zmienia stringa "w srodku".
# Kazda z nich ZWRACA nowy string, dlatego zawsze piszemy:
#     print(tekst.upper())              - wypisujemy wynik
#     tekst = tekst.upper()             - albo zapisujemy wynik do zmiennej
# Bez tej wiedzy ponizsze wyniki wydaja sie "magiczne".
# ============================================================

# ------------------------------------------------------------
# 1. .upper() / .lower() / .title()
#    zmienia wielkosc liter w stringu
# ------------------------------------------------------------

print("===== 1. wielkosc liter =====")

imie = "ania" 
zwierze = "KOT"
print(imie.upper())       # "ANIA"  - wszystkie duze
print(imie)               # "ania"  - NADAL "ania"! .upper() nie rusza zmiennej, zwrocil tylko NOWY string
print(imie.lower())       # "ania"  - wszystkie male (juz male, wiec nic sie nie zmienia)
print("KOT".lower())      # "kot"   
print(zwierze.lower())    # "kot" wewnatrz zmiennej 
# .title() - pierwsza litera kazdego slowa duza
zdanie = "ala ma kota"
print(zdanie.title())     # "Ala Ma Kota"

# do czego sluzy? np. porownywanie imion bez wzgledu na wielkosc liter
uzytkownik_wpisal = "ANIA"
prawidlowe_imie = "ania"

if uzytkownik_wpisal.lower() == prawidlowe_imie:
    print("Dobrze, to Twoja nazwa!")
else:
    print("To nie Twoja nazwa")

# ------------------------------------------------------------
# 2. .strip() / .lstrip() / .rstrip()
#    usuwa spacje (i inne znaki) z bokow stringa
#    BARDZO przydatne przy input()!
# ------------------------------------------------------------

print("===== 2. strip - usuwanie spacji =====")

tekst = "   kot   "
tekst2 = "kot"

print(tekst)              # "   kot   "  (spacje z lewej i prawej)
print(tekst.strip())      # "kot"        (usuwa spacje z OBU stron)
print(tekst.lstrip())     # "kot   "     (usuwa tylko z LEWEJ)
print(tekst.rstrip())     # "   kot"     (usuwa tylko z PRAWEJ)

# praktyczne zastosowanie: input() + .strip()
# gdyby uzytkownik wpisal "  ania  " (z spacjami), .strip() to posprzata
# wiek = input("Podaj wiek: ").strip()
# wiek = int(wiek)

# strip moze usuwac tez inne znaki
cena = "  100 zl  "
print(cena.strip())       # "100 zl"
print(cena.strip(" zl"))  # "100"  (usuwa spacje, 'z', 'l' z bokow)

# ------------------------------------------------------------
# 3. .replace(stare, nowe)
#    zamienia wszystkie wystapienia podnapisu
# ------------------------------------------------------------

print("===== 3. replace - zamiana =====")
cena = "  100 zl  "
# replace zamienia KAZDE wystapienie - nie tylko pierwsze
print(cena.replace(" ", ""))       # "100zl"  (usunelismy wszystkie spacje, takze te w srodku)
print(cena.replace("zl", "PLN"))   # "  100 PLN  "  (spacje zostaly, bo ich nie ruszamy)

zdanie = "kot i kot"
print(zdanie.replace("kot", "pies"))  # "pies i pies"

imie = "katarzyna"
print(imie.replace("a", "o"))         # "kotorzyno" (kazde 'a' -> 'o')

# zamiana na pusty string = usuniecie
haslo = "abc123def"
print(haslo.replace("123", ""))       # "abcdef" (usuwamy cyfry)

# ------------------------------------------------------------
# 4. .count(znak)
#    ile razy dany znak/podnapis sie pojawia
# ------------------------------------------------------------

print("===== 4. count - ile razy =====")

zdanie = "ala ma kota"
print(zdanie.count("a"))     # 4  (a, a, a, a)
print(zdanie.count("o"))     # 1
print(zdanie.count("k"))     # 1
print(zdanie.count("ala"))   # 1  (mozemy liczyc tez podnapisy)
print(zdanie.count("x"))     # 0  (nie ma, wiec zero)
print(zdanie.count("a A"))   # 0  (w zdaniu nie ma "a A" DOKLADNIE w tej formie - liczymy caly podnapis)

# uwaga: count("") zwraca len+1 (czyli 12), wiec to zly sposob na liczenie znakow.
# Do dlugosci stringa ZAWSZE uzywamy len() - patrz punkt 6.
print(len(zdanie))           # 11  (poprawnie: ile znakow, spacje tez)
# ------------------------------------------------------------
# 5. .startswith() / .endswith()
#    zwracaja True lub False (bool!)
#    -> mozna je uzywac w if (jak w lekcji 3)
# ------------------------------------------------------------

print("===== 5. startswith / endswith =====")

haslo = "admin123"
print(haslo.startswith("admin"))   # True  - zaczyna sie od "admin"
print(haslo.startswith("123"))     # False
print(haslo.endswith("123"))       # True  - konczy sie na "123"
print(haslo.endswith("admin"))     # False

# w warunkach (if) - jak w lekcji 3
nazwa_pliku = "zdjecie.png"

if nazwa_pliku.endswith(".png"):
    print("To obraz PNG")
elif nazwa_pliku.endswith(".jpg"):
    print("To obraz JPG")
else:
    print("Nie wiem co to za plik")

# ------------------------------------------------------------
# 6. len() - dlugosc stringa
#    ile znakow ma string
# ------------------------------------------------------------

print("===== 6. len - dlugosc =====")

print(len("kot"))            # 3   (len() to FUNKCJA: nawias na zewnatrz stringa, NIE len."kot")
print(len("ala ma kota"))    # 11 (liczy tez spacje!)
print(len(""))               # 0  (pusty string)
print(len(" "))              # 1  (jedna spacja)

# w warunkach
haslo = "kot"
if len(haslo) >= 6:
    print("Haslo jest wystarczajaco dlugie")
else:
    print(f"Haslo ma tylko {len(haslo)} znakow, za krotkie!")

# ------------------------------------------------------------
# 7. Polaczenie z warunkami (lekcja 3) - wszystko razem
# ------------------------------------------------------------

print("===== 7. metody + if =====")

imie_uzytkownika = "  Ania  "

# krok 1: sprzatamy spacje - wynik zapisujemy do NOWEJ zmiennej
imie_czyste = imie_uzytkownika.strip()
print(f"Po strip: '{imie_czyste}'")

# krok 2: porownujemy bez wzgledu na wielkosc liter.
#         .lower() uzywamy TYLKO w warunku - dzieki temu wypisujemy
#         ladne "Ania", a nie "ania".
if imie_czyste.lower() == "ania":
    print(f"Czesc, {imie_czyste}!")
else:
    print(f"Nie znam imienia: {imie_czyste}")

# krok 3: dwie metody po sobie w jednej linii (od lewej do prawej)
imie_do_porownania = imie_uzytkownika.strip().lower()
print(f"Imie do porownania: '{imie_do_porownania}'")

# sprawdzamy dlugosc i poczatek
kod = "PL-2026"
if kod.startswith("PL-") and len(kod) == 7:
    print(f"Poprawny kod: {kod}")
else:
    print(f"Niepoprawny kod: {kod}")

# ------------------------------------------------------------
# 8. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadanie N odpowiada punktowi N wyzej - tam jest przyklad.
#    Kazde zadanie ma zakomentowana zmienna: odkomentuj ja i napisz kod ponizej.
#    Linia "# oczekiwane:" to klucz - jesli wyszlo co innego, blad jest w kodzie.
# ------------------------------------------------------------
print("===== 8. zadania =====")

# zad 1 (punkt 1): wypisz DWE wersje slowa: wszystkie duze litery i wszystkie male
# slowo = "PytHoN"
# # oczekiwane: PYTHON oraz python

# zad 2 (punkt 2): usun spacje TYLKO z bokow (srodkowej spacji NIE ruszaj) i wypisz wynik
# tekst = "   hello world   "
# # oczekiwane: hello world

# zad 3 (punkt 3): zamien wszystkie "a" na "o", zapisz wynik do zmiennej i wypisz
# slowo = "zawodowa"
# # oczekiwane: zowodowo

# zad 4 (punkt 4): policz litere "o" w zdaniu i wypisz wynik
# zdanie = "koko i kokos"
# # oczekiwane: 4

# zad 5 (punkt 5): wypisz True/False dla obu sprawdzan, a potem w if wypisz "OK, to kot"
# napis = "kot"
# # wskazowka: startswith/endswith zwracaja True/False, wiec mozna je wpisac wprost do if
# # oczekiwane: True, True, OK, to kot

# zad 6 (punkt 6): wypisz liczbe znakow, a w if sprawdz, czy slowo ma wiecej niz 10 znakow
# slowo = "programowanie"
# # oczekiwane: 13 oraz komunikat, ze ma wiecej niz 10

# zad 7 (punkty 1 i 2): dane sa w zmiennej "wpis" - NIE uzywaj input()
# wpis = "  ANIA  "
# # tu napisz: strip, a potem porownanie z "ania" w if (bez wzgledu na wielkosc liter)
# # oczekiwane: Czesc, Ania!
# # wyszlo "ania" zamiast "Ania"? Znaczy, ze uzyles .lower() do zapamietania - patrz punkt 7
