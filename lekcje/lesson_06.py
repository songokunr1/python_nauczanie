# ============================================================
# LEKCJA 6 - Listy cd.: indeksowanie i slicing (wycinanie kawalkow)
# (nowe: lista[i], lista[-1], lista[i] = x, del lista[i],
#        lista[a:b], lista[a:b:krok], lista[::-1], ", ".join(),
#        blad IndexError)
#
# WAZNA ZASADA TEJ LEKCJI:
#   1) pierwszy element ma indeks 0 (nie 1!)
#   2) przy slicingu 'stop' NIGDY nie wchodzi do wyniku
# Dwie rzeczy, ktore trzeba miec w glowie, zeby wszystko wyszlo.
# ============================================================

# ------------------------------------------------------------
# 1. Indeks = numer porzadkowy, ale liczymy od ZERA
#    lista[0] -> pierwszy element, lista[1] -> drugi, itd.
# ------------------------------------------------------------

print("===== 1. indeks - numer od ZERA =====")

miasta = ["Kraków", "Warszawa", "Gdańsk", "Wroclaw"]
#   indeks:     0          1          2
#   od konca:  -3         -2         -1   (patrz punkt 2)

print(miasta[0])                  # Kraków    (PIERWSZY element ma indeks 0)
print(miasta[1])                  # Warszawa  (drugi)
print(miasta[2])                  # Gdańsk    (ostatni = indeks 2, NIE 3!)
print(len(miasta))                # 3         (elementy sa 3, ale najwiekszy indeks to 2)

# dlatego ostatni element liczymy tak:
print(len(miasta) - 1)            # 2         (indeks ostatniego elementu)
print(miasta[len(miasta) - 1])    # Gdańsk    (ostatni 'na pewniaka' - bez liczenia)

# poza zakresem = blad. Linia jest zakomentowana, zeby script poszedl dalej:
# print(miasta[3])
# blad: IndexError: list index out of range
# (lista ma indeksy 0, 1, 2 - wiec '3' juz nie istnieje)

# ------------------------------------------------------------
# 2. Indeksy ujemne - liczymy od KONCA
#    lista[-1] -> ostatni, lista[-2] -> przedostatni, itd.
#    dzieki temu masz ostatni element BEZ liczenia len()
# ------------------------------------------------------------

print("===== 2. indeksy ujemne - liczenie od konca =====")

miasta = ["Kraków", "Warszawa", "Gdańsk"]

print(miasta[-1])                 # Gdańsk    (ostatni)
print(miasta[-2])                 # Warszawa  (przedostatni)
print(miasta[-3])                 # Kraków    (pierwszy)

#   -4 juz nie istnieje w 3-elementowej liscie:
#   print(miasta[-4])
#   blad: IndexError: list index out of range

# praktyka: ostatnia rzecz z listy, ktora 'urosla' w trakcie programu
zakupy = ["chleb"]
zakupy.append("mleko")
zakupy.append("jajka")            # append bylo w lekcji 5
print(zakupy)                     # ['chleb', 'mleko', 'jajka']
print(zakupy[-1])                 # jajka     (nie musze wiedziec, ile ma elementow)

# ------------------------------------------------------------
# 3. String tez ma indeksy (jest jak lista znakow!)
#    slowo[0] -> pierwsza litera, slowo[-1] -> ostatnia
#    ALE: stringa nie da sie PODMENIC - liste tak
# ------------------------------------------------------------

print("===== 3. string po indeksach =====")

slowo = "python"
#   indeks:     0       1      2      3     4      5

print(slowo[0])                   # p
print(slowo[2])                   # t
print(slowo[-1])                  # n         (ostatnia litera)
print(len(slowo))                 # 6         (liter 6, wiec ostatnia ma indeks 5)

# string NIE pozwala podmienic pojedynczego znaku:
# slowo[0] = "P"
# blad: TypeError: 'str' object does not support item assignment
# To ten sam powod, dla ktorego w lekcji 4 zadna metoda nie zmieniala
# stringa 'w srodku' - string jest materialny tylko 'w calosci'.

# za to kawalek stringa wyciac mozna (i to jest punkt 5 na stringu):
print(slowo[0:3])                 # pyt       (pierwsze trzy litery) nie wliczasz indeksu 3
print(slowo[0:3].upper())         # PYT       (metoda z lekcji 4 na kawalku) nie wliczasz indeksu 3
print(slowo[0:-1])                 # pyt       (pierwsze trzy litery) nie wliczasz indeksu -1

# ------------------------------------------------------------
# 4. Podmieniamy i usuwamy elementy PO INDEKSIE
#    lista[i] = x  -> nadpisuje JEDEN element
#    del lista[i]  -> usuwa element spod indeksu i
# ------------------------------------------------------------

print("===== 4. podmiana i usuwanie po indeksie =====")

