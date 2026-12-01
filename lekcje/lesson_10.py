# ============================================================
# LEKCJA 10 - Wszystko razem: listy + slowniki (zagniezdzenie)
# (nowe jest TYLKO JEDNO: kontener w kontenerze -
#        lista, ktora trzyma slowniki  oraz  slownik, ktory trzyma listy)
# Reszta to powtorka L2-L9: indeks, klucz, 'in', petla, akumulator.
#
# WAZNA ZASADA TEJ LEKCJI:
#   Do tej pory kazdy kontener byl PLASKI:
#     miasta = ["Krakow", "Warszawa"]      - lista napisow
#     ceny   = {"chleb": 5, "mleko": 4}   - slownik liczb
#   Ale nic nie mowi, ze w liscie musza byc SAME napisy,
#   a w slowniku SAME liczby. W kazdym z nich moze stac
#   KONTENER: lista moze trzymac slowniki, slownik moze
#   trzymac listy. Jak szuflada w szufladzie.
#   Nic nowego nie uczysz sie - tylko skladasz to, co juz umiesz.
# ============================================================

# ------------------------------------------------------------
# 1. Lista, ktora trzyma slowniki - ksiazka telefoniczna 2.0
#    W L9 miales slownik {imie -> numer}. Jeden problem:
#    slownik zna tylko KLUCZE - gdyby chcialy sie wpisac
#    DWA Anie, druga nadpisalaby pierwsza!
#    Lista NIE ma tego problemu: kazdy wpis to osobny
#    slownik, a do tego lista dodaje KOLEJNOSC (L5).
# ------------------------------------------------------------

print("===== 1. lista slownikow =====")

telefony = [
    {"imie": "Ania",   "numer": "111-222-333"},
    {"imie": "Bartek", "numer": "601-234-567"},
    {"imie": "Ania",   "numer": "555-123-456"},   # druga Ania!
]

print(telefony)
print(len(telefony))   # 3 - ile SLOWNIKOW jest w liscie

# czytamy "dwa pytania za soba" (ta sama notacja co w L5-L9):
print(telefony[0])            # {'imie': 'Ania', 'numer': '111-222-333'}
                              # telefony[0] -> lista pyta NUMEREM (L6)
                              # i zwraca SLOWNIK
print(telefony[0]["imie"])    # Ania
                              # a potem slownik pyta KLUCZEM (L9)
print(telefony[2]["numer"])   # 555-123-456

# jeden zapis = dwa pytania:
#   telefony[2]    -> "we z listy element numer 2"     (L6)
#   ["numer"]      -> "z tego slownika wez klucz 'numer'"  (L9)
# kolejnosc ma znaczenie - najpierw lista, potem slownik.

# a co z kluczem, ktorego nie ma? To normalny KeyError z L9:
# print(telefony[0]["adres"])
# blad: KeyError: 'adres'
# (ten slownik ma tylko klucze 'imie' i 'numer')

# ------------------------------------------------------------
# 1.5. Dlaczego nie zwykly slownik z L9? Spróbujmy i zobaczmy.
# ------------------------------------------------------------

print("===== 1.5. dlaczego nie zwykly slownik? =====")

# slownik z L9 {imie -> numer} tez sie podobno nadaje - dodajmy
# do niego DWA Anie i zobaczmy, co sie stanie:
slownik_telefonow = {}
slownik_telefonow["Ania"] = "111-222-333"   # pierwsza Ania - dodana
print(slownik_telefonow)
slownik_telefonow["Ania"] = "555-123-456"   # druga Ania - PODMIONA!
print(slownik_telefonow)
print(len(slownik_telefonow))
# {'Ania': '111-222-333'}
# {'Ania': '555-123-456'}
# 1

# zobacz: len=1, pierwszy numer ZGINEL. Pytanie o ten sam klucz
# dwa razy = podmiana (punkt 3 z L9). Slownik to ksiazka
# telefoniczna z JEDNA kratka na imie.
# Lista slownikow to ksiazka, w ktorej kazda osoba dostaje
# wlasny WPI - nic nie nadpisujemy, tylko dokladamy.

