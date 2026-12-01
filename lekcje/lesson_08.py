# ============================================================
# LEKCJA 8 - Wszystko razem: mini-projekty
# (powtorka L1-L7. NOWE jest tylko jedno: import random)
#
# Ta lekcja NIE wprowadza nowego typu ani nowej struktury.
# Cel: nauczyc sie LACZYC to, co juz umiesz:
#   input() (L2) + if/elif (L3) + stringi (L4) + listy (L5)
#   + indeksy (L6) + for / while / break (L7)
#
# UWAGA na stopke z lekcji 7: slowniki beda dopiero w LEKCJI 9.
# Dzis utrwalamy petle, bo byly najgestsza lekcja jak do tej pory.
# ============================================================

# ------------------------------------------------------------
# 1. Rozgrzewka - caly lancuch w jednym kawalku kodu
#    lista (L5) + indeks (L6) + .strip()/.title() (L4)
#    + len() + if/else (L3) + for z range (L7)
#    Zadnej nowej wiedzy - patrz, ile juz umiesz naraz.
# ------------------------------------------------------------

print("===== 1. rozgrzewka - wszystko w jednym kawalku =====")

imiona = ["ania", "bartek", "kasia", "Wojtek"]
# w prawdziwym programie dopisalbyś: imiona.append(input("Podaj imie: ").strip())

for i in range(len(imiona)):            # for + range + len (L5, L7)
    imie = imiona[i].strip().title()    # indeks (L6) + metody stringa (L4)
    if len(imie) >= 6:                  # warunek (L3)
        print(f"{i + 1}. {imie} - dlugie imie  ({len(imie)} liter)")
    else:
        print(f"{i + 1}. {imie} - krotkie imie ({len(imie)} liter)")


# 1. Ania (4 liter)
# 2. Bartek - dlugie imie (6 liter)
# 3. Kasia (5 liter)
# 4. Wojtek - dlugie imie (6 liter)

# ------------------------------------------------------------
# 2. import random - jedyna NOWA rzecz na tej lekcji
#    'import' = pozyczamy narzedzie z biblioteki Pythona.
#   random.randint(a, b) - losuje liczbe od a DO b (obie wliczone!)
#    random.choice(lista) - losuje JEDEN element listy
# ------------------------------------------------------------

print("===== 2. import random - kostka i losowanie =====")

import random
# from random import randint

random.seed(7)   # 'ziarno' losow: ustawione = ZAWSZE te same wyniki.
                 # Robimy to tylko na czas nauki, zeby '# oczekiwane:'
                 # ponizej i w zadaniach zawsze sie zgadzaly.

for numer in range(1, 4):               # 3 rzuty kostka: 1, 2, 3
    kostka = random.randint(1, 6)  # 
    print(f"Rzut {numer}: {kostka}")
# Rzut 1: 3
# Rzut 2: 2
# Rzut 3: 4

postacie = ["rycerz", "mag", "smok"]
wylosowana = random.choice(postacie)    # choice bierze jeden element z listy
print(f"Twoja postac: {wylosowana}")
# Twoja postac: smok

# WAZNA ROZNICA - dwie rzeczy, ktorych nie wolno mylic:
#   random.randint(1, 6)  -> 1..6  (SZOSTKA WLICZONA - kostka ma 6!)
#   range(1, 6)           -> 1..5  (szostka POZA zakresem, jak w slicingu)

# ------------------------------------------------------------
# 3. 'while True' + break - odczarowanie ostrzezenia z L7
#    W lekcji 7 'while True' bez break = petla bez konca = awaria.
#    ALE 'while True' Z breakiem to calkiem normalny, czesto uzywany
#    wzorzec: 'powtarzaj w nieskonczonosc, AZ... az uzytkownik
#    sam powie KONIEC'. My nie znamy liczby krokow - ona zalezy od
#    tego, co wpisze czlowiek. To jest dokladnie przypadek z 'while'
#    z L7: 'nie wiemy, ile razy; decyzje podejmuje warunek'.
# ------------------------------------------------------------

# # Ponizszy projekt jest caly zakomentowany, bo uzywa input() -
# # w playgroundu nie da sie wpisywac. Odkomentuj CALY BLOK i odpal
# # lokalnie (python lesson_08.py bedzie czekal na Twoje wpisy):

# print("===== 3. projekt: ZGADYWANKA =====")
# import random
# # random.seed() # 

