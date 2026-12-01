# ============================================================
# LEKCJA 13 - ROZWIAZANIA zadan (punkt 8 w lesson_13.py)
# Uruchom: venv\Scripts\python.exe lesson_13_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane sa te same co w lesson_13.py, wiec wyniki ponizej ida 1:1
# z '# oczekiwane:' z lekcji.
# ============================================================

import lesson_13_utils

lesson_13_utils.przygotuj_dane()

# --- zad 1: wszystkie notatki ---------------------------------
print("--- zad 1 ---")
with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        print(linia.strip())          # strip() zdejmuje '\n' (L4)
# Kupic mleko i chleb
# Odpisac na maila do pana Marka
# Przeczytac rozdzial 3
# Kupic baterie do pilota
# Zadzwonic do babci

# --- zad 2: tylko notatki z 'Kupic' ---------------------------
print("--- zad 2 ---")
with open("dane/notatki.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        if "Kupic" in linia:          # 'in' z L1 - czy tekst zawiera slowo
            print(linia.strip())
# Kupic mleko i chleb
# Kupic baterie do pilota

# --- zad 3: produkty drozsze niz 6 zl --------------------------
print("--- zad 3 ---")
with open("dane/produkty.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czesci = linia.strip().split(",")   # 'chleb,5' -> ['chleb', '5']
        cena = int(czesci[1])               # '5' -> 5 (L2)
        if cena > 6:
            print(f"{czesci[0]} kosztuje {cena} zl")
# jajka kosztuje 7 zl
# ser kosztuje 12 zl
# (chleb 5, mleko 4 i woda 4 sa tansze, wiec odpada)

# --- zad 4 (BONUS): suma wszystkich cen ------------------------
print("--- zad 4 ---")
suma = 0                                       # akumulator PRZED petla (L7)
with open("dane/produkty.txt", "r", encoding="utf-8") as plik:
    for linia in plik:
        czesci = linia.strip().split(",")
        suma += int(czesci[1])
print(f"Suma: {suma} zl")                      # 5 + 4 + 7 + 12 + 4
# Suma: 32 zl
