# ============================================================
# LEKCJA 11 - Funkcje: def i return (nazwany kawalek kodu)
# (nowe: def, parametry, wywołanie, return, None)
#
# WAZNA ZASADA TEJ LEKCJI:
#   Do tej pory kazdy problem rozwiazywales "od zera" na górze
#   pliku - kod szl one-way: od gory na dol, raz.
#   Funkcja to nazwany KAWALEK KODU, ktory mozesz WOLAC
#   wiele razy w wielu miejscach: napisz raz, uzywaj wszedzie.
#   Juz od lekcji 1 z nich korzystasz - print(), len(),
#   input(), .append(), range()... Wszedzie jest nazwa()
#   z argumentami. One "dzialaja magicznie", a teraz napiszesz
#   wlasna.
# ============================================================

# ------------------------------------------------------------
# 1. Po co funkcja - stop kopiuj-wklejaj
# ------------------------------------------------------------

print("===== 1. po co funkcja - stop kopiuj-wklejaj =====")

# trzy osoby wchodza do klasy, a Ty kazdym razem kopiujesz:
print("Czesc, Ania!")
print("Czesc, Bartek!")
print("Czesc, Kasia!")

# ten sam kod trzy razy - zmienia sie tylko imie.
# Wlasnie opisales FUNKCJE: WEZ imie -> WYPISZ powitanie.
# Czas ja napisac:
def przywitaj(imie):
    print(f"Czesc, {imie}!")

# 'def' = "tu zaczyna sie funkcja" (define)
# 'przywitaj' = NAZWA funkcji
# 'imie' w nawiasach = PARAMETR (pudełko na to, co wlozysz)
# ciało = wszystko wciete pod def (jak pod 'if' z L3
# i pod 'for' z L7 - wcięcie = blok)

przywitaj("Ania")
przywitaj("Bartek")
przywitaj("Kasia")

# Czesc, Ania!
# Czesc, Bartek!
# Czesc, Kasia!

# def = NAPISZ raz, nazwa() = UZYJ tyle razy, ile chcesz.

# ------------------------------------------------------------
# 2. Budowa: def, parametry, ciało
#    (zapis: def NAZWA(param1, param2): a potem wcięte ciało)
# ------------------------------------------------------------

print("===== 2. budowa funkcji =====")

def dodaj(a, b):
    print(f"{a} + {b} = {a + b}")

dodaj(2, 3)     # 2 + 3 = 5
dodaj(10, 20)   # 10 + 20 = 30
dodaj(1, 1)     # 1 + 1 = 2

# jedna definicja - wiele wywołan, kazde z innymi argumentami.
# argument = to, co WKLADASZ przy wywołaniu
# parametr = to, co funkcja "przyjmuje" (pudełko w nawiasach def)

# funkcja moze miec tez ZERO parametrów:
def linia():
    print("--------------------------------------NASTEPNY PRZYKLAD--------------------------------------------")
    

linia()
# ----------------

# ------------------------------------------------------------
# 3. return - zwraca wartosc, nie pokazuje
#    To NAJWAZNIEJSZA czesc lekcji. Zostaw to w glowie:
#    print(...)  WYDRUKOWUJE (i nic nie zwraca)
#    return ... WYSYLA wartosc z powrotem - mozesz ja
#               zapamietac, policzyc, wciagnac dalej
# ------------------------------------------------------------

print("===== 3. return - zwraca wartosc =====")

def dodaj_zw(a, b):
    return a + b

wynik = dodaj_zw(2, 3)     # 'wynik' dostaje LICZBE 5
print(wynik)               # 5
print(wynik * 2)           # 10  <- z wynikiem robisz CO CHCESZ
print(dodaj_zw(10, 20))    # 30  (bez pamietania - od razu w druku)

# porownaj z punktem 2: tam 'dodaj' sama drukowala i nic nie
# zwracala - wiec nie bylo co pamietac. return = "wyciagam
# wynik z funkcji, abym mial go w zwie".

# ------------------------------------------------------------
# 4. Funkcja bez return zwraca None
#    None to "brak wartosci" - nie zero, nie pusty napis,
#    po prostu NIEC. Funkcja, ktora nic nie zwraca,
#    zwraca zawsze None.
# ------------------------------------------------------------
linia()
print("===== 4. None - funkcja bez return =====")

def przywitaj_w(imie):
    print(f"Czesc, {imie}!")

x = przywitaj_w("Ania")     # Czesc, Ania!   <- to drukuje ciało
print(x)                    # None           <- a return nie bylo
print(x == None)            # True

# typowe na poczatku: mylisz print z returnem.
# print  = "pokaz na ekranie"
# return = "oddaj wartosc temu, kto wywolal funkcje"

# ------------------------------------------------------------
# 5. if / elif w srodku funkcji (L3 w sluzbie L11)
#    W srodku funkcji dziala WSZYSTKO, co juz umiesz:
#    warunki, petle, stringi, listy, slowniki...
# ------------------------------------------------------------
linia()
print("===== 5. if / elif w srodku funkcji =====")

def kategoria_wieku(wiek):
    if int(wiek) < 18:
        return "mlody"
    elif int(wiek) < 65:
        return "dorosly"
    else:
        return "senior"

print(kategoria_wieku(10))    # mlody
print(kategoria_wieku(40))    # dorosly
print(kategoria_wieku(70))    # senior
print(kategoria_wieku(0))
print(kategoria_wieku("0"))