# liczba = random.randint(1, 100)   # komputer losuje, Ty zgadujesz
# nr_proby = 0                          # akumulator z L7 - liczymy proby

# while True:                       # powtarzaj az do break
#     strzal = int(input("odgadnij liczbe od 1 do 100: "))
#     nr_proby += 1
#     if strzal < liczba:
#         print("za malo!")
#     elif strzal > liczba:
#         print("za duzo!")
#     else:                         # strzal == liczba
#         print(f"BRAWO! Zgadles w {nr_proby} probach.")
#         break                     # jedyne wyjscie z tej petli

# # przeanalizuj, skad sie wzięlo kazde narzedzie:
# # randint (nowy import) | while True + break (L7 + dzisiejszy pkt 3)
# # prob += 1 (akumulator, L7) | if/elif/else (L3) | int(input()) (L2)

# ------------------------------------------------------------
# 4. Projekt 2: LISTA ZAKUPOW Z MENU
#    Najbardziej 'prawdziwy' program, jaki jak do tej pory napiszesz:
#    menu + while True + if/elif + append + remove + in + for z numerem.
#    Ten sam wzorzec co w zgadywance: while True + break = 'koniec'.
# ------------------------------------------------------------

# Odkomentuj CALY BLOK i odpal lokalnie:

# print("===== 4. projekt: MENU ZAKUPY =====")
# zakupy = []
# while True:
#     print("1 - dodaj | 2 - pokaz | 3 - usun | 4 - koniec")
#     wybor = input("Wybierasz: ").strip()      # strip() z L4 - na wszelki wypadek

#     if wybor == "1":
#         produkt = input("Co dopisac? ").strip()
#         zakupy.append(produkt)                # append z L5
#         print(f"Dodano: {produkt}")

#     elif wybor == "2":
#         if len(zakupy) == 0:                  # pusta lista? len == 0 (L5)
#             print("Pusto w koszyku!")
#         for i in range(len(zakupy)):          # numerowana lista (L7 pkt 6b)
#             print(f"{i + 1}. {zakupy[i]}")

#     elif wybor == "3":
#         nazwa = input("Co usunac? ").strip()
#         if nazwa in zakupy:                   # 'in' pyta: czy jest na liscie? (L5)
#             zakupy.remove(nazwa)              # remove z L5
#             print(f"Usunieto: {nazwa}")
#         else:
#             print(f"Nie ma takiego produktu: {nazwa}")

#     elif wybor == "4":
#         print("Koniec. Twoje zakupy:")
#         for produkt in zakupy:                # zwykly for po liscie (L7)
#             print(f"- {produkt}")
#         break                                 # '4' = wyjście z menu

#     else:
#         print("Nie ma takiej opcji, wpisz 1, 2, 3 lub 4.")
#
# # zauwaz: 'if nazwa in zakupy' ratuje nas przed bledem. Bez tego
# # remove('cos czego nie ma') wywolywaloby blad ValueError.

# ------------------------------------------------------------
# 5. Projekt 3: kostka 20 razy i liczenie szostek
#    (to juz da sie odpalic BEZ inputu - ponizszy kod dziala)
#    for + randint + append + if + akumulator - czysta powtorka.
# ------------------------------------------------------------

print("===== 5. projekt: 20 rzutow i liczenie szostek =====")

random.seed(25)                 # to samo ziarno co w punkcie 2 -> te same losy

rzuty = []                     # bedziemy zbierac wszystkie wyniki (L5)
szostki = 0                    # akumulator - licznik (L7)

for numer in range(1, 21):     # 20 rzutow: range(1, 21) daje 1..20
    rzut = random.randint(1, 6)
    rzuty.append(rzut)
    if rzut == 6:
        szostki += 1           # liczymy TYLKO szostki

print(f"Wszystkie rzuty: {rzuty}")
print(f"Szostki: {szostki} z 20")
# Wszystkie rzuty: [3, 2, 4, 6, 1, 1, 5, 1, 3, 5, 1, 5, 2, 1, 1, 4, 4, 1, 2, 1]
# Szostki: 1 z 20

# pomysl do zabawy: policz srednia z rzutow (suma / len jak w L7 pkt 6a).
# Teoretycznie powinna byc blisko 3.5 - im wiecej rzutow, tym blizej!

