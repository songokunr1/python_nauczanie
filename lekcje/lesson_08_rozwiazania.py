# ============================================================
# LEKCJA 8 - ROZWIAZANIA zadan (punkt 6 w lesson_08.py)
# Uruchom: venv\Scripts\python.exe lesson_08_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_08.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================
import random

# --- zad 1: seed(42) + trzy losowania ------------------------
print("--- zad 1 ---")
random.seed(42)
for i in range(1, 4):
    los = random.randint(1, 10)
    print(f"Los {i}: {los}")
# Los 1: 2 / Los 2: 1 / Los 3: 5   (zawsze tak samo, bo seed=42)

# --- zad 2: zgadywanka bez input - strzaly z listy + break ---
print("--- zad 2 ---")
liczba = 42
strzaly = [10, 30, 42, 50]
prob = 0
for strzal in strzaly:
    prob += 1
    if strzal < liczba:
        print("za malo")
    elif strzal > liczba:
        print("za duzo")
    else:
        print(f"Zgadles po {prob} probach")
        break                       # '50' nigdy nie zostaje sprawdzone
# za malo / za malo / Zgadles po 3 probach

# --- zad 3: licznik + if + .strip().title() ------------------
print("--- zad 3 ---")
imiona = ["ania", "bartek", "kasia", "Wojtek"]
dlugie = 0
for imie in imiona:
    if len(imie.strip().title()) > 5:
        dlugie += 1
print(f"{dlugie} imiona maja wiecej niz 5 liter")
# 2 imiona maja wiecej niz 5 liter   (bartek=6, Wojtek=6)

# --- zad 4: kieszonkowe - while + licznik --------------------
print("--- zad 4 ---")
kieszonkowe = 100
tygodnie = 0
while kieszonkowe > 0:
    kieszonkowe -= 25           # bez tego petla lecialaby w nieskonczonosc
    tygodnie += 1
    # po koleji kieszonkowe: 75, 50, 25, 0
print(f"Starzylo na {tygodnie} tygodni")
# Starzylo na 4 tygodni   (przy 0 warunek 'kieszonkowe > 0' to juz False)
