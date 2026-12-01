# ============================================================
# LEKCJA 7 - Petle: for / range() / while (powtarzamy bez kopiowania)
# (nowe: for ... in ..., range(), += oraz -=, while, break, continue)
#
# WAZNA ZASADA: petla to JEDEN blok kodu, ktory Python powtarza.
# Wciecie (4 spacje) pod 'for' / 'while' dziala jak pod 'if' z lekcji 3:
# to, co wciecie, wykonuje sie tyle razy, ile mowi petla.
# ============================================================

# ------------------------------------------------------------
# 1. Po co petla - przestan kopiowac i wklejac
#    for element in lista:  -> 'wez kolejny element i wloz do zmiennej'
# ------------------------------------------------------------


print("===== 1. po co petla =====")

imiona = ["Ania", "Marcin", "Kasia"]

# BEZ petli - kopiuj, wklej, modl sie. A teraz wyobraz sobie 100 imion...
print(imiona[0])
print(imiona[1])
print(imiona[2])

# Z petla - jeden blok, a Python powtarza go dla KAZDEGO elementu:
for imie in imiona: # for NowaZmienna in TwojaListaZdefiniowana
    #imie = imiona[index]
    print(imie)
# Ania
# Marcin
# Kasia
elements = ['1', 1, 2]
for element in elements:
    print(element)
# 'for imie in imiona' czytamy tak: 'bierz kolejne elementy z 'imiona'
# i wkladaj po jednym do zmiennej 'imie''. 'imie' to zwykla zmienna:
for x in imiona:
    print(x)

# 'in' z lekcji 5 pytal 'czy to jest na liscie?' -> dawalo True/False
# 'for ... in ...' znaczy 'dla kazdego' - te same slowo, inna robota

# caly wciety blok wykonuje sie raz na kazdy element:
for imie in imiona:
    print(f"Czesc, {imie}!")
    print("mile cie widziec")
# Czesc, Ania! / mile cie widziec / Czesc, Marcin! / mile cie widziec / ...

# brak wcieta = blad (dlatego linia ponizej jest zakomentowana):
# for imie in imiona:
# print(imie)
# blad: IndentationError: expected an indented block after 'for' statement

# ------------------------------------------------------------
# 2. range() - ile razy powtorzyc (bez zadnej listy)
#    range(3)        -> 0, 1, 2
#    range(1, 5)     -> 1, 2, 3, 4      (bez 5 - jak w slicingu!)
#    range(1, 10, 3) -> 1, 4, 7         (start, stop, krok)
# ------------------------------------------------------------

print("===== 2. range - licznik powtorzen =====")

for liczba in range(3):
    print(liczba)

for liczba in range(3):
    print(imiona[liczba])

for liczba in range(len(imiona)): #len(imiona)
    print(imiona[liczba])


for liczba in range(100): # 100 razy rzuc kostka
    print(liczba)
# 0
# 1
# 2

# 'stop' NIE wchodzi do wyniku - DOKLADNIE tak jak lista[a:b] w lekcji 6:
for liczba in range(1, 5): # funkcja wywoluje sie () + argumenty w srodku, ktore sie rodziela ','
    print(liczba)
# 1
# 2
# 3
# 4        (bez 5!)

# podglad tego, co jest w srodku range (nie musisz tego pamietac):
print(list(range(3)))           # [0, 1, 2]
print(list(range(1, 5)))        # [1, 2, 3, 4]
print(list(range(1, 10, 3)))    # [1, 4, 7]
print(list(range(2, 100, 2)))    # [1, 4, 7]

# petla z INDEKSEM - kiedy potrzebujesz numerka obok elementu:
miasta = ["Kraków", "Warszawa", "Gdańsk"]
for i in range(len(miasta)):    # len(miasta) = 3, wiec range(3) = 0, 1, 2
    print(f"{i}: {miasta[i]}")
# 0: Kraków
# 1: Warszawa
# 2: Gdańsk

# ------------------------------------------------------------
# 3. Akumulator - liczymy w petli (pudelko, do ktorego dokladamy)
#    przed petla:  suma = 0
#    w petli:      suma = suma + biezacy_element
#    += to skrot od 'suma = suma + ...'   (-= od odejmowania)
# ------------------------------------------------------------

