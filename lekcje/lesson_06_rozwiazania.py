# ============================================================
# LEKCJA 6 - ROZWIAZANIA zadan (punkt 8 w lesson_06.py)
# Uruchom: venv\Scripts\python.exe lesson_06_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_06.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================

# --- zad 1: indeks dodatni i ujemny --------------------------
print("--- zad 1 ---")
miasta = ["Kraków", "Warszawa", "Gdańsk"]
print(miasta[0])                # Kraków    (pierwszy od przodu)
print(miasta[-1])               # Gdańsk    (ostatni od konca)
print(miasta[-3])               # Kraków    (pierwszy policzony od konca)
print(miasta[2])                # Gdańsk    (ostatni = len - 1 = 2)

# --- zad 2: ostatni bez znajomosci dlugosci ------------------
print("--- zad 2 ---")
liczby = [10, 20, 30, 40, 50]
print(liczby[-1])               # 50   (indeks ujemny = bez liczenia)
print(liczby[-2])               # 40
# da sie tez bez ujemnego indeksu: liczby[len(liczby) - 1]  ->  50

# --- zad 3: string po indeksach ------------------------------
print("--- zad 3 ---")
slowo = "programowanie"
print(slowo[0])                 # p
print(slowo[-1])                # e
print(len(slowo))               # 13  (spacje by sie tez liczyla, tu ich nie ma)

# --- zad 4: podmiana elementu po indeksie --------------------
print("--- zad 4 ---")
zakupy = ["chleb", "mleko", "jajka"]
zakupy[1] = "maslo"             # nadpisujemy JEDEN element
print(zakupy)                   # ['chleb', 'maslo', 'jajka']

# --- zad 5: dwa kawalki z listy ------------------------------
print("--- zad 5 ---")
liczby = [1, 2, 3, 4, 5]
print(liczby[0:3])              # [1, 2, 3]   (indeksy 0, 1, 2)
print(liczby[3:5])              # [4, 5]      (indeksy 3, 4 - 'stop' 5 jest poza)
# rowowaznie:  liczby[:3]  oraz  liczby[-2:]

# --- zad 6: krok i odwracanie --------------------------------
print("--- zad 6 ---")
litery = ["a", "b", "c", "d", "e", "f"]
print(litery[::2])              # ['a', 'c', 'e']         (co drugi, krok 2)
print(litery[::-1])             # ['f', 'e', 'd', 'c', 'b', 'a']   (krok -1)

# --- zad 7: split -> srodkowe slowo -> join ------------------
print("--- zad 7 ---")
zdanie = "ala ma kot"
slowa = zdanie.split()          # ['ala', 'ma', 'kot']    (string -> lista)
print(slowa[1])                 # ma
print("-".join(slowa))          # ala-ma-kot              (lista -> string)

# --- zad 8 (bonus): palindrom --------------------------------
print("--- zad 8 (bonus) ---")
slowo = "kajak"
if slowo[::-1] == slowo:        # odwrocone stringi porownujemy jak zawsze w l.3
    print(f"{slowo} to palindrom")
else:
    print(f"{slowo} to NIE jest palindrom")

# CIEKAWOSTKA: slicing NIGDY nie bladuje - bierze tyle, ile realnie jest.
# Indeks poza zakresem (slowo[99]) to juz IndexError.
print(liczby[0:99])             # [1, 2, 3, 4, 5]
print(liczby[10:])              # []