# slownik ma jeszcze jedna wade: nie zna NUMEROW.
# print(slownik_telefonow[1]) by sie roztrzaskal:
# blad: KeyError: 1
# slownik odpowiada tylko na klucze, lista tylko na numery.

# ------------------------------------------------------------
# 2. Petla po liscie slownikow + wyszukiwanie
#    Nie da sie "zapytac listy o Anie" - lista zna tylko NUMER
#    (L6). Znamy imie? Wchodzimy w petle (L7) i kazdy wpis
#    sprawdzamy warunkiem (L3). Ten wzorzec bedziesz widzial
#    w 90% realnych programow - zapamietaj go jako calosc.
# ------------------------------------------------------------

print("===== 2. petla + warunek po liscie slownikow =====")

for osoba in telefony:
    print(f"{osoba['imie']}: {osoba['numer']}")
# Ania: 111-222-333
# Bartek: 601-234-567
# Ania: 555-123-456

# wyszukiwanie: w liscie sa DWA Anie - wypisz numer PIERWSZEJ:
szukana = "Ania"
znaleziono = False

for osoba in telefony:
    if osoba["imie"] == szukana:        # warunek z L3
        print(f"Znaleziona {szukana}: {osoba['numer']}")
        znaleziono = True
        break                            # L7: pierwsze trafienie wystarczy
if not znaleziono:                       # 'not' z L3
    print(f"{szukana} nie ma w ksiazce")
# Znaleziona Ania: 111-222-333

# zauwaz: 'if' stoi w SRODKU 'for' (podwójne wcięcie, jak w L7-L9) -
# warunek sprawdza kazdy element osobno, petla leci dalej,
# az 'break' ja zatrzyma.

# ------------------------------------------------------------
# 2.5. Lista z numerami + wyszukiwanie: tego co nie ma, i liczenie
# ------------------------------------------------------------

print("===== 2.5. lista z numerami, wyszukiwanie, liczenie =====")

# prawdziwa ksiazka telefoniczna ma NUMERY PORZADKOWE.
# Python zna kolejnosc sama, ale mozesz tez zliczyc wlasna
# (licznik z L7):
numer = 1
for osoba in telefony:
    print(f"{numer}. {osoba['imie']}: {osoba['numer']}")
    numer += 1
# 1. Ania: 111-222-333
# 2. Bartek: 601-234-567
# 3. Ania: 555-123-456

# a co jak szukamy kogos, KTO NIE MA w liscie?
szukana = "Adam"
znaleziono = False
for osoba in telefony:
    if osoba["imie"] == szukana:
        print(f"Znaleziony {szukana}: {osoba['numer']}")
        znaleziono = True
        break
if not znaleziono:
    print(f"{szukana} nie ma w ksiazce")
# Adam nie ma w ksiazce
# <- do tego sluzy wlasnie rozgalenie 'not znaleziono':
#    petla dojechala do konca, zadne trafienie, flaga zostala False.

# a co jak zamiast BREAKA chcemy WSZYSTKIE trafienia?
# Sa DWA Anie - policzmy je (licznik z L7, tym razem w srodku
# NIE ma breaka - petla musi dojechac do konca!):
ania = 0
for osoba in telefony:
    if osoba["imie"] == "Ania":
        ania += 1
print(f"ania wystepuje w ksiazce: {ania} razy")
# Ani w ksiazce: 2

# dwa wzorce wyszukiwania do zapamietania:
#   BREAK   -> pierwsze trafienie i stop (szybko)
#   LICZNIK -> wszystkie trafienia, policzone (dokladnie)

# ------------------------------------------------------------
# 3. Slownik z listami - odwrotna strona medalu
#    L9: oceny = {"Ania": 5}         - jedna ocena na ucznia
#    Teraz: oceny = {"Ania": [5, 4]} - wiele ocen na ucznia!
#    odczyt oceny["Ania"] nie daje liczby - daje LISTE,
#    a z lista robisz juz wszystko, co umiesz od L5/L6.
# ------------------------------------------------------------

