# ============================================================
# PROJEKT - DZIENNIK KLASY - ROZWIAZANIA (zadanie domowe po L14)
# Uruchom: venv\Scripts\python.exe projekt_dziennik_rozwiazanie.py
# Nie otwieraj tego pliku, zanim sam nie sprobujesz!
# Dane sa te same co w projekt_dziennik.py, wiec wyniki ponizej
# ida 1:1 z '# oczekiwane:' z lekcji 14.
# ============================================================

import lesson_14_utils

lesson_14_utils.przygotuj_dane()

SCIEZKA = lesson_14_utils.sciezka("oceny_uszkodzone.txt")
# Zamien na lesson_14_utils.BRAK, zeby zobaczyc dziennik bez pliku.


def wczytaj_dziennik(sciezka):
    """(dziennik, problemy) - z lekcji 14, punkt 8."""
    dziennik = {}
    problemy = []
    try:
        with open(sciezka, "r", encoding="utf-8") as plik:
            for linia in plik:
                czesci = linia.strip().split(",")
                if len(czesci) < 2:                     # wiersz 'Marek'
                    problemy.append("za malo danych: " + linia.strip())
                    continue
                imie = czesci[0]
                oceny = []
                for tekst in czesci[1:]:
                    try:
                        oceny.append(int(tekst))
                    except ValueError:
                        problemy.append(f"nie liczba: '{tekst}' w '{linia.strip()}'")
                dziennik[imie] = oceny
    except FileNotFoundError:
        print(f"Nie ma pliku '{sciezka}' - startuje z pustym dziennikiem")
    return dziennik, problemy


# --- zad 1: srednia (jak w L12, pkt 5) -------------------------
def srednia(lista_ocen):
    suma = 0
    for ocena in lista_ocen:
        suma += ocena
    return suma / len(lista_ocen)


# --- zad 2: ileocen ma cala klasa ------------------------------
def ile_ocen(dziennik):
    suma = 0
    for imie, oceny in dziennik.items():
        suma += len(oceny)                # len() po listach z L5
    return suma


# --- GORA PROGRAMU ---------------------------------------------
dziennik, problemy = wczytaj_dziennik(SCIEZKA)

print("===== RAPORT: DZIENNIK KLASY =====")
for imie, oceny in dziennik.items():
    print(f"{imie}: {srednia(oceny):.2f}")
print(f"Wszystkich ocen: {ile_ocen(dziennik)}")

# --- BONUS A: co odpadlo przy czytaniu -------------------------
print(f"Problemow: {len(problemy)}")
for opis in problemy:
    print("  -", opis)


# --- BONUS B: najlepszy (rekord z L12) -------------------------
def najlepszy(dziennik):
    rekord_imie = ""
    rekord_srednia = 0
    for imie, oceny in dziennik.items():
        if srednia(oceny) >= rekord_srednia:      # funkcja w warunku
            rekord_srednia = srednia(oceny)
            rekord_imie = imie
    return rekord_imie

print(f"Najlepszy: {najlepszy(dziennik)}")

# ===== RAPORT: DZIENNIK KLASY =====
# Ania: 5.00
# Bartek: 3.00
# Kasia: 5.50
# Wszystkich ocen: 5
# Problemow: 2
#   - nie liczba: 'cztery' w 'Bartek,3,cztery'
#   - za malo danych: Marek
# Najlepszy: Kasia
#
# Dwa brudne wiersze zostaly obsluzone: Bartek zostal z ocena 3,
# a 'Marek' odpada (ze sredniej nic nie wychodzi). Program nie padl
# na pliku, ktory w L13 go zatrzymalby.
