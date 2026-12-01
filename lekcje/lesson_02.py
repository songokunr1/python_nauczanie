# ============================================================
# LEKCJA 2 - utrwalamy to, co bylo w lekcji 1
# (stringi, liczby, bool, porownania) + odrobine input()
# ============================================================

# ------------------------------------------------------------
# 1. POWTORKA TYPOW (co bylo w lekcji 1)
# ------------------------------------------------------------
# string - napis / slowo / zdanie  (str)
imie = "Ania"
wiek_napis = "25"      # uwaga! to jest TEKST, nie liczba

# liczby - int (pelne) i float (z przecinka)
wiek = 25              # int
wzrost = 1.72          # float
wynik = int(wiek_napis) + wiek
wynik = wiek_napis + str(wiek)

print(wynik, " wyniki ")

# bool - True / False
czy_pelnoletnia = True
czy_dorosla = True

print("===== 1. powtorka typow =====")
print(imie)            # Ania
print(wiek)            # 25
print(wzrost)          # 1.72
print(czy_pelnoletnia) # True

# ------------------------------------------------------------
# 2. OPERACJE POROWNANIA (==  >  <  i operator 'in')
#    porownanie zwraca True lub False (czyli bool!)
# ------------------------------------------------------------
print("===== 2. porownania =====")
print(wiek == 25)      # True  (czy wiek ROWNY jest 25)
print(wiek == 26)      # False
print(wiek > 20)       # True  (wiek wiekszy od 20)
print(wiek < 20)       # False

# operator 'in' - czy cos jest wewnatrz napisu
zdanie = "ala ma kota"
print("kota" in zdanie)   # True  - 'kota' jest w zdaniu
print("pies" in zdanie)   # False - 'pies' nie jest w zdaniu

# porownujemy dwa napisy
print(imie == "Ania")     # True
print(imie == "ania")     # False  - wielka litera A != mala a

# ------------------------------------------------------------
# 3. TRZYMANIE I LACZENIE RZECZY (zmienna + operator '+')
#    UWAGA: '+' dziala inaczej dla napisow niz dla liczb!
# ------------------------------------------------------------
print("===== 3. laczymy =====")

# dla liczb '+' = dodawanie
a = 10
b = 5
print(a + b)             # 15  (dodajemy liczby)

# + - / *
# // -> reszta z dzielenia 3 // 2 = 1   =>  3 / 5 = 1.5 =>  0 1 2 3 4 
# 
# ** -> potega


# dla napisow '+' = klejenie (scalenie) napisow
imie2 = "M"
nazwisko2 = "asia"
dodatkowe_slow = " plus "
print(imie2 + " " + nazwisko2)  # "M asia"  (sklejamy napisy)
print(imie2 + " plus " + nazwisko2)
print(imie2 + dodatkowe_slow + nazwisko2)

# nadpisujemy zmienna (nadajemy jej nowa wartosc)
wiek = 26                # wiek byl 25, teraz jest 26
print(wiek)              # 26

# ------------------------------------------------------------
# 4. PIERWSZA INTERAKCJA - input()
#    input() pyta uzytkownika i zwraca TEKST (string!)
#    to jest jedyne nowe slowko w tej lekcji
# ------------------------------------------------------------
print("===== 4. input - twoja kolej =====")

# pytasz i trzymasz odpowiedz w zmiennej
twoje_imie = "temp"
# twoje_imie = input("Jak masz na imie? ")

print("Cześć, " + twoje_imie + "!")

# input zwraca string, wiec "10" to tekst, nie liczba
# zaden zaskoczenia: '25' == '25' porownuje TEKSTY
twój_wpis = '1'
# twój_wpis = input("Podaj dowolna liczbe: ")

print("Wpisales tekst:", twój_wpis)
print(twój_wpis)
print(10)

print("10" == twój_wpis, "sprawdzenie rownosci!")
print(10 == int(twój_wpis), "sprawdzenie rownosci!")




# ------------------------------------------------------------
# 5. MINI-ZADANIA (rozwiązujesz sama)
#    odkomentuj linijki (usun #) i sprawdź co wyswietla
# ------------------------------------------------------------
# zad 1: stwórz zmienna miasto = "Kraków" i wypisz ją printem
# zad 2: wypisz czy 7 == 7 (prawda czy fałsz?)
# zad 3: wypisz czy 'k' jest w napisie "kot"  (operator in)
# zad 4: zapytaj inputem jak masz na imie i powiedz "Witaj ..."


# ----------------------------------------------------------------

# 6 f-string
twoje_imie = "Marcin"
# print("Cześć, " + twoje_imie + "!")
print("Cześć, " + twoje_imie + "!")
print(f"Cześć, {twoje_imie}!")

# 7. F-STRING - ZADANIA
# stwórz zmienne i wypisz wynik jednym f-stringiem:

# zad 1. wypisz imie i nazwisko w jednym f-stringu
imie = "Ania"
nazwisko = "Kowalska"

# zad 2. wypisz rownanie dodawania zmiennych int w f-stringu
a = 5
b = 10

# zad 3. wypisz zdanie z wiekiem Macieja i jego wiekiem za 1 rok i za 5 lat jednym f-stringu
wiek = 26



