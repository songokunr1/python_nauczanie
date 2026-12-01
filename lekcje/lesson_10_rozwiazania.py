# ============================================================
# LEKCJA 10 - ROZWIAZANIA zadan (punkt 7 w lesson_10.py)
# Uruchom: venv\Scripts\python.exe lesson_10_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_10.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================

# --- zad 1: ksiazka telefoniczna - lista slownikow -----------
print("--- zad 1 ---")
telefony = [{"imie": "Ania", "numer": "111-222-333"},
            {"imie": "Bartek", "numer": "601-234-567"},
            {"imie": "Kasia", "numer": "987-654-321"}]
for osoba in telefony:
    print(f"{osoba['imie']}: {osoba['numer']}")
# Ania: 111-222-333
# Bartek: 601-234-567
# Kasia: 987-654-321

# --- zad 2: ile lat ma cala klasa ----------------------------
print("--- zad 2 ---")
klasa = [{"imie": "Ania", "wiek": 25},
         {"imie": "Bartek", "wiek": 30},
         {"imie": "Kasia", "wiek": 20}]
suma = 0
for uczen in klasa:
    suma += uczen["wiek"]           # 25, potem 25+30=55, potem 55+20=75
print(f"Razem lat: {suma}")
# Razem lat: 75

# --- zad 3: najstarszy uczen - rekord -------------------------
print("--- zad 3 ---")
naj_imie = ""
naj_wiek = 0
for uczen in klasa:
    if uczen["wiek"] > naj_wiek:
        naj_wiek = uczen["wiek"]
        naj_imie = uczen["imie"]
print(f"Najstarszy: {naj_imie} ({naj_wiek} lat)")
# Najstarszy: Bartek (30 lat)
# (Ania 25 > 0 -> rekord; Bartek 30 > 25 -> rekord; Kasia 20 > 30? Nie)

# --- zad 4 (BONUS): kto ma piatke -----------------------------
print("--- zad 4 ---")
oceny = {"Ania": [5, 4], "Bartek": [3, 3], "Kasia": [4, 5]}
for imie, lista in oceny.items():
    if 5 in lista:                  # 'in' z L5 - czy 5 jest na liscie?
        print(f"{imie} ma piatke")
# Ania ma piatke
# Kasia ma piatke

# --- zad 5: imiona zaczynajace sie od A (L4 + pkt 2.5) ----------
print("--- zad 5 ---")
klasa = [{"imie": "Ania", "wiek": 25},
         {"imie": "Bartek", "wiek": 30},
         {"imie": "Kasia", "wiek": 20},
         {"imie": "Ala", "wiek": 22}]
for uczen in klasa:
    if uczen["imie"].startswith("A"):      # metoda z L4 na kluczu z L10
        print(f"A: {uczen['imie']}")
# A: Ania
# A: Ala

# --- zad 6: bonus dla wszystkich (pkt 4) ------------------------
print("--- zad 6 ---")
oceny = {"Ania": [5], "Bartek": [3], "Kasia": [6]}
for imie in oceny:                    # 'for imie in slownik' = klucze
    oceny[imie].append(5)             # append W SRODKU - slownik nie rosnie
print(oceny)
# {'Ania': [5, 5], 'Bartek': [3, 5], 'Kasia': [6, 5]}