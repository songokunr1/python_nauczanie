# ============================================================
# LEKCJA 4 - ROZWIAZANIA zadan (punkt 8 w lesson_04.py)
# Uruchom: python lesson_04_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# ============================================================

# --- zad 1: .upper() / .lower() -------------------------------
print("--- zad 1 ---")
slowo = "python"
print(slowo.upper())      # PYTHON
print(slowo.lower())      # python

# --- zad 2: .strip() ------------------------------------------
print("--- zad 2 ---")
tekst = "   hello world   "
print(tekst.strip())      # hello world  (spacja w srodku zostala)

# --- zad 3: .replace() ----------------------------------------
print("--- zad 3 ---")
imie = "katarzyna"
print(imie.replace("a", "o"))   # kotorzyno

# --- zad 4: .count() ------------------------------------------
print("--- zad 4 ---")
zdanie = "ala ma kota"
print(zdanie.count("a"))        # 4

# --- zad 5: startswith + endswith + and -----------------------
print("--- zad 5 ---")
slowo = "kot"
if slowo.startswith("k") and slowo.endswith("t"):
    print("Dobrze!")
else:
    print("Zle")

# --- zad 6: len() ---------------------------------------------
print("--- zad 6 ---")
slowo = "programowanie"
print(len(slowo))         # 13

# --- zad 7: strip + lower + if --------------------------------
print("--- zad 7 ---")
wpis = "  ANIA  "
czysty = wpis.strip().lower()   # najpierw strip, potem lower
print(czysty)                   # ania
if czysty == "ania":
    print("Czesc Ania!")
else:
    print("Nie znam")

# --- zad 8 (bonus): napraw haslo ------------------------------
print("--- zad 8 (bonus) ---")
haslo = "  Ala123  "
czyste = haslo.strip().lower()  # "ala123"
if len(czyste) == 6 and czyste.startswith("ala"):
    print("Haslo OK")
else:
    print("Haslo zle")

# CIEKAWOSTKA: originalna zmienna sie nie zmienia - metody zwracaja NOWY string
print(f"Original nadal: '{haslo}'")