print("===== 3. slownik z listami =====")

oceny = {"Ania": [5, 4], "Bartek": [3], "Kasia": [5, 6, 5]}
print(oceny["Ania"])         # [5, 4]  <- cala lista!
print(oceny["Ania"][0])      # 5       <- odczyt, potem INDEKS (L6)
print(oceny["Ania"][-1])     # 4       <- ostatnia ocena Ani
print(oceny["Bartek"][0])    # 3
print(len(oceny["Kasia"]))   # 3       <- ile ocen ma Kasia

# srednia z listy = petla + akumulator (L7) w srodku slownika (L9):
imie = "Kasia"
suma = 0                        # pudelko PRZED petla (zasada z L7!)
for ocena in oceny[imie]:
    suma += ocena
srednia = suma / len(oceny[imie])
print(f"{imie}: suma={suma}, srednia={srednia}")
# Kasia: suma=16, srednia=5.333333333333333

# ------------------------------------------------------------
# 3.5. 'in' wewnatrz listy w slowniku
# ------------------------------------------------------------

print("===== 3.5. 'in' wewnatrz listy w slowniku =====")

# czemu nie slownik z L9 {"Ania": 5}? Prosto: miesci sie w nim
# JEDNA ocena. Dwa sprawdziany i co? Trzeba by wybrac: zostawic
# pierwsza, ostatnia? Lista w slowniku nie ma tego problemu:
# oceny sie po prostu dokladaja.

# 'in' z L5 tez tu zadziala - tylko zapis jest dluzszy:
oceny = {"Ania": [5, 4], "Bartek": [3], "Kasia": [5, 6, 5]}
print(6 in oceny["Kasia"])      # True  - na liscie Kasi jest szóstka
print(6 in oceny["Bartek"])     # False - Bartek ma tylko trójke

# zobacz ROZNICE jednego kroku:
#   6 in oceny          <- czy 6 to KLUCZ?  (odpowiedz z L9: False,
#                          klucze to imiona)
#   6 in oceny["Kasia"] <- czy 6 jest na LISCIE Kasi? (nowa: True)

# i petla: "ostatnia ocena" kazdego ucznia:
for imie in oceny:               # 'for imie in slownik' = same KLUCZE (L9)
    print(f"{imie} - ostatnia ocena: {oceny[imie][-1]}")
# Ania - ostatnia ocena: 4
# Bartek - ostatnia ocena: 3
# Kasia - ostatnia ocena: 5

# ------------------------------------------------------------
# 4. Zmiana w srodku: oceny["Ania"].append(6)
#    Podstep z L9 w kwadracie: "slownik[klucz] = x" mial DWA
#    znaczenia (dodanie pary vs podmiana). Teraz jest TRZECIA
#    droga: wyciagamy liste i zmieniamy HEJ. Slownik zostaje
#    w ciele (ile par), rosnie lista w srodku.
# ------------------------------------------------------------

print("===== 4. append w srodku slownika =====")

oceny = {"Ania": [5, 4], "Bartek": [3]}
print(oceny)

oceny["Ania"].append(6)         # 1) wyciagamy liste spod 'Ania'
                                # 2) dodajemy do NIEJ nowa ocene
print(oceny)
print(len(oceny))               # 2  <- slownik NIE urosl!
print(len(oceny["Ania"]))       # 3  <- urosla za to lista

# ale uwaga: .append() moze dodac tylko do listy, ktora JUZ JEST.
# 'Piotrek' jeszcze nie ma w slowniku, wiec
# oceny["Piotrek"].append(5) to błąd KeyError (slownik najpierw
# szuka klucza, a go nie ma):
# oceny["Piotrek"].append(5)
# blad: KeyError: 'Piotrek'
# najpierw "zakładamy" go wlasną lista (punkt 3 z L9!):
oceny["Piotrek"] = [5]          # dodanie nowej pary: klucz -> nowa lista
print(oceny)
print(len(oceny))               # 3  <- teraz slownik urosl (nowa para)
oceny["Piotrek"].append(4)      # a teraz juz moga appendowac
print(oceny)

