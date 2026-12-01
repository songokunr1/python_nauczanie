# ============================================================
# LEKCJA 9 - Slowniki {}: kontener na PARY (klucz -> wartosc)
# (nowe: tworzenie {}, odczyt slownik["klucz"], dodawanie/podmiana
#        slownik["klucz"] = x, del, KeyError, .keys(), .values(),
#        for klucz, wartosc in slownik.items())
#
# WAZNA ZASADA TEJ LEKCJI:
#   Lista (L5) pyta NUMEREM:  miasta[0], miasta[1], miasta[2]...
#   Slownik pyta NAZWA:       uczniowie["Ania"]
#   Nie musisz pamietac, ktory to z kolejnych - wystarczy klucz.
#
# Slowo 'dict' bylo juz zapowiedziane w lesson_01.py ({}). Wracamy po nie.
# ============================================================

# ------------------------------------------------------------
# 1. Co to slownik - pary, nie kolejnosc
#    string  = JEDEN napis:            "kot"
#    lista   = WIELE rzeczy w kolejnosci: ["kot", "pies"]
#    slownik = PARY klucz -> wartosc:   {"kot": 4, "pies": 4}
#    Analogia: ksiazka telefoniczna. Nie pytasz 'kto jest w pozycji 3',
#    tylko 'jaki numer ma Bartek'.
# ------------------------------------------------------------

print("===== 1. co to slownik =====")

# lista - dostep NUMEREM (indeks z L6):
miasta = ["Krakow", "Warszawa", "Gdansk"]
print(miasta[1])        # Warszawa  (musze wiedziec, ze to 2. miasto = indeks 1)

# slownik - dostep NAZWA (kluczem):
uczniowie = {"Ania": 25, "Bartek": 30, "Kasia": 20}  

print(uczniowie["Bartek"])   # 30  (nie obchodzi mnie, ktory z kolejnosci -
                             # pytam wprost: ile lat ma Bartek?)

# budowa slownika: KLUCZ : WARTOSC , oddzielone przecinkami, w {}
#    klucz   -> to, po czym PYTASZ   (najczesciej string - 'imie')
#    wartosc -> to, co DOSTAJESZ     (dowolny typ: int, float, bool...)

# ta sama 'prawda' na dwa sposoby - poczuj roznice:
oceny_listy = [5, 4, 3]                # ocena 5 jest 'gdzies na poczatku'
oceny_dict = {"Ania": 5, "Bartek": 4, "Kasia": 3}
print(oceny_listy[0])                  # 5   (czyli Ania? skad mam wiedziec!)
print(oceny_dict["Ania"])              # 5   (wprost: Ania ma 5)

# pusty slownik - na razie pusty, bedziemy dodawac
pusty = {}
print(pusty)            # {}
print(len(pusty))       # 0  (ten sam len() co dla list i stringow)

# ------------------------------------------------------------
# 2. Odczyt i KeyError - krewny IndexError z L6
#    slownik["klucz"] -> wartosc spod tego klucza
#    klucz NIE ISTNIEJE -> blad KeyError
# ------------------------------------------------------------

print("===== 2. odczyt i KeyError =====")

uczniowie = {"Ania": 25, "Bartek": 30, "Kasia": 20}
print(uczniowie["Ania"])      # 25
print(uczniowie["Kasia"])     # 20

# w liscie za indeksow poza zakresem byl IndexError (L6):
#   miasta[99]  ->  IndexError: list index out of range
# w slowniku poza-zakresem nazywa sie KeyError:
# print(uczniowie["Adam"])
# blad: KeyError: 'Adam'
# (w slowniku NIE MA klucza 'Adam' - Python nie wymysli wartosci 'na oko')

# swiadomie: zanim zapytasz, mozna SPRAWDZIC - i do tego sluzzy 'in' (pkt 4)

# ------------------------------------------------------------
# 3. Dodawanie i podmiana - TEN SAM zapis: slownik[klucz] = wartosc
#    klucz JUZ jest      -> podmieniamy wartosc (len sie NIE zmienia)
#    klucz JESZCZE NIE jest -> DODAJEMY nowa pare (len ROSNIE)
#    To najpodstepniejsza rzecz w slownikach - patrz na len():
# ------------------------------------------------------------

print("===== 3. dodawanie vs podmiana =====")

uczniowie = {"Ania": 25, "Bartek": 30}
print(f"Na starcie: {uczniowie}, len={len(uczniowie)}")

uczniowie["Ola"] = 22         # 'Ola' NIE istniala -> to DODANIE nowej pary
print(f"Po dodaniu Oli: {uczniowie}, len={len(uczniowie)}")   # len=3

uczniowie["Ania"] = 26        # 'Ania' JUZ istniala -> to PODMIANA (25 -> 26)
print(f"Po podmianie Ani: {uczniowie}, len={len(uczniowie)}")  # len NADAL 3!