print("===== 3. akumulator - suma i licznik =====")

liczby = [3, 7, 2, 8, 5]

# wersja dluga:
suma = 0                        # pudelko z zerem PRZED petla
for liczba in liczby:
    print(f"suma={suma} + liczba={liczba}")
    suma = suma + liczba        # 0+3, potem 3+7, potem 10+2, potem 12+8, potem 20+5
    

print(suma)                     # 25

# wersja krotka (+):
suma = 0
for liczba in liczby:
    suma += liczba              # to samo co: suma = suma + liczba
print(suma)                     # 25

# += dziala tez na stringach (klei jak '+' z lekcji 2):
razem = ""
for litera in "kot":            # petla po stringu = po literach (lekcja 6!)
    razem += litera + "-"
print(razem)                    # k-o-t-

# licznik + warunek z lekcji 3 - 'if' w SRODKU petli:
ile_parzystych = 0
for liczba in liczby:
    if liczba % 2 == 0:         # modulo z lekcji 3
        ile_parzystych += 1
        print(f"{liczba} jest parzysta")
        
print(f"Razem parzystych: {ile_parzystych}")
# 2 jest parzysta
# 8 jest parzysta
# Razem parzystych: 2

# ------------------------------------------------------------
# 4. while - powtarzaj, DOPKI warunek jest True
#    warunek sprawdzany jest PRZED kazdym powtórzeniem
#    dzialaja te same warunki co z lekcji 3: >, <, ==, and, or
# ------------------------------------------------------------

print("===== 4. while - dopki warunek jest True =====")

odliczanie = 5
while odliczanie > 0:
    print(odliczanie)
    odliczanie -= 1             # BEZ tej linii petla nigdy by sie nie skonczyla!
print("START!")
# 5 4 3 2 1
# START!

licznik = 1
while licznik <= 3:
    print(f"powtorzenie {licznik}")
    licznik += 1
# powtorzenie 1
# powtorzenie 2
# powtorzenie 3

# 'for' czy 'while'?
#   for   - wiemy, ile razy (idziemy po liscie albo po range)
#   while - nie wiemy, ile razy; decyzje podejmuje warunek (gra trwa, haslo...)

# OSTRZEZENIE: 'while True' bez break = petla bez konca.
# Playground zabija taki kod po 10 sekundach ('Przekroczono limit czasu'),
# wiec tego nie odpalaj:
# while True:
#     print("konca nie widac")

# ------------------------------------------------------------
# 5. break - 'stooo, konczymy petle'   /   continue - 'ten pomijam'
# ------------------------------------------------------------

print("===== 5. break i continue =====")

# break - znalezc i przestac szukac:
koszyk = ["chleb", "mleko", "jajka", "maslo"]
szukane = "jajka"

for produkt in koszyk:
    if produkt == szukane:
        print(f"Znalezione: {produkt}")
        break                   # wychodzimy z petli - reszty listy nie sprawdzamy
    print(f"sprawdzam: {produkt}")
# sprawdzam: chleb
# sprawdzam: mleko
# Znalezione: jajka
# ('maslo' nigdy nie zostalo sprawdzone)

# continue - przeskocz ten element i jedz dalej:
for liczba in [1, 2, 3, 4, 5]:
    if liczba % 2 == 0:
        continue                # parzysta -> linijki ponizej NIE wykonuja sie
    print(f"{liczba} jest nieparzysta")
# 1 jest nieparzysta
# 3 jest nieparzysta
# 5 jest nieparzysta

# ------------------------------------------------------------
# 6. Wszystko razem (listy z l.5 + indeksy z l.6 + stringi z l.4 + if z l.3)
# ------------------------------------------------------------

print("===== 6. wszystko razem =====")

# --- 6a. srednia z ocen (lista + for + len) ---
oceny = [5, 4, 4, 3, 5]

suma = 0
for ocena in oceny:
    suma += ocena