# dwa ruchy w jednym (ten wzorzec bedzie Ci sie przydal):
#   oceny[imie] = [pierwsza]     <- "zakladam ucznia"
#   oceny[imie].append(nastepna) <- "dokladam kolejne"

# ------------------------------------------------------------
# 4.5. Zmiana i usuwanie "głęboko wnetrzu"
# ------------------------------------------------------------

print("===== 4.5. zmiana wartosci wewnatrz listy dla poszczegolnego elementu/indexu =====")

oceny = {"Ania": [5, 4, 6], "Bartek": [3]}

# zmienmy DRUGA ocene Ani:
# najpierw wyciagamy liste (klucz), potem wybieramy element (numer),
# i przypisujemy - jak w L6, tylko droga jest dluzsza:
oceny["Ania"][1] = 2
print(oceny)
# {'Ania': [5, 2, 6], 'Bartek': [3]}

# usuńmy pierwsza: 'del' tez umi ta dwustopniowa notacje:
del oceny["Ania"][0]
print(oceny)
print(len(oceny["Ania"]))      # 2   <- slownik dalej ma 2 pary,
print(len(oceny))              # ale lista Ani sie skrocila

# albo usunięcie PO WARTOSCI - .remove() (L5) tez zadziala na
# kazdej liscie, do ktorej dotrzemy:
oceny["Ania"].remove(2)
print(oceny)
# {'Ania': [6], 'Bartek': [3]}

# zasada taka sama jak z L9, tylko teraz sa DWA 'leny':
#   len(oceny)        -> ile PAR ma slownik
#   len(oceny[imie])  -> ile ocen ma dany uczen
# nie myl ich - kazde pyta o cos innego.

# ------------------------------------------------------------
# 5. Projekt: DZIENNIK KLASY
#    Wszystko, co umiesz, w jednym kawalku:
#    slownik z listami (pkt 3) + petla po .items() (L9)
#    + akumulator i rekord (L7) w jednym przelocie.
# ------------------------------------------------------------

print("===== 5. projekt: dziennik klasy =====")

klasa = {
    "Ania":   [5, 5],
    "Bartek": [3, 4, 4],
    "Kasia":  [6, 5, 4, 5],
}

najlepsza_imie = ""
najlepsza_srednia = 0
for imie, lista_ocen in klasa.items():     # rozpakowanie par z L9
    suma = 0
    for ocena in lista_ocen:               # PĘTLA W PĘTLI - nic trudnego:
        suma += ocena                      # wewnetrzna leci do konca
    srednia = suma / len(lista_ocen)       # i dopiero nastepny uczen
    print(f"{imie}: srednia {srednia:.2f}")
    if srednia > najlepsza_srednia:        # rekord, jak w L7/L8
        najlepsza_srednia = srednia
        najlepsza_imie = imie

print(f"Najlepiej uczacy sie: {najlepsza_imie} ({najlepsza_srednia:.2f})")
# Ania: srednia 5.00
# Bartek: srednia 3.67
# Kasia: srednia 5.00
# Najlepiej uczacy sie: Ania (5.00)

# ciekawostka: {srednia:.2f} to formatowanie liczby do 2 miejsc
# po przecinku - bez niego srednia wyszyla by jako 5.333333333333333.
# Traktuj to jak czarna skrzynke: {liczba:.2f} = "pokaż 2 cyfry po
# przecinku".

# ------------------------------------------------------------
# 5.5. Projekt 2: DZIENNIK PODROZY
#     Inna historia, ta sama struktura! miasto -> lista atrakcji.
# ------------------------------------------------------------

