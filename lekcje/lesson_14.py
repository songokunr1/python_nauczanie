# ============================================================
# LEKCJA 14 - try/except: blad to nie koniec programu
# (nowe: try, except, as, else)
#
# Do teraz blad zatrzymyal program. Python pisal swoj komunikat
# (traceback) i nic wiecej sie nie wykonalo.
#
# Dane z pliku (L13) sa czesto brudne: ktos wpisal 'cztery' zamiast 4,
# ktos nie dopisal oceny. To normalne.
# try/except mowi Pythonowi: 'sprobuj, a jak nie wyjdzie, zrob plan B'.
# Program wtedy zyje dalej i mowi, co nie wyszlo.
# ============================================================

# ------------------------------------------------------------
# 0. Pliki do lekcji tworzy helper (jak 'import random' z L8)
#    Najwazniejszy dzisiaj: 'dane/oceny_uszkodzone.txt'.
#    Dwa wiersze sa w nim brudne:
#      Bartek,3,cztery   (slowo zamiast liczby)
#      Marek             (wiersz bez ocen)
# ------------------------------------------------------------

import os                                # 'os' z L13
import lesson_14_utils

utworzone = lesson_14_utils.przygotuj_dane()
print("===== 0. pliki gotowe =====")
for sciezka in utworzone:
    print("  utworzono:", sciezka)

# ------------------------------------------------------------
# 1. Blad to instrukcja - traceback czyta sie OD SPODU
#    Ostatnia linia mówi: NAZWA bledu + co nie wyszlo.
#    Dopiero wyzej jest numer linii, gdzie szukac.
#
#    Przyklad:
#      Traceback (most recent call last):
#        File "lesson_14.py", line 42, in <module>
#      ValueError: invalid literal for int() with base 10: 'cztery'
#                        ^^^^^^^^^^^                  ^^^^^^^^^^^
#                        nazwa bledu                  co nie wyszlo
# ------------------------------------------------------------
print("===== 1. nazwy bledow, ktore juz znasz =====")

print("NameError         - zmienna nie istnieje        (L11)")
print("TypeError         - tekst liczony z liczba      (L2)")
print("IndexError        - indeks spoza listy          (L6)")
print("KeyError          - brak klucza w slowniku      (L9)")
print("ZeroDivisionError - dzielenie przez zero        (L12)")
print("ValueError        - tekst nie da sie na liczbe  (L13)")
print("FileNotFoundError - brak pliku                  (L13)")

# Tej nazwy z ostatniej linii szuka nasze 'except'.

# ------------------------------------------------------------
# 2. try / except - proba i plan B
#      try:                  <- tu cos MOZE nie wyjsc
#          ryzykowne_linie
#      except ValueError:    <- jesli ten blad, zrob to
#          plan_b
#    Wciecie jak pod 'if' (L3) i pod 'with' (L13).
# ------------------------------------------------------------
print("===== 2. try / except =====")

try:
    wiek = int("cztery")              # to moze nie wyjsc
    print("Wiek:", wiek)              # tej linii juz nie widac
except ValueError:                    # stal sie ValueError -> plan B
    print("To nie jest liczba")

print("Program zyje dalej")

# jak w 'try' nie ma bledu, 'except' sie w ogole nie wykona:
try:
    wiek = int("25")
    print("Wiek:", wiek)
except ValueError:
    print("To nie jest liczba")

print("Znow dalej")

# W 'try' wykona sie tyle linii, ile sie da. Po bledzie skok jest
# do 'except', nigdy do srodka 'try':
try:
    print("linia 1 - wykona sie")
    liczba = int("abc")
    print("linia 3 - nigdy sie nie wykona")
except ValueError:
    print("plan B")

# Uwaga: po bloku nie uzywaj zmiennej z 'try', bo przy bledzie
# ona nie powstala (bylby NameError).

# ------------------------------------------------------------
# 3. Ktory blad lapac?
#    'except' reaguje tylko na blad o swojej nazwie.
# ------------------------------------------------------------
print("===== 3. nazwa bledu musi sie zgadzac =====")

# to by nie pomoglo - zabezpieczenie na zly blad:
# try:
#     int("abc")
# except KeyError:
#     print("to nie zadziala")
# blad: ValueError - 'except KeyError' go nie lapie

# dwa 'except' pod jednym 'try' - plan B i plan C:
for wpis in ["12", "abc", "0"]:
    try:
        liczba = int(wpis)                        # tu grozi ValueError
        print(f"100 / {liczba} = {100 / liczba}") # tu ZeroDivisionError
    except ValueError:
        print(f"'{wpis}' - nie da sie na liczbe")
    except ZeroDivisionError:
        print("'0' - nie dzielimy przez zero")
