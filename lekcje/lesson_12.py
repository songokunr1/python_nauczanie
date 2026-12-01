# ============================================================
# LEKCJA 12 - Funkcje cd.: mini-projekty
# (powtórka L11 + jedna mala nowosc: parametr z domyslna
#  wartoscia)
#
# Ta lekcja w 90% LACZY to, co juz umiesz:
#   L3 if/elif  +  L7 petla  +  L8 random  +  L10 zagniezdzenie
#   +  L11 def/return
# Cel: napisac kilka malych, pelnych programow - kazdy
# zbudowany z 2-4 funkcji. Tak pisze sie juz "prawdziwe"
# programy.
# ============================================================

# ------------------------------------------------------------
# 1. Powtórka def/return w 60 sekund
# ------------------------------------------------------------

print("===== 1. powtórka def/return =====")

def przywitaj(imie):
    return f"Czesc, {imie}!"

print(przywitaj("Ania"))   # Czesc, Ania!   (w L11 printowalismy w
print(przywitaj("Bartek")) # srodku, teraz funkcja ZWRACA tekst)

# def = napisz raz (L11, pkt 1)
# return = wyciagnij wynik (L11, pkt 3)
# Dziś tylko laczymy to w pelne programy.

# ------------------------------------------------------------
# 2. JEDYNA nowosc lekcji: parametr z domyslna wartoscia
#    Gdy parametr ma "standardowa" wartosc, przy wywołaniu
#    mozesz ja po prostu POMINAC.
# ------------------------------------------------------------

print("===== 2. parametr z domyslna wartoscia =====")

def powitanie(imie, jezyk="PL"):
    if jezyk == "PL":
        return f"Czesc, {imie}!"
    else:
        return f"Hello, {imie}!"

print(powitanie("Ania"))          # Czesc, Ania!   (jezyk dostaje "PL")
print(powitanie("Bartek", "EN"))  # Hello, Bartek! (pokazalismy wlasny)

# 'jezyk="PL"' to wartosc DOPISANA: gdy podasz tylko imie,
# jezyk sam dostanie "PL". Uzywaj tego wtedy, gdy jedna z
# opcji jest "na co dzien", a reszta to wyjatki.
# uwaga: parametr z domyslna wartoscia musi stac ZA parametrem
# bez wartosci (najpierw imie, potem jezyk) - Python czyta
# argumenty od lewej do prawej.

# ------------------------------------------------------------
# 3. Projekt: KALKULATOR (L3 + L5 + L11)
#    Funkcja oblicza, petla pokazuje "menu". Zwróć uwage,
#    ze return moze zwrócic i liczbe, i napis z bledem -
#    return moze wrócic DOSOWNIE CO CHCESZ.
# ------------------------------------------------------------

print("===== 3. projekt: kalkulator =====")

def oblicz(a, znak, b):
    if znak == "+":
        return a + b
    elif znak == "-":
        return a - b
    elif znak == "*":
        return a * b
    elif znak == "/":
        if b == 0:                          # warunek w srodku warunku
            return "BLAD: dzielenie przez 0"
        return a / b
    else:
        return f"BLAD: nie znam znaku '{znak}'"

# "menu" to lista (L5) - kazdy wiersz to jedna operacja:
operacje = [
    [5, "+", 3],
    [10, "-", 4],
    [6, "*", 7],
    [9, "/", 3],
    [1, "/", 0],
    [4, "?", 2]
]
for a, znak, b in operacje:        # rozpakowanie jak w L9 (tam .items(),
    print(f"{a} {znak} {b} = {oblicz(a, znak, b)}")   # teraz z listy)

for row in operacje:        # rozpakowanie jak w L9 (tam .items(),
    a=row[0]
    znak=row[1]
    b=row[2]

    print(f"{a} {znak} {b} = {oblicz(a, znak, b)}")   # teraz z listy)
# ------------------------------------------------------------
# 4. Projekt: GRYPS vs komputer (L8 + L11)
#    import random znasz z L8. Teraz kazda reguła to
#    osobna funkcja - wiec caly program da sie czytac
#    jak tresc.
# ------------------------------------------------------------

print("===== 4. projekt: gryps vs komputer =====")

import random    # L8

def losuj_rzs():
    return random.randint(1, 3)    # 1=kamien 2=papier 3=noznice

def wynik(gracz, komputer):
    if gracz == komputer:
        return "wyrównane"
    elif (gracz == 1 and komputer == 3) or \
         (gracz == 2 and komputer == 1) or \
         (gracz == 3 and komputer == 2):
        return "gracz wygral"
    else:
        return "gracz przegral"

# 'or' przy dlugim warunku mozesz zlamac na wiecej linijek
# (kreska na koncu linii), zamiast pisac wszystko w jeden
# długi wiersz.

random.seed(42)   # jak w L8 - wyniki da sie powtórzyć
gracze = [1, 2, 3, 1]     # Twoja "strategia" na 4 rundy
runda = 1
for gracz in gracze:
    komputer = losuj_rzs()
    print(f"Runda {runda}: Ty={gracz}, komputer={komputer} -> {wynik(gracz, komputer)}")
    runda += 1