# zwróć uwage: kazda droga przez funkcje (mlody/dorosly/senior)
# konczy sie return - wiec wywołanie zawsze cos zwraca.
# return mozesz wciagnac prosto w f-stringa:
print(f"40-latka: {kategoria_wieku(40)}")   # 40-latka: dorosly

# ------------------------------------------------------------
# 6. Petla w srodku funkcji + zmienna lokalna
# ------------------------------------------------------------
linia()
print("===== 6. petla w srodku funkcji =====")

def suma_z_listy(lista):
    suma = 0                     # 'suma' istnieje TYLKO w srodku
    for liczba in lista:
        suma += liczba           # akumulator z L7, teraz w funkcji
    return suma

print(suma_z_listy([1, 2, 3, 4]))   # 10
print(suma_z_listy([5, 10]))        # 15
print(suma_z_listy([]))             # 0   <- pusta lista: petla wcale
                                    #     nie wchodzi, zwracamy 0

print(suma_z_listy)
a = suma_z_listy

print(a([1,2,4]))

print(suma_z_listy(lista=[1,2,4]))
print(suma_z_listy(lista=[1,2,4]))
linia()
def dzielenie(a, b):
    print(f"{a} / {b} = {a / b}")

dzielenie(b =7, a = 0)


def dzielenie_i_dodaj(a, b, plus=10):
    print(f"{a} / {b} + {plus} = {a / b + plus}")


dzielenie_i_dodaj(7,7, 10)
dzielenie_i_dodaj(7,7)
def dzielenie_i_dodaj(a, b, plus=10):
    if b != 0:
        print(f"{a} / {b} + {plus} = {a / b + plus}")
    else:
        print('nie mozna spelnic warunku')


def dzielenie_i_dodaj(a, b, plus=10):
    if b == 0:
        print('nie mozna spelnic warunku')
    else:
        print(f"{a} / {b} + {plus} = {a / b + plus}")

    
linia()
dzielenie_i_dodaj(-7,7)
dzielenie_i_dodaj(9, 0)

# a co z 'suma' po wywołaniu?
# print(suma)
# blad: NameError: name 'suma' is not defined
# Zmienna stworzona w srodku funkcji jest LOKALNA: umiera,
# gdy funkcja sie konczy. To zaleta - nie miesza sie
# z zmiennymi z zewnatrz.

# ------------------------------------------------------------
# 7. Podsumowanie lekcji
# ------------------------------------------------------------

# def nazwa(param):   -> definicja (napisana RAZ)
# nazwa(arg)          -> wywołanie (używane wiele razy)
# return wartosc      -> wysyla wynik z powrotem
# print() w srodku    -> tylko pokazuje, nic nie zwraca
# brak return          -> zwraca None
# w srodku funkcji dziala wszystko: if/elif (L3), petla (L7),
# lista (L5-L6), slownik (L9-L10)

# ------------------------------------------------------------
# 8. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadania sa NIEZALEZNE - kazde piszesz od nowa.
#    Format jak w L8-L10: Dane startowe + Kroki + '# oczekiwane:'.
# ------------------------------------------------------------
print("===== 8. mini-zadania =====")

# zad 1 (punkt 3): funkcja zwracajaca kwadrat liczby.
# Kroki:
#   1. def kwadrat(liczba):
#   2. W srodku (wcięte!): return liczba * liczba
#   3. Wypisz: print(f"Kwadrat z 5: {kwadrat(5)}")
#      (wywołanie stoi w srodku f-stringa, w {...})
# # oczekiwane: Kwadrat z 5: 25

# zad 2 (punkt 2): funkcja z DWOMA parametrami.
# Kroki:
#   1. def para(a, b):
#   2. W srodku: print(f"{a} i {b} tworza pare")
#   3. Wywolaj trzy razy: para("Ania", "Bartek"),
#      para("kot", "pies"), para(1, 2)
# # oczekiwane:
# # Ania i Bartek tworza pare
# # kot i pies tworza pare
# # 1 i 2 tworza pare

# zad 3 (punkt 5): funkcja z if/elif/else.
# Kroki:
#   1. def ocena_na_stopnie(ocena):   (ocena to liczba 1-6)
#   2. if ocena >= 5: return "bdb"
#      elif ocena >= 3: return "dobr"
#      else: return "do poprawki"
#   3. Wypisz: print(f"6 to: {ocena_na_stopnie(6)}")
#      oraz  print(f"2 to: {ocena_na_stopnie(2)}")
# # oczekiwane:
# # 6 to: bdb
# # 2 to: do poprawki

# zad 4 (BONUS, punkt 6 + L10): ile ocen ma dany uczen.
# Dane startowe:
#   oceny = {"Ania": [5, 4], "Bartek": [3], "Kasia": [5, 6, 5]}
# Kroki:
#   1. def ile_ocen(uczniowie, imie):
#   2. W srodku: return len(uczniowie[imie])
#      (slownik z listami z L10! len() z L4/L5)
#   3. Wypisz: print(f"Kasia ma {ile_ocen(oceny, 'Kasia')} ocen")
# # oczekiwane: Kasia ma 3 ocen

# ------------------------------------------------------------
# CO DALEJ - lekcja 12: funkcje cd. + mini-projekty
# Funkcje juz umiesz - teraz laczymy je w pelne programy:
# kalkulator, gryps vs komputer, dziennik klasy... plus mala
# nowosc: parametry z wartoscia domyslna.
# ============================================================