# 100 / 12 = 8.333333333333334
# 'abc' - nie da sie na liczbe
# '0' - nie dzielimy przez zero

# 'as' = pokaz, co dokladnie powiedzial Python:
try:
    int("3.2")
except ValueError as blad:
    print("Python powiedzial:", blad)

# Nie pisz 'except:' bez nazwy - to lapi wszystko, nawet Twoje literowki.
# Program wtedy 'dziala', a Ty nie wiesz, co sie zepsulo.

# ------------------------------------------------------------
# 4. else = plan na sukces
#    'else' po try/except wykona sie tylko, gdy nie bylo bledu.
# ------------------------------------------------------------
print("===== 4. else =====")

def opis_prob(tekst):
    try:
        liczba = int(tekst)
    except ValueError:
        print(f"'{tekst}' - nie liczba")
    else:
        print(f"'{tekst}' -> {liczba}, po x2 = {liczba * 2}")

opis_prob("7")        # nie bylo bledu -> idziemy do 'else'
opis_prob("siedem")   # jest blad -> idziemy do 'except'

# To 'else' to co innego niz 'else' przy 'if' (L3). Tu znaczy:
# 'udalo sie, licz dalej'.
# Istnieje jeszcze 'finally' = 'zawsze', ale przy plikach robi to 'with' (L13).

# ------------------------------------------------------------
# 5. 'if' czy try/except?
#    Da sie sprawdzic warunkiem -> uzyj 'if'.
#    Nie da sie (decyduje tresc danych) -> uzyj try/except.
# ------------------------------------------------------------
print("===== 5. kiedy 'if', a kiedy try/except =====")

def podziel(a, b):
    if b == 0:                        # da sie sprawdzyc -> 'if' (L12)
        return "BLAD: dzielenie przez 0"
    return a / b

def na_liczbe(tekst):
    try:                              # 'czy to liczba' - nie da sie latwo 'if'
        return int(tekst)
    except ValueError:
        return None                   # 'nic nie zwracam' (None z L11)

print(podziel(10, 4))      # 2.5
print(podziel(10, 0))      # BLAD: dzielenie przez 0
print(na_liczbe("8"))      # 8
print(na_liczbe("osiem"))  # None

# try/except rezerwujemy dla rzeczy, ktorych nie da sie przewidziec:
# plik moze nie istniec, wpis moze byc 'cztery'.

# ------------------------------------------------------------
# 6. Ochrona bez try: 'in' i .get() (L3 + L9)
# ------------------------------------------------------------
print("===== 6. ochrona bez try =====")

ceny = {"chleb": 5, "mleko": 4}
for produkt in ["chleb", "ser"]:
    if produkt in ceny:                    # czy znam klucz?
        print(f"{produkt}: {ceny[produkt]} zl")
    else:
        print(f"{produkt} - nie znam ceny")

print(ceny.get("ser", 0))   # .get z L9: 'daj 0, jesli nie ma klucza'
# chleb: 5 zl
# ser - nie znam ceny
# 0

# ------------------------------------------------------------
# 7. WZORZEC: przetworz tyle, ile sie da
#    Czytasz liste, kazdy wpis probujesz, zly wpis pomijasz,
#    na koncu mowisz, co policzyles.
# ------------------------------------------------------------
print("===== 7. wzorzec: nie wywracaj programu =====")

brudne_wpisy = ["5", "10", "trzecia", "0", "3.5", ""]

suma = 0
for wpis in brudne_wpisy:
    liczba = na_liczbe(wpis)          # funkcja z pkt 5 - ona nie wybuch
    if liczba is None:                # 'None' = brak wyniku (L11)
        print("  pomijam:", wpis)
        continue                      # continue z L7 - nastepny wpis
    suma += liczba                    # akumulator z L7

print("Suma tego, co sie dalo:", suma)
#   pomijam: trzecia
#   pomijam: 3.5
#   pomijam:
# Suma tego, co sie dalo: 15      (5 + 10 + 0)

# Program nie padl na 'trzecia' - policzyl reszte i powiedzial, co odpadlo.

# ------------------------------------------------------------
# 8. PROJEKT (start na zajeciach): dziennik z pliku
#    Plik (L13) + slownik z listami (L10) + funkcje (L11) + try/except.
# ------------------------------------------------------------
print("===== 8. projekt: dziennik, ktory nie wybuchnie =====")

