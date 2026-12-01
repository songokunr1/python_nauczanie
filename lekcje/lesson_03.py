# ============================================================
# LEKCJA 3 - warunki: if / elif / else + operatory logiczne
# (nowa struktura: Python decyduje, co wykonac)
# ============================================================

# ------------------------------------------------------------
# 1. if / else - pierwsze warunek
#    if  -> "jesli warunek jest True, wykonaj blok pod if"
#    else -> "w przeciwnym razie wykonaj blok pod else"
# ------------------------------------------------------------

print("===== 1. if / else =====")

wiek = 20

if wiek >= 18:
    print(f"Wiek: {wiek} -> Pelnoletni")
else: # w przeciwnym wypadku, jezeli if nie jest spełniony
    print(f"Wiek: {wiek} -> Nipelnoletni")

# spróbuj zmienic wiek na 15 i uruchom ponownie
wiek = 15

if wiek >= 18:
    stypendiu = 0
    print(f"Wiek: {wiek} -> Pelnoletni ")
else: # if wiek < 18:
    stypendiu = 2000
    print(f"Wiek: {wiek} -> Nipelnoletni")
print('test')
# porownanie rownosci jako warunek

# ------------------------------------------------------------
# 2. elif - wiele warunków (else if = inaczej, jesli...)
#    Python sprawdza od gory; pierwszy True wykonuje i konczy
# ------------------------------------------------------------

print("===== 2. elif =====")

ocena = 4

if ocena == 5:
    print("bardzo dobry")
elif ocena == 4:
    print("dobry")
elif ocena == 3:
    print("dostateczny")
elif ocena == 2:
    print("dopuszczajacy")
else:
    print("niezadowalajacy")

# zmien ocene na 2 i sprawdz
print('----------zmieniona ocena-----------')
ocena = 2
if ocena == 5:
    print("celujacy")
elif ocena == 4:
    print("dobry")
elif ocena == 3:
    print("dostateczny")
elif ocena == 2:
    print("dopuszczajacy")
else:
    print("niezadowalajacy")

# ------------------------------------------------------------
# 3. Operator logiczne - and / or / not
# ------------------------------------------------------------
print("===== 3. and / or / not =====")

# and  -> oba warunki musza byc True
wiek = 25
ma_bilet = True 

if wiek >= 18 and ma_bilet: # ma_bilet is True | not ma_bilet
    print("Moze wejsc do klubu")
else:
    print("Nie moze wejsc")

# or   -> wystarczy zeby jeden warunek byl True
wiek = 15
ma_bilet = True
towarzysz_pelnoletni = True

if wiek >= 18 or towarzysz_pelnoletni: # or -> albo po lewej stronie wyrazenie logiczne powinno byc prawda albo po drugiej.
    print("Moze wejsc")
else:
    print("Nie moze wejsc")

# not  -> odwraca wartosc (True -> False, False -> True)

# ------------------------------------------------------------
# 4. Praktyczne przykłady
# ------------------------------------------------------------
print("===== 4. przyklady =====")

# --- 4a. Ocena szkolna na podstawie punktow ---
print("--- 4a. ocena szkolna ---")
punkty = 72 # int -> 72

if punkty >= 90: # if 72 >= 90: 
    ocena_napis = "celujacy (5)" # ominie 103 linijke
elif punkty >= 75: # elif 72 >= 75:
    ocena_napis = "dobry (4)"  # ominie 105 linijke
elif punkty >= 60: # elif 60 >= 75:
    ocena_napis = "poprawny (3)" # wykona 107 czyli przypisze wartosc do zmiennej `ocena_napis` string wartosci "poprawny (3)" -> to program pójdzie do linijki 112 
elif punkty >= 50: # przez to ze ze jeden z warunkow powyższych został wykonany ta linijka juz się nie wykona
    ocena_napis = "dostateczny (2)"  # przez to ze ze jeden z warunkow powyższych został wykonany ta linijka juz się nie wykona
else:  # przez to ze ze jeden z warunkow powyższych został wykonany ta linijka juz się nie wykona
    ocena_napis = "niezadowalajacy (1)"  # przez to ze ze jeden z warunkow powyższych został wykonany ta linijka juz się nie wykona

print(f"Punkty: {punkty} -> {ocena_napis}") # "Punkty: 72 -> poprawny (3)"

# --- 4b. Czy liczba jest dodatnia, ujemna czy zero ---
print("--- 4b. znak liczby ---")
liczba = -7

if liczba > 0:
    print(f"{liczba} jest dodatnia")
elif liczba < 0:
    print(f"{liczba} jest ujemna")
else:
    print(f"{liczba} to zero")

# --- 4c. input() + if/elif/else ---
print("--- 4c. input + warunek ---")

# wiek_urodzony = input("Podaj rok urodzenia: ")

# ------------------------------------------------------------
# 5. NOWY OPERATOR: % (modulo) - reszta z dzielenia
#    7 % 2  ->  1  (bo 7 = 3 * 2 + 1)
#    8 % 2  ->  0  (bo 8 = 4 * 2 + 0)
#    do czego sluzy? np. sprawdzanie parzystosci
# ------------------------------------------------------------
print("===== 5. modulo - reszta z dzielenia (%) =====")

liczba = 7
if liczba % 2 == 0: # if 1 == 0
    print(f"{liczba} jest parzysta")
else:
    print(f"{liczba} jest nieparzysta")

liczba = 8
if liczba % 2 == 0: # 8%2=0 
    print(f"{liczba} jest parzysta")
else:
    print(f"{liczba} jest nieparzysta")

# rok przestepny: rok % 4 == 0 i rok % 100 != 0
rok = 2024
if rok % 4 == 0 and rok % 100 != 0: #  0 == 0 -> True and 24 != 0 => True
    print(f"{rok} jest rokiem przestepnym") #to wykonamy
else: # tej nie wykonamy
    print(f"{rok} nie jest rokiem przestepnym")

# ------------------------------------------------------------
# 6. MINI-ZADANIA (odkomentuj i sprawdz)
# ------------------------------------------------------------
print("===== 6. zadania =====")

# zad 1: wypisz czy liczba 13 jest parzysta (uzywaj % )
# liczba = 13
# if ...

# zad 2: ocena na podstawie punktow
#        0-49 -> "niezadowalajacy"
#        50-59 -> "dostateczny"
#        60-74 -> "poprawny"
#        75-89 -> "dobry"
#        90-100 -> "celujacy"
# punkty = 72

# zad 3: zapytaj inputem o rok urodzenia,
#        policz wiek (2026 - rok), wypisz f-stringiem
#        "Masz X lat"
# rok_urodzenia = input("Podaj rok urodzenia: ")
# wiek = 2026 - int(rok_urodzenia)

# zad 4: zapytaj inputem o liczbe, wypisz:
#        "liczba dodatnia" / "ujemna" / "to zero"
#        oraz "parzysta" / "nieparzysta"
#        uzyj if/elif/else + modulo

# ------------------------------------------------------------
