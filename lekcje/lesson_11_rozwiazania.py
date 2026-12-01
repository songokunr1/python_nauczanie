# ============================================================
# LEKCJA 11 - ROZWIAZANIA zadan (punkt 8 w lesson_11.py)
# Uruchom: venv\Scripts\python.exe lesson_11_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_11.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================

# --- zad 1: kwadrat - pierwszy return -------------------------
print("--- zad 1 ---")
def kwadrat(liczba):
    return liczba * liczba          # (można tez: liczba ** 2)
print(f"Kwadrat z 5: {kwadrat(5)}")
# Kwadrat z 5: 25

# --- zad 2: dwa parametry --------------------------------------
print("--- zad 2 ---")
def para(a, b):
    print(f"{a} i {b} tworza pare")
para("Ania", "Bartek")
para("kot", "pies")
para(1, 2)
# Ania i Bartek tworza pare
# kot i pies tworza pare
# 1 i 2 tworza pare

# --- zad 3: if/elif/else w srodku ------------------------------
print("--- zad 3 ---")
def ocena_na_stopnie(ocena):
    if ocena >= 5:
        return "bdb"
    elif ocena >= 3:
        return "dobr"
    else:
        return "do poprawki"
print(f"6 to: {ocena_na_stopnie(6)}")
print(f"2 to: {ocena_na_stopnie(2)}")
# 6 to: bdb
# 2 to: do poprawki

# --- zad 4 (BONUS): len() po slowniku z listami (L10) ----------
print("--- zad 4 ---")
oceny = {"Ania": [5, 4], "Bartek": [3], "Kasia": [5, 6, 5]}
def ile_ocen(uczniowie, imie):
    return len(uczniowie[imie])     # 1) slownik -> lista, 2) len()
print(f"Kasia ma {ile_ocen(oceny, 'Kasia')} ocen")
# Kasia ma 3 ocen