def wczytaj_dziennik(sciezka):
    """Zwraca dwie rzeczy naraz: (dziennik, problemy).
       dziennik - slownik {imie: [oceny]} (L10)
       problemy - lista opisow brudnych wierszy"""
    dziennik = {}
    problemy = []
    try:                                          # pliku moze nie byc
        with open(sciezka, "r", encoding="utf-8") as plik:
            for linia in plik:                    # L13
                czesci = linia.strip().split(",")
                if len(czesci) < 2:               # wiersz 'Marek' - zero ocen
                    problemy.append("za malo danych: " + linia.strip())
                    continue                        # L7: nastepny wiersz
                imie = czesci[0]
                oceny = []
                for tekst in czesci[1:]:          # slicing z L6
                    try:                          # jeden zly wpis nie psuje wiersza
                        oceny.append(int(tekst))
                    except ValueError:
                        problemy.append(f"nie liczba: '{tekst}' w '{linia.strip()}'")
                dziennik[imie] = oceny            # L10: slownik z listami
    except FileNotFoundError:
        print(f"Nie ma pliku '{sciezka}' - startuje z pustym dziennikiem")
    return dziennik, problemy                     # dwie rzeczy naraz

# 'return a, b' zwraca dwie rzeczy. Bierzesz je tak (rozpakowanie z L12):
#   dziennik, problemy = wczytaj_dziennik(...)

czysty, problemy = wczytaj_dziennik("dane/oceny.txt")
print(czysty)
print("Problemow:", len(problemy))
# {'Ania': [5, 5], 'Bartek': [3, 4, 4], 'Kasia': [6, 5, 4, 5]}
# Problemow: 0

uszkodzony, problemy = wczytaj_dziennik("dane/oceny_uszkodzone.txt")
print(uszkodzony)
for opis in problemy:
    print("  -", opis)
# {'Ania': [5, 5], 'Bartek': [3], 'Kasia': [6, 5]}
#   - nie liczba: 'cztery' w 'Bartek,3,cztery'
#   - za malo danych: Marek

# Bartek zostal z ocena 3 (ocalilismy, co sie dalo).
# 'Marek' odpada - z braku ocen nie da sie liczyc sredniej.

pusty, problemy = wczytaj_dziennik(lesson_14_utils.BRAK)
print(pusty)
# Nie ma pliku 'dane/tego_nie_ma.txt' - startuje z pustym dziennikiem
# {}

# CO DALEJ - lekcja 15: zapis do plikow na powaznie
# W L13 pokazalismy 'w' i 'a' tylko krotko. Czas, zeby program
# pamietal dane miedzy uruchomieniami: notatnik, lista zakupow,
# ranking punktow z gry (L8). Potem dojdzie 'json' - zapisywanie
# do pliku calych slownikow z listami (dokladnie naszego dziennika).

# ------------------------------------------------------------
# ZADANIE DOMOWE - projekt DZIENNIK KLASY
#   Plik do uzupelnienia: projekt_dziennik.py (funkcje z 'TODO')
#   Uruchom: venv\Scripts\python.exe projekt_dziennik.py
#   Nie otwieraj projekt_dziennik_rozwiazanie.py, az probujesz sam!
# ------------------------------------------------------------

# zad 1 (z L12): uzupelnij srednia(lista_ocen).
# Kroki:
#   1. suma = 0
#   2. 'for ocena in lista_ocen:' suma += ocena
#   3. return suma / len(lista_ocen)
# # oczekiwane (fragment raportu):
# # Ania: 5.00
# # Bartek: 3.00
# # Kasia: 5.50

# zad 2 (akumulator + len): uzupelnij ile_ocen(dziennik).
# Kroki:
#   1. suma = 0
#   2. 'for imie, oceny in dziennik.items():' suma += len(oceny)
#   3. return suma
# # oczekiwane: Wszystkich ocen: 5

# zad 3 (BONUS, pkt 8): wypisz, co odpadlo przy czytaniu pliku.
# Kroki:
#   1. print(f"Problemow: {len(problemy)}")
#   2. 'for opis in problemy:' wypisz "  -" i opis
# # oczekiwane:
# # Problemow: 2
# #   - nie liczba: 'cztery' w 'Bartek,3,cztery'
# #   - za malo danych: Marek

# zad 4 (BONUS, jak w L12): uzupelnij najlepszy(dziennik).
# Kroki:
#   1. rekord_imie = "" i rekord_srednia = 0
#   2. 'for imie, oceny in dziennik.items():'
#   3. 'if srednia(oceny) >= rekord_srednia:' zapamietaj imie i srednia
#   4. return rekord_imie
# # oczekiwane: Najlepszy: Kasia

# zad 5 (BONUS): w projekt_dziennik.py zamien SCIEZKA na lesson_14_utils.BRAK
#   i uruchom program.
# # oczekiwane: komunikat 'Nie ma pliku ...', raport bez uczniow,
# # Wszystkich ocen: 0 - i ZADEN traceback. To wlasnie robota try/except.