miasta = ["Kraków", "Warszawa", "Gdańsk"]
miasta[1] = "Poznań"            # nadpisujemy JEDEN element, nie cala liste!
print(miasta)                   # ['Kraków', 'Poznań', 'Gdańsk']
print(miasta[1])                # Poznań

# 4 sposoby ruszania listy (dwa pierwsze sa z lekcji 5):
lista = [1, 2, 3]
lista.append(4)                 # dopisz na KONIEC      -> [1, 2, 3, 4]
print(lista)
lista.remove(2)                 # usun po WARTOSCI      -> [1, 3, 4]
print(lista)
lista[0] = 99                   # podmien po INDEKSIE   -> [99, 3, 4]
print(lista)
del lista[1]                    # usun po INDEKSIE      -> [99, 4]
print(lista)
lista.pop()
print(lista)
lista.pop()
print(lista)
li = ['aa']
li.extend(['bb'])
print(li)
literki = ['c', 'b', 'd']
literki.sort()
print(literki)
literki.sort(reverse=True) # sortowanie w gore lub w dol (asc i desc)
print(literki)
# append = 'dopisz'          remove(wartosc) = 'usun to'
# lista[i] = x = 'podmien'    del lista[i] = 'usun stad'
# UWAGA: po append / remove / del indeksy sie PRZESUWAJA - usunelismy element,
# wiec to, co bylo na 3. miejscu, jest teraz na 2.

# ------------------------------------------------------------
# 5. Slicing [start:stop] - wycinamy kawalki listy
#    dwukropek = 'od ... do ...'
#    !!! 'stop' NIGDY nie wchodzi do wyniku !!!
# ------------------------------------------------------------

print("===== 5. slicing - wycinanie kawalkow =====")

literki = ["a", "b", "c", "d", "e"]   # 
#   indeks: 0    1    2    3    4

print(literki[0:2]) # -> a b
print(literki[1:4]) # -> ['b', 'c', 'd']
print(literki[2:3]) # -> ["c"]
print(literki[0:1]) # -> ["a"]
print(literki[1:])  # -> ['b', 'c', 'd', 'e']
print(literki[:3])  # -> ['a', 'b', 'c'] # 3 nie wliczamy 
print(literki[:])   # -> ['a', 'b', 'c', 'd', 'e']


print(literki[0:2])             # ['a', 'b']               (indeksy 0 i 1 - '2' juz NIE)
print(literki[1:4])             # ['b', 'c', 'd']          (indeksy 1, 2, 3 - '4' juz NIE)
print(literki[2:3])             # ['c']                    (tylko indeks 2 = JEDEN element)
print(literki[0:1])             # ['a']                    (nadal LISTA, a nie 'a'!)
print(literki[1:])              # ['b', 'c', 'd', 'e']     (brak 'stop' -> do konca)
print(literki[:3])              # ['a', 'b', 'c']          (brak 'start' -> od poczatku)
print(literki[:])               # ['a', 'b', 'c', 'd', 'e']  (wszystko)

print(len(literki[0:2]))        # 2   (slicing zwraca NOWA liste - len mowi ile ma elementow) # bez indeksu nr 2 liczone

# SLICING NIE BLADUJE - nawet poza zakresem bierze tyle, ile jest:
print(literki[0:99])            # ['a', 'b', 'c', 'd', 'e']  (a literki[99] daloby IndexError)
print(literki[10:])             # []  (pusta lista, a nie blad!)

# ------------------------------------------------------------
# 6. Krok - lista[start:stop:krok]
#    trzecia liczba mowi, CO KTORY element brac
#    krok -1 = idziemy od konca = lista odwrocona
# ------------------------------------------------------------

print("===== 6. krok i odwracanie =====")

liczby = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 #        0  1  2  3  4  5  6  7  8  9
print(liczby[2:8]) # ->   2  3  4  5  6  7
print(liczby[::2]) # -> [0, 2, 4, 6, 8]
print(liczby[1::2]) # -> [1, 3, 5, 7, 9] 
print(liczby[2:8:2]) # -> [2, 4, 6]
print(liczby[::-1])  # -> [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

print(liczby[::3])   # -> [0, 3, 6, 9]

print(liczby[1::4])  # -> 
print(liczby[1::-2])  # -> 
print(liczby[2::-2])  # -> 



print(liczby[2:8])              # [2, 3, 4, 5, 6, 7]             (sam zakres)
print(liczby[::2])              # [0, 2, 4, 6, 8]                (co drugi od poczatku)
print(liczby[1::2])             # [1, 3, 5, 7, 9]                (co drugi od indeksu 1)
print(liczby[2:8:2])            # [2, 4, 6]                      (zakres 2..7 + krok 2)
print(liczby[::-1])             # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (odwrotnie!)

# to samo dziala na stringach:
print("kajak"[::-1])            # kajak   (odwrocone = oryginal)
print("python"[::-1])           # nohtyp
print("kajak"[::-1] == "kajak")        # True  (wlasnie tak sprawdza sie palindrom!)

