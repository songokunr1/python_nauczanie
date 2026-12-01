# ============================================================
# LEKCJA 9 - ROZWIAZANIA zadan (punkt 8 w lesson_09.py)
# Uruchom: venv\Scripts\python.exe lesson_09_rozwiazania.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane w zadaniach sa DOKLADNIE takie same jak w lesson_09.py,
# wiec wyniki ponizej ida 1:1 z "# oczekiwane:" z lekcji.
# ============================================================

# --- zad 1: ksiazka telefoniczna - odczyt po kluczu ----------
print("--- zad 1 ---")
telefony = {"Ania": "111-222-333", "Bartek": "601-234-567"}
print(f"Numer Bartka: {telefony['Bartek']}")
# Numer Bartka: 601-234-567
# (w f-stringu klucz w 'apostrofach', bo caly f-string jest w "cudzyslowach")

# --- zad 2: dodawanie vs podmiana - patrz na len() -----------
print("--- zad 2 ---")
uczniowie = {"Ania": 25, "Bartek": 30}
print(len(uczniowie))           # 2   (start: dwie pary)

uczniowie["Ola"] = 22           # 'Ola' nie istniala -> DODANIE
print(len(uczniowie))           # 3   (len urosl - to bylo dodawanie)

uczniowie["Ania"] = 26          # 'Ania' istniala -> PODMIANA
print(len(uczniowie))           # 3   (len bez zmian - zadna nowa para)

print(uczniowie)
# {'Ania': 26, 'Bartek': 30, 'Ola': 22}
# (kolejnosc = kolejnosc wstawiania: Ania, Bartek, potem Ola)

# --- zad 3: suma cen - .items() + akumulator z L7 ------------
print("--- zad 3 ---")
ceny = {"chleb": 5, "mleko": 4, "jajka": 7}
suma = 0                        # pudelko PRZED petla (zasada z L7!)
for nazwa, cena in ceny.items():
    suma += cena                # 5, potem 5+4=9, potem 9+7=16
print(f"Razem: {suma} zl")
# Razem: 16 zl

# --- zad 4 (BONUS): pierwszy drozszy niz 6 zl + break --------
print("--- zad 4 ---")
ceny = {"chleb": 5, "mleko": 4, "ser": 12, "jajka": 7}
for nazwa, cena in ceny.items():
    if cena > 6:
        print(f"Drogi: {nazwa} ({cena} zl)")
        break                   # konczymy przy PIERWSZYM trafieniu
# Drogi: ser (12 zl)
# ('chleb' 5 i 'mleko' 4 - za tanie; 'ser' 12 - trafienie, break;
#  'jajka' 7 teoretycznie tez drozsza, ale break nie puscil petli dalej)