# ------------------------------------------------------------
# 6. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadania sa NIEZALEZNE - kazde piszesz od nowa, zadne nie potrzebuje
#    wyniku z poprzedniego. Do kazdego masz dane startowe i kroki 1-2-3.
#    Linia "# oczekiwane:" to klucz - jak wyszlo co innego, szukaj bledu.
# ------------------------------------------------------------
print("===== 6. mini-zadania =====")

# zad 1 (punkt 2 - random): trzy losowania, ladnie podpisane.
# Dane startowe: ziarno seed(42), zakres losowania 1..10, trzy losy.
# Kroki:
#   1. Na poczatku: random.seed(42)
#      (bez ziarna wyniki beda inne za kazdym uruchomieniem i nie da
#       sie ich porownac z '# oczekiwane:')
#   2. Petla 'for' po range(1, 4) - numer losu to 1, 2, 3
#   3. W srodku wylosuj liczbe od 1 DO 10: random.randint(1, 10)
#   4. Wypisz ja f-stringiem w stylu: Los 1: 7   (numer + wynik)
# # oczekiwane: Los 1: 2, Los 2: 1, Los 3: 5

# zad 2 (punkt 3 + break z L7): zgadywanka, ale BEZ inputu -
# strzaly leca z gotowej listy i liczymy, po ilu probach trafiono.
# Dane startowe: liczba = 42  oraz  strzaly = [10, 30, 42, 50]
# Kroki:
#   1. PRZED petla: prob = 0   (licznik - pudelko z L7)
#   2. 'for strzal in strzaly:' i PIERWSZA linia w srodku: prob += 1
#   3. Trzy przypadki (if / elif / else, jak w zgadywance z punktu 3):
#        strzal < liczba  ->  print("za malo")
#        strzal > liczba  ->  print("za duzo")
#        else             ->  print(f"Zgadles po {prob} probach") i break
# # oczekiwane: za malo, za malo, Zgadles po 3 probach
# # '50' NIE zostaje sprawdzone - break wyciaga nas z petli.
# # Jak wyszlo tez 'za duzo', to break jest w zlym miejscu.

# zad 3 (punkt 1 + licznik z L7): ile imion ma wiecej niz 5 liter.
# Dane startowe: imiona = ["ania", "bartek", "kasia", "Wojtek"]
# Kroki:
#   1. PRZED petla: dlugie = 0
#   2. 'for imie in imiona:'
#   3. W srodku warunek: len(imie.strip().title()) > 5  ->  dlugie += 1
#   4. PO petli (bez wcieta!) wypisz:
#      print(f"{dlugie} imiona maja wiecej niz 5 liter")
# # oczekiwane: 2 imiona maja wiecej niz 5 liter   (bartek, Wojtek)

# zad 4 (while z L7 pkt 4 + licznik): na ile tygodni starczy kieszonkowe.
# Dane startowe: kieszonkowe = 100, co tydzien wydajesz dokladnie 25.
# Kroki:
#   1. PRZED petla: tygodnie = 0
#   2. 'while kieszonkowe > 0:'  (pytanie przed kazdym obiegiem:
#      'czy jeszcze mam z czego wydawac?')
#   3. Dwie linie WE WNETRZ petli: kieszonkowe -= 25   oraz   tygodnie += 1
#      (bez odejmowania warunek nigdy nie przestanie byc True -
#       petla bez konca, patrz ostrzezenie z L7)
#   4. PO petli (bez wcieta!) wypisz: print(f"Starzylo na {tygodnie} tygodni")
# # oczekiwane: Starzylo na 4 tygodni
# # Dlaczego 'while', a nie 'for'? Bo nie wiemy z gory, ile bedzie
# # obiegow - decyzje podejmuje warunek. To dokladnie rozroznienie z L7.
# # Zabawa: zmien 100 na 90. Dlaczego wychodzi ujemne kieszonkowe (-10)?

# ------------------------------------------------------------
# CO DALEJ - lekcja 9: slowniki {}
# Wszystkie dzisiejsze projekty trzymaly rzeczy NA LISCIE, gdzie kazda
# rzecz ma numer (indeks 0, 1, 2...). Slownik pozwala pytac PO NAZWIE:
#     uczniowie = {"Ania": 25, "Bartek": 30}
#     uczniowie["Ania"]  ->  25     (nie musze wiedziec, ktora to z listy!)
# Menu zakupow z tej lekcji nastepnym razem dostanie CENY przy produktach.
# ============================================================