# Runda 1: Ty=1, komputer=3 -> wygral
# Runda 2: Ty=2, komputer=1 -> wygral
# Runda 3: Ty=3, komputer=1 -> przegral
# Runda 4: Ty=1, komputer=3 -> wygral
# (komputera losuje random z seedem 42 - zawsze tak samo)

# ------------------------------------------------------------
# 5. Projekt: DZIENNIK KLASY - teraz z funkcjami (L10 + L11)
#    To sam dziennik co w L10 pkt 5 - ale teraz logika
#    siedzi we funkcjach, a "góra" programu ma zaledwie
#    kilka linijek.
# ------------------------------------------------------------

print("===== 5. projekt: dziennik klasy (wersja z funkcjami) =====")

klasa = {
    "Ania":   [5, 5],
    "Bartek": [3, 4, 4],
    "Kasia":  [6, 5, 4, 5],
}

def srednia(lista_ocen):
    suma = 0
    for ocena in lista_ocen:
        suma += ocena
    return suma / len(lista_ocen)

def najlepszy(uczniowie):
    rekord_imie = ""
    rekord_srednia = 0
    for imie, oceny in uczniowie.items():
        if srednia(oceny) >= rekord_srednia:   # funkcja wywołana
            rekord_srednia = srednia(oceny)   #   wprost w warunku!
            rekord_imie = imie
    return rekord_imie
            

for imie, oceny in klasa.items():
    print(f"{imie}: {srednia(oceny):.2f}")
    
print(f"Najlepiej uczacy sie: {najlepszy(klasa)}")


# (tak, 'srednia' jest wywołana DWA RAZY przy tym samym uczniu -
# w warunku i w przypisaniu. Funkcje sa tanie i czytelne -
# lepiej napisac ja drugi raz niz kopiowac cala petle.)

# ------------------------------------------------------------
# 6. Podsumowanie: droga L1 -> L12
# ------------------------------------------------------------

# L1-L2  typy, input
# L3     if/elif/else
# L4     metody stringów
# L5-L6  lista: budowa, indeks, slicing
# L7     petla for/while, akumulator
# L8     mini-projekty + random
# L9     slownik
# L10    zagniezdzenie (lista slownikow, slownik z listami)
# L11    def / return
# L12    TY: wszystko to w pelnych programach
#
# CO DALEJ - lekcja 13: pliki (wczytywanie)
# open() / read() / linia.strip().split() - program przestaje
# zalezec od tego, co wklepiesz w kod. Zapis ('w', 'a') pokażemy
# krotko na koncu L13, a pelna obsluga bledow przy plikach - L14.

# ------------------------------------------------------------
# 7. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadania sa NIEZALEZNE - kazde piszesz od nowa.
#    Format jak w L8-L11: Dane startowe + Kroki + '# oczekiwane:'.
# ------------------------------------------------------------
print("===== 7. mini-zadania =====")

# zad 1 (punkt 2): domyslny parametr.
# Kroki:
#   1. def powiedz_czesc(imie, powitanie="Czesc"):
#   2. W srodku: return f"{powitanie}, {imie}!"
#   3. Wypisz: print(powiedz_czesc("Ania"))
#      oraz  print(powiedz_czesc("Bartek", "Hej"))
# # oczekiwane:
# # Czesc, Ania!
# # Hej, Bartek!

# zad 2 (punkt 3-5): funkcja z warunkiem.
# Kroki:
#   1. def do_emerytury(wiek):
#   2. if wiek >= 65: return "emerytura!"
#      else: return f"jeszcze {65 - wiek} lat"
#   3. Wypisz: print(f"40 lat: {do_emerytury(40)}")
#      oraz  print(f"70 lat: {do_emerytury(70)}")
# # oczekiwane:
# # 40 lat: jeszcze 25 lat
# # 70 lat: emerytura!

# zad 3 (punkt 5): funkcja, ktora liczy po slowniku z L10.
# Dane startowe:
#   oceny = {"Ania": [5, 4], "Bartek": [3, 3], "Kasia": [4, 5, 5]}
# Kroki:
#   1. def ile_ocen(uczniowie):
#   2. PRZED pętla: suma = 0
#   3. 'for imie, lista in uczniowie.items():'  i w srodku:
#      suma += len(lista)
#   4. return suma
#   5. Wypisz: print(f"Wszystkich ocen: {ile_ocen(oceny)}")
# # oczekiwane: Wszystkich ocen: 7

# zad 4 (BONUS, punkt 3-6): policz, ile razy liczba wystepuje.
# Dane startowe: liczby = [1, 3, 3, 7, 3, 9]
# Kroki:
#   1. def licznik(lista, szukana):
#   2. PRZED pętla: ile = 0
#   3. 'for x in lista:' i w srodku 'if x == szukana:' ile += 1
#   4. return ile
#   5. Wypisz: print(f"Trójki sa: {licznik(liczby, 3)}")
# # oczekiwane: Trójki sa: 3

# ------------------------------------------------------------
# CO DALEJ - lekcja 13: pliki (czytanie)
# open() / read() / 'for linia in plik' - dane przechodza z pliku,
# nie z tego, co wklepiesz w kod.
# ============================================================