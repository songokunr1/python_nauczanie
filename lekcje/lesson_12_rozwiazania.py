# ============================================================
# LEKCJA 12 - ROZWIAZANIA zadan (punkt 7 w lesson_12.py)
# Uruchom: venv\Scripts\python.exe lesson_12_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_12.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================

# --- zad 1: domyslny parametr ----------------------------------
print("--- zad 1 ---")
def powiedz_czesc(imie, powitanie="Czesc"):
    return f"{powitanie}, {imie}!"
print(powiedz_czesc("Ania"))           # drugi argument pominiety
print(powiedz_czesc("Bartek", "Hej"))  # pokazywany wlasny
# Czesc, Ania!
# Hej, Bartek!

# --- zad 2: do emerytury ----------------------------------------
print("--- zad 2 ---")
def do_emerytury(wiek):
    if wiek >= 65:
        return "emerytura!"
    else:
        return f"jeszcze {65 - wiek} lat"
print(f"40 lat: {do_emerytury(40)}")
print(f"70 lat: {do_emerytury(70)}")
# 40 lat: jeszcze 25 lat
# 70 lat: emerytura!

# --- zad 3: ile wszystkich ocen ----------------------------------
print("--- zad 3 ---")
oceny = {"Ania": [5, 4], "Bartek": [3, 3], "Kasia": [4, 5, 5]}
def ile_ocen(uczniowie):
    suma = 0
    for imie, lista in uczniowie.items():
        suma += len(lista)
    return suma
print(f"Wszystkich ocen: {ile_ocen(oceny)}")
# Wszystkich ocen: 7   (Ania 2 + Bartek 2 + Kasia 3)

# --- zad 4 (BONUS): licznik ---------------------------------------
print("--- zad 4 ---")
liczby = [1, 3, 3, 7, 3, 9]
def licznik(lista, szukana):
    ile = 0
    for x in lista:
        if x == szukana:
            ile += 1
    return ile
print(f"Trójki sa: {licznik(liczby, 3)}")
# Trójki sa: 3