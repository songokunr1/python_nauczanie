# ============================================================
# LEKCJA 7 - ROZWIAZANIA zadan (punkt 7 w lesson_07.py)
# Uruchom: venv\Scripts\python.exe lesson_07_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_07.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================

# --- zad 1: for po liscie ------------------------------------
print("--- zad 1 ---")
zwierzeta = ["kot", "pies", "chomik", "zolw", "papuga"]
for zwierze in zwierzeta:
    print(zwierze)
# kot / pies / chomik / zolw / papuga   (5 linii, zero kopiowania)

# --- zad 2: range(1, 6) --------------------------------------
print("--- zad 2 ---")
for liczba in range(1, 6):
    print(liczba)
# 1 2 3 4 5   ('stop' 6 jest POZA wynikiem)

# --- zad 3: suma w petli (akumulator) ------------------------
print("--- zad 3 ---")
liczby = [10, 20, 30, 40]
suma = 0                        # pudelko PRZED petla, nie w srodku!
for liczba in liczby:
    suma += liczba
print(suma)                     # 100

# --- zad 4: licznik + if w srodku petli ----------------------
print("--- zad 4 ---")
liczby = [10, 20, 30, 40]
ile = 0
for liczba in liczby:
    if liczba > 15:
        ile += 1
print(f"{ile} sa wieksze od 15")        # 3 sa wieksze od 15  (20, 30, 40)

# --- zad 5: while - odliczanie -------------------------------
print("--- zad 5 ---")
licznik = 3
while licznik > 0:
    print(licznik)
    licznik -= 1                # bez tego petla lecialaby w nieskonczonosc
print("start")
# 3 2 1 start

# --- zad 6: break przy pierwszym trafieniu -------------------
print("--- zad 6 ---")
produkty = ["chleb", "jajka", "mleko", "maslo"]
for produkt in produkty:
    if produkt == "mleko":
        print(f"Jest: {produkt}")
        break                   # konczymy petle - 'maslo' zostaje nietkniete

# --- zad 7: numer + .upper() + len ---------------------------
print("--- zad 7 ---")
zwierzeta = ["kot", "pies", "papuga"]
for i in range(len(zwierzeta)):         # range(3) -> 0, 1, 2
    zwierze = zwierzeta[i]
    print(f"{i + 1}. {zwierze.upper()} - dlugosc: {len(zwierze)}")
# 1. KOT - dlugosc: 3
# 2. PIES - dlugosc: 4
# 3. PAPUGA - dlugosc: 6

# --- zad 8 (bonus): tabliczka mnozenia dla 3 -----------------
print("--- zad 8 (bonus) ---")
for i in range(1, 11):
    print(f"3 x {i} = {3 * i}")
# 10 linii, ostatnia: 3 x 10 = 30

# CIEKAWOSTKA: ta sama petla w srodku drugiej petli = cala tabliczka.
# (punkt 6c w lekcji - petla w petli)
for a in range(1, 4):
    for b in range(1, 4):
        print(f"{a} x {b} = {a * b}")