# ten sam zapis 'slownik[klucz] = wartosc' robi wiec DWSIE rzeczy.
# Skad Python wie, ktora? Patrzy, czy klucz juz istnieje. Len() mowi prawde.

# usuwanie calej pary: del
print("Przed del:", uczniowie)
del uczniowie["Bartek"]       # usuwamy pare SPOD KLUCZA 'Bartek'
print("Po del:", uczniowie)   # zostala {'Ania': 26, 'Ola': 22}
# del nieistniejacego klucza -> KeyError, dokladnie jak odczyt:
# del uczniowie["Bartek"]     # 'Bartek' zostal wlasnie usuniety
# blad: KeyError: 'Bartek'

# ------------------------------------------------------------
# 4. 'in' w slowniku - pyta o KLUCZE (nie o wartosci!)
#    to samo 'in' co z list (L5), ale tu: 'czy taki klucz istnieje?'
# ------------------------------------------------------------

print("===== 4. in - czy klucz istnieje =====")

uczniowie = {"Ania": 26, "Bartek": 30, "Kasia": 20}
print("Ania" in uczniowie)     # True   (klucz 'Ania' JEST)
print("Adam" in uczniowie)     # False  (klucz 'Adam' NIE JEST)
print(26 in uczniowie)         # False! 'in' patrzy TYLKO na klucze (imiona),
                               # wartosc 26 jest dla niego niewidzialna

# dlatego 'in' to Twoja tarcza na KeyError:
if "Adam" in uczniowie:
    print(uczniowie["Adam"])
else:
    print("Brak Adama w bazie - nie pytam, nie ma bledu.")

# porownaj z lista: tam 'in' pytalo 'czy TEN ELEMENT jest na liscie'.
# Tu 'in' pyta 'czy TAKI KLUCZ istnieje'. Zawsze o klucze/elementy, nigdy
# o wartosci 'w srodku'.

# ------------------------------------------------------------
# 5. len(), .keys(), .values() - zajrzenie do srodka slownika
#    slownik pamieta KOLEJNOSC wstawiania (od Pythona 3.7 - pewne)
# ------------------------------------------------------------

print("===== 5. keys i values =====")

uczniowie = {"Ania": 26, "Bartek": 30, "Kasia": 20}
print(len(uczniowie))             # 3  (ile PAR, nie ile liter!)
print(uczniowie.keys())           # dict_keys(['Ania', 'Bartek', 'Kasia'])
print(uczniowie.values())         # dict_values([26, 30, 20])

# keys()  -> wszystkie KLUCZE  (po czym pytamy)
# values() -> wszystkie WARTOSCI (co dostajemy)
# kolejnosc = kolejnosc, w jakiej wstawilismy pary - nie alfabetyczna!

# ------------------------------------------------------------
# 6. Petla po slowniku - for klucz, wartosc in slownik.items()
#    .items() zwraca PARY, a 'for imie, wiek in ...' rozpakowuje
#    kazda pare do dwoch zmiennych naraz. Jedyny nowy wzorzec tej
#    lekcji - zapamietaj go jako calosc:
#        for KLUCZ, WARTOSC in slownik.items(): # slownik.values() or slownik.keys()
#    I od razu laczymy z akumulatorem z L7!
# ------------------------------------------------------------

print("===== 6. petla po slowniku =====")

uczniowie = {"Ania": 25, "Bartek": 30, "Kasia": 20}

for imie, wiek in uczniowie.items():
    print(f"{imie} ma {wiek} lat")

for element in uczniowie.items():
    print(f"{element[0]} ma {element[1]} lat")

# Ania ma 25 lat
# Bartek ma 30 lat
# Kasia ma 20 lat

# akumulator z L7 + .items() = srednia wieku:
suma = 0                          # pudelko PRZED petla (zasada z L7!)
for imie, wiek in uczniowie.items():
    suma += wiek                  # dokladamy kolejna wartosc
srednia = suma / len(uczniowie)   # 75 / 3 - len() z pkt 5
print(f"Suma lat: {suma}, srednia: {srednia}")
# Suma lat: 75, srednia: 25.0

# (mozna tez 'for imie in uczniowie:' - wtedy dostajesz same KLUCZE,
#  a wartosc i tak wyciagniesz przez uczniowie[imie]. Ale .items() jest
#  czytelniejsze - jego sie trzymamy.)

# ------------------------------------------------------------
# 7. Projekt: ZAKUPY Z CENAMI
#    Obietnica ze stopki lekcji 8: 'menu zakupow nastepnym razem
#    dostanie CENY'. slownik idealnie nadaje sie do 'cos -> jego cena'.
#    Bez inputu - odpala sie od razu. for + 'in' + akumulator w jednej robocie.
# ------------------------------------------------------------

print("===== 7. projekt: zakupy z cenami =====")

ceny = {"chleb": 5, "mleko": 4, "jajka": 7, "ser": 12, "woda": 3+1}   # produkt -> cena w zl
koszyk = ["chleb", "mleko", "jajka", "chleb", "woda"]    # lista z L5 (chleb x2!)