# ------------------------------------------------------------
# 7. ", ".join(lista) - skladanie listy z powrotem w string
#    to ODWROTNOSC split() z lekcji 5:
#      split:  "ala ma kota"         ->  ['ala', 'ma', 'kota']
#      join:   ['ala', 'ma', 'kota']  ->  "ala, ma, kota"
# ------------------------------------------------------------

print("===== 7. join - lista do stringa =====")

slowa = ["ala", "ma", "kota"]

print(", ".join(slowa))         # ala, ma, kota
print(" ".join(slowa))          # ala ma kota
print("-".join(slowa))          # ala-ma-kota
print("".join(slowa))           # alamkota      (pusty separator = sklejone bez spacji)
print(" | ".join(slowa))        # ala | ma | kota

# UWAGA na nawiasy - separator jest PRZED join, a lista W SRODKU:
#   dobrze:  ", ".join(slowa)
#   zle:     slowa.join(", ")     -> AttributeError: 'list' object has no attribute 'join'
# join wymaga, zeby kazdy element listy byl stringiem:
# print("-".join([1, 2, 3]))
# blad: TypeError: sequence item 0: expected str instance, int found

# a obiecywane na koncu lekcji 5 'wyciecie JEDNEGO slowa z listy':
zdanie = "Ala Ma Kota"
slowa = zdanie.split()          # ['ala', 'ma', 'kota']  (split bez argumentu = po spacjach)
print(slowa[1])                 # ma            (srodkowe slowo = indeks 1)
print(slowa[0].upper())         # ALA           (metoda stringa z lekcji 4 na elemencie listy)
print(len(slowa[2]))            # 4             (ile znakow ma 'kota')
print(" ".join(slowa))          # ala ma kota   (i z powrotem w jedno zdanie)

zdanie = "Ala Ma Kota"
slowa = zdanie.split()          # ['ala', 'ma', 'kota']  (split bez argumentu = po spacjach)
slowa[1] = slowa[1].lower()                 
slowa[2] = slowa[2].lower()

zdanie_lower = ' '.join(slowa)
print(zdanie_lower)

slowa = ["ala", "ma", "kota"]

# ------------------------------------------------------------
# 8. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadanie N odpowiada punktowi N wyzej - tam jest przyklad.
#    Kazde zadanie ma zakomentowana zmienna: odkomentuj ja i napisz kod ponizej.
#    Linia "# oczekiwane:" to klucz - jesli wyszlo co innego, blad jest w kodzie.
# ------------------------------------------------------------
print("===== 8. zadania =====")

# zad 1 (punkt 1): wypisz pierwsze i ostatnie miasto - raz indeksem dodatnim, raz ujemnym
# miasta = ["Kraków", "Warszawa", "Gdańsk"]
# # oczekiwane: Kraków, Gdańsk, Kraków, Gdańsk

# zad 2 (punkt 2): wypisz OSTATNI element nie znajac dlugosci listy, a potem przedostatni
# liczby = [10, 20, 30, 40, 50]
# # oczekiwane: 50 oraz 40

# zad 3 (punkt 3): wypisz pierwsza litere, ostatnia litere i dlugosc slowa
# slowo = "programowanie"
# # oczekiwane: p, e, 13

# zad 4 (punkt 4): podmień 2. element (indeks 1) na "maslo" i wypisz cala liste
# zakupy = ["chleb", "mleko", "jajka"]
# # oczekiwane: ['chleb', 'maslo', 'jajka']

# zad 5 (punkt 5): z listy wypisz DWA kawalki: pierwsze trzy elementy i ostatnie dwa
# liczby = [1, 2, 3, 4, 5]
# # wskazowka: [0:3] oraz [3:5] (albo [-2:])
# # oczekiwane: [1, 2, 3] oraz [4, 5]

# zad 6 (punkt 6): wypisz co drugi element listy, a potem liste od konca
# litery = ["a", "b", "c", "d", "e", "f"]
# # oczekiwane: ['a', 'c', 'e'] oraz ['f', 'e', 'd', 'c', 'b', 'a']

# zad 7 (punkty 3 i 7): rozbij zdanie na slowa, wypisz SRODKOWE slowo,
#          a potem sklejs wszystkie slowa z powrotem znakiem "-"
# zdanie = "ala ma kot"
# # oczekiwane: ma oraz ala-ma-kot

# zad 8 (bonus, punkty 3 i 6): sprawdz, czy slowo jest palindromem i wypisz wyrok
# slowo = "kajak"
# # wskazowka: slowo[::-1] == slowo - to gotowy warunek do if (lekcja 3)
# # oczekiwane: kajak to palindrom

# ------------------------------------------------------------
# CO DALEJ - lekcja 7: petle (for / range / while)
# Zauwaz: zeby wypisac 3 miasta, piszesz 3 printy (albo 3 indeksy).
# Petla 'for' wypisze WSZYSTKIE jednym blokiem - i to bedzie nasze
# kolejne slowko.
# ============================================================