print("===== 5.5. projekt 2: dziennik podrozy =====")

podroze = {
    "Krakow":   ["Wawel", "Rynek", "Kazimierz"],
    "Gdansk":   ["Zielona brama", "Montownia"],
    "Warszawa": ["PL Wilansowska", "Centrum", "Stadion"],
}

# ile miejsc łącznie: petla w pętli (wzorzec z pkt 5!) + licznik:
ile_miejsc = 0
for miasto, atrakcje in podroze.items():
    for miejsce in atrakcje:
        ile_miejsc += 1
print(f"Razem zwiedzalismy: {ile_miejsc} miejsc")
# Razem zwiedzalismy: 8 miejsc

# miasto z NAJWIECEJ atrakcji (rekord z L7/L8):
naj_miasto = ""
naj_ile = 0
for miasto, atrakcje in podroze.items():
    if len(atrakcje) > naj_ile:
        naj_ile = len(atrakcje)
        naj_miasto = miasto
print(f"Najwiecej atrakcji: {naj_miasto} ({naj_ile})")
# Najwiecej atrakcji: Krakow (3)
# (Warszawa tez ma 3, ale 3 > 3 to False - rekord zostaje
#  u tego, kto doszedl do niego PIERWSZY, jak w L7)

# i "tabela" z cala podroza - ', '.join() (L6!):
for miasto, atrakcje in podroze.items():
    print(f"{miasto}: {', '.join(atrakcje)}")
# Krakow: Wawel, Rynek, Kazimierz
# Gdansk: Zielona brama, Montownia
# Warszawa: PL Wilansowska, Centrum, Stadion

# zobacz: CALA logika taka sama jak w dzienniku klasy. Zmieniły
# sie tylko dane. Wlasnie o to w tej lekcji chodzi: gdy raz
# umiesz "kontener w kontenerze", potrafisz przeniesc DOWOLNE
# dane - ten sam zapis, te same wzorce.

# ------------------------------------------------------------
# 6. Podsumowanie: mapa kontenerów
# ------------------------------------------------------------

# string    = jeden napis:               "kot"
# lista     = wiele rzeczy w kolejnosci: ["kot", "pies"]
# slownik   = pary klucz -> wartosc:     {"kot": 4, "pies": 4}
#
# a teraz wiesz, ze kazdy z nich moze trzymac KONTENER:
#   [ {...}, {...} ]   <- lista slownikow    (pkt 1)
#   { "klucz": [...] } <- slownik z listami  (pkt 3)
#   [ [1, 2], [3] ]    <- lista list (tak tez mozna!)
#
# Zasada czytania: kazdy krok odpowiada jednemu kontenerowi.
#   oceny["Kasia"][-1] -> slownik pyta kluczem, lista pyta indeksem.
# Zasada szukania: slownik zna KLUCZ (pytasz wprost),
#                  lista zna tylko NUMER (pytasz petla + 'in').

# ------------------------------------------------------------
# 7. MINI-ZADANIA (odkomentuj i sprawdz)
#    Zadania sa NIEZALEZNE - kazde piszesz od nowa.
#    Format jak w L8/L9: Dane startowe + Kroki + '# oczekiwane:'.
#    Zagniezdzenie nie losuje - wyniki sa ZAWSZE takie same.
# ------------------------------------------------------------
print("===== 7. mini-zadania =====")

# zad 1 (punkt 1): ksiazka telefoniczna - lista slownikow.
# Dane startowe (utworz sam):
#   telefony = [{"imie": "Ania", "numer": "111-222-333"},
#               {"imie": "Bartek", "numer": "601-234-567"},
#               {"imie": "Kasia", "numer": "987-654-321"}]
# Kroki:
#   1. Utwórz liste telefony z TRZYMA slownikami (klucze: 'imie' i
#      'numer', wartosci to napisy w apostrofach).
#   2. W petli 'for osoba in telefony:' wypisz
#      f"{osoba['imie']}: {osoba['numer']}"
#      (uwaga: w srodku f-stringa klucze w APOSTROFACH, bo calosc
#       w cudzyslowach - tak samo jak w L9).
# # oczekiwane:
# # Ania: 111-222-333
# # Bartek: 601-234-567
# # Kasia: 987-654-321