rachunek = 0
for produkt in koszyk:
    if produkt in ceny:           # 'in' z pkt 4: czy znamy cene produktu?
        cena = ceny[produkt]      # odczyt z pkt 2
        rachunek += cena          # akumulator z L7
        print(f"{produkt}: {cena} zl")
    else:
        print(f"{produkt}: BRAK CENY - nie liczymy!")

print(f"RAZEM: {rachunek} zl")
# chleb: 5 zl
# mleko: 4 zl
# jajka: 7 zl
# chleb: 5 zl
# woda: BRAK CENY - nie liczymy!
# RAZEM: 21 zl

# zauwaz: 'woda' jest w koszyku, ale nie ma jej w slowniku cen.
# Bez zabezpieczenia 'if produkt in ceny' byloby KeyError z pkt 2.
# Listy trzymaja KOLEJNOSC zakupow, slownik CENNIK - kazde robi to, w czym dobre.

# przyklad jak sprobowac wyciagnac wartosc z klucza ktorego może nie być i chcemy ustawic domyślna wartość

print(ceny.get("makaron", 5 )  
)

# ------------------------------------------------------------
# 8. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadania sa NIEZALEZNE - kazde piszesz od nowa.
#    Format jak w L8: Dane startowe + Kroki + '# oczekiwane:'.
#    Slowniki nie losuja - wyniki sa ZAWSZE takie same.
# ------------------------------------------------------------
print("===== 8. mini-zadania =====")

# zad 1 (punkty 1 i 2): ksiazka telefoniczna - odczyt po kluczu.
# Dane startowe: telefony = {"Ania": "111-222-333", "Bartek": "601-234-567"}
# Kroki:
#   1. Utworz slownik telefony z dwoma parami (klucze to imiona,
#      wartosci to numery JAKO STRINGI - w apostrofach!)
#   2. Wypisz numer Bartka f-stringiem: print(f"Numer Bartka: {telefony['Bartek']}")
#      (uwaga: w srodku f-stringa klucza szukanego '...' w srednich {...})
# # oczekiwane: Numer Bartka: 601-234-567

# zad 2 (punkt 3): dodawanie vs podmiana na wlasne oczy.
# Dane startowe: uczniowie = {"Ania": 25, "Bartek": 30}
# Kroki:
#   1. Wypisz len(uczniowie) - ma byc 2
#   2. DODAJ nowa pare: uczniowie["Ola"] = 22  i wypisz len - ma byc 3
#   3. PODMIEN wartosc: uczniowie["Ania"] = 26 i wypisz len - ciagle 3!
#   4. Na koniec wypisz caly slownik: print(uczniowie)
# # oczekiwane: 2, 3, 3, {'Ania': 26, 'Bartek': 30, 'Ola': 22}

# zad 3 (punkt 6 + akumulator L7): ile razem kosztuja wszystkie produkty.
# Dane startowe: ceny = {"chleb": 5, "mleko": 4, "jajka": 7}
# Kroki:
#   1. PRZED petla: suma = 0
#   2. 'for nazwa, cena in ceny.items():' i w srodku: suma += cena
#   3. PO petli (bez wcieta!) wypisz: print(f"Razem: {suma} zl")
# # oczekiwane: Razem: 16 zl

# zad 4 (BONUS, punkty 4 i 6 + break z L7): znajdz PIERWSZY produkt
# drozszy niz 6 zl i natychmiast zakoncz petle.
# Dane startowe: ceny = {"chleb": 5, "mleko": 4, "ser": 12, "jajka": 7}
# Kroki:
#   1. 'for nazwa, cena in ceny.items():'
#   2. W srodku if: cena > 6  ->  wypisz f"Drogi: {nazwa} ({cena} zl)" i break
#   3. Zajrzyj do slownika: kolejnosc to kolejnosc wstawiania (pkt 5),
#      wiec 'ser' wpadnie jako pierwszy z drogich - 'jajka' (7 zl) już
#      nie zostaje sprawdzona, bo break.
# # oczekiwane: Drogi: ser (12 zl)
# # Gdybysmy nie uzyli break, wyszlyby DWA wiersze (ser ORAZ jajka).

# ------------------------------------------------------------
# CO DALEJ - lekcja 10: listy + slowniki razem (zagniezdzenie)
# (a w lekcji 11 w koncu nadejdą FUNKCJE)
# Do tej pory kazdy problem rozwiazywales 'od zera' na gorze pliku.
# Funkcja to nazwany kawalek kodu, ktory mozna WOLAC wiele razy:
#     def przywitaj(imie):
#         print(f"Czesc, {imie}!")
#     przywitaj("Ania")     # Czesc, Ania!
#     przywitaj("Bartek")   # Czesc, Bartek!
# Znasz ich juz tony: print(), len(), input(), .append(), range()...
# Czas napisac wlasna.
# ============================================================