srednia = suma / len(oceny)     # 21 / 5
print(f"Suma: {suma}, ile ocen: {len(oceny)}, srednia: {srednia}")
# Suma: 21, ile ocen: 5, srednia: 4.2

# --- 6b. ladnie numerowana lista (indeks + .upper() + len) ---
imiona = ["ania", "Bartek", "kasia"]
for i in range(len(imiona)):
    imie = imiona[i]
    print(f"{i + 1}. {imie.upper()} - dlugosc: {len(imie)}")
# 1. ANIA - dlugosc: 4
# 2. BARTEK - dlugosc: 6
# 3. KASIA - dlugosc: 5
# (i + 1, bo indeks idzie od 0, a numery na kartce od 1)

# --- 6c. BONUS: petla w petli - kazdy z kazdym ---
owoce = ["jablko", "banan"]
napoje = ["woda", "sok"]
for owoc in owoce:
    for nap in napoje:
        print(f"{owoc} + {nap}")
# jablko + woda / jablko + sok / banan + woda / banan + sok   (2 x 2 = 4 linie)

# ------------------------------------------------------------
# 7. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadanie N odpowiada punktowi N wyzej - tam jest przyklad.
#    Linia "# oczekiwane:" to klucz - jesli wyszlo co innego, blad jest w kodzie.
# ------------------------------------------------------------
print("===== 7. zadania =====")

# zad 1 (punkt 1): wypisz kazde zwierze w osobnej linii - UZYWAJAC petli for
# zwierzeta = ["kot", "pies", "chomik", "zolw", "papuga"]
# # oczekiwane: 5 linii: kot, pies, chomik, zolw, papuga

# zad 2 (punkt 2): wypisz liczby od 1 do 5
# # wskazowka: range(1, 6) - 'stop' jest poza wynikiem
# # oczekiwane: 1, 2, 3, 4, 5

# zad 3 (punkt 3): policz SUME elementow listy w petli i wypisz ja
# liczby = [10, 20, 30, 40]
# # oczekiwane: 100

# zad 4 (punkt 3): policz, ile liczb w liscie jest wiekszych od 15 (licznik + if w petli)
# liczby = [10, 20, 30, 40]
# # oczekiwane: 3 sa wieksze od 15

# zad 5 (punkt 4): odliczaj od 3 do 1 petla while, a potem wypisz 'start'
# # wskazowka: licznik = 3, a w srodku licznik -= 1
# # oczekiwane: 3, 2, 1, start

# zad 6 (punkt 5): przeszukaj liste produktow i zatrzymaj petle (break), gdy znajdziesz "mleko"
# produkty = ["chleb", "jajka", "mleko", "maslo"]
# # wskazowka: w if wypisz 'Jest: mleko' i uzij break
# # oczekiwane: 'Jest: mleko' i ZADNA linia po niej (maslo nietkniete)

# zad 7 (punkty 2 i 6b): wypisz linie w stylu '1. KOT - dlugosc: 3' dla kazdego zwierzecia
# zwierzeta = ["kot", "pies", "papuga"]
# # wskazowka: for i in range(len(zwierzeta)) + .upper() + len()
# # oczekiwane: 1. KOT - dlugosc: 3, 2. PIES - dlugosc: 4, 3. PAPUGA - dlugosc: 6

# zad 8 (bonus, punkty 2 i 3): wypisz tabliczke mnozenia dla 3 (3 x 1 az 3 x 10)
# # wskazowka: for i in range(1, 11): print(f"3 x {i} = {3 * i}")
# # oczekiwane: 10 linii, ostatnia '3 x 10 = 30'

# ------------------------------------------------------------
# CO DALEJ - lekcja 8: mini-projekty 'wszystko razem'
# (zgadywanka + menu z listami zakupow). Lekcja 7 byla jak do tej
# pory naszybsza, wiec najpierw to wszystko UTWALIMY w praktyce.
# Dopiero LEKCJA 9 to slowniki {} - zapowiedziane juz w lesson_01.py:
# Lista trzyma rzeczy w kolejnosci (indeks 0, 1, 2...).
# Slownik trzyma PARY, np. "Ania" -> 25, wiec nie musisz pamietac,
# ktory to indeks.
# ============================================================