# zad 2 (punkt 1 + akumulator L7): ile lat ma cala klasa.
# Dane startowe:
#   klasa = [{"imie": "Ania", "wiek": 25},
#            {"imie": "Bartek", "wiek": 30},
#            {"imie": "Kasia", "wiek": 20}]
# Kroki:
#   1. PRZED pętla: suma = 0
#   2. 'for uczen in klasa:' i w srodku: suma += uczen["wiek"]
#   3. PO pętli (bez wcięcia!) wypisz: print(f"Razem lat: {suma}")
# # oczekiwane: Razem lat: 75

# zad 3 (punkt 2): najstarszy uczen - rekord jak w L7/L8.
# Dane startowe: taka sama klasa jak w zad 2.
# Kroki:
#   1. PRZED pętla: naj_imie = "" oraz naj_wiek = 0
#   2. 'for uczen in klasa:' i w srodku 'if uczen["wiek"] > naj_wiek:'
#   3. Pod if (podwójne wcięcie!): naj_wiek = uczen["wiek"]
#      oraz naj_imie = uczen["imie"]  (obie linie!)
#   4. PO pętli wypisz: print(f"Najstarszy: {naj_imie} ({naj_wiek} lat)")
# # oczekiwane: Najstarszy: Bartek (30 lat)

# zad 4 (BONUS, punkt 3): kto ma piatke - slownik z listami.
# Dane startowe:
#   oceny = {"Ania": [5, 4], "Bartek": [3, 3], "Kasia": [4, 5]}
# Kroki:
#   1. 'for imie, lista w oceny.items():'  (rozpakowanie par z L9)
#   2. W srodku: 'if 5 in lista:'  ('in' z L5 - czy 5 jest na liscie?)
#   3. Pod if: print(f"{imie} ma piatke")
# # oczekiwane:
# # Ania ma piatke
# # Kasia ma piatke

# zad 5 (punkt 2.5 + L4): kto ma imie zaczynajace sie od litery?
# Dane startowe:
#   klasa = [{"imie": "Ania", "wiek": 25},
#            {"imie": "Bartek", "wiek": 30},
#            {"imie": "Kasia", "wiek": 20},
#            {"imie": "Ala", "wiek": 22}]
# Kroki:
#   1. 'for uczen in klasa:'
#   2. W srodku: 'if uczen["imie"].startswith("A"):'  (metoda z L4!)
#   3. Pod if: print(f"A: {uczen['imie']}")
# # oczekiwane:
# # A: Ania
# # A: Ala

# zad 6 (punkt 4): bonus dla wszystkich - petla + append w srodku.
# Dane startowe:
#   oceny = {"Ania": [5], "Bartek": [3], "Kasia": [6]}
# Kroki:
#   1. 'for imie in oceny:'   (same KLUCZE, jak w pkt 3.5!)
#   2. W srodku: oceny[imie].append(5)   (append w srodku, pkt 4!)
#   3. PO pętli wypisz: print(oceny)
# # oczekiwane: {'Ania': [5, 5], 'Bartek': [3, 5], 'Kasia': [6, 5]}

# ------------------------------------------------------------
# CO DALEJ - lekcja 11: funkcje def / return
# Do tej pory kazdy problem rozwiazywales "od zera" na górze pliku.
# Funkcja to nazwany kawalek kodu, ktory mozna WOLAC wiele razy:
#     def przywitaj(imie):
#         print(f"Czesc, {imie}!")
#     przywitaj("Ania")     # Czesc, Ania!
#     przywitaj("Bartek")   # Czesc, Bartek!
# Znasz ich juz tony: print(), len(), input(), .append(), range()...
# Czas napisac wlasna.
# ============================================================