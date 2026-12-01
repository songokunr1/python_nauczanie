# ============================================================
# PROJEKT - DZIENNIK KLASY (zadanie domowe po lekcji 14)
#
# Program czyta oceny z pliku (L13), liczy srednie (L12) i wypisuje
# raport. Brudne wiersze w pliku nie wywracaja programu (try/except).
#
# Uruchom: venv\Scripts\python.exe projekt_dziennik.py
# Uzupełnij funkcje z 'TODO'. Kazda ma '# oczekiwane:'.
# Rozwiazania: projekt_dziennik_rozwiazanie.py (najpierw probuj sam!)
# ============================================================

import lesson_14_utils

lesson_14_utils.przygotuj_dane()

# Ten plik ma dwa brudne wiersze (lekcja 14, pkt 8):
#   Bartek,3,cztery   i   Marek
SCIEZKA = lesson_14_utils.sciezka("oceny_uszkodzone.txt")


def wczytaj_dziennik(sciezka):
    """Gotowe - z lekcji 14, pkt 8. Nie zmieniaj.
       Zwraca dwie rzeczy: (dziennik, problemy)."""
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


# ------------------------------------------------------------
# TODO 1 - srednia(lista_ocen): to samo co w L12, punkt 5.
# Kroki:
#   1. suma = 0
#   2. 'for ocena in lista_ocen:' suma += ocena
#   3. return suma / len(lista_ocen)
# # oczekiwane (fragment raportu):
# # Ania: 5.00
# # Bartek: 3.00
# # Kasia: 5.50
# ------------------------------------------------------------
def srednia(lista_ocen):
    return 0


# ------------------------------------------------------------
# TODO 2 - ile_ocen(dziennik): ile ocen ma cala klasa.
# Kroki:
#   1. suma = 0
#   2. 'for imie, oceny in dziennik.items():' suma += len(oceny)
#   3. return suma
# # oczekiwane: Wszystkich ocen: 5
# ------------------------------------------------------------
def ile_ocen(dziennik):
    return 0


# ------------------------------------------------------------
# GORA PROGRAMU - nie zmieniaj: raport wywoluje funkcje z gory.
# ------------------------------------------------------------
dziennik, problemy = wczytaj_dziennik(SCIEZKA)

print("===== RAPORT: DZIENNIK KLASY =====")
for imie, oceny in dziennik.items():
    print(f"{imie}: {srednia(oceny):.2f}")
print(f"Wszystkich ocen: {ile_ocen(dziennik)}")

# ------------------------------------------------------------
# BONUS A - wypisz, co odpadlo przy czytaniu pliku.
# Kroki:
#   1. print(f"Problemow: {len(problemy)}")
#   2. 'for opis in problemy:' wypisz "  -" i opis
# # oczekiwane:
# # Problemow: 2
# #   - nie liczba: 'cztery' w 'Bartek,3,cztery'
# #   - za malo danych: Marek
# ------------------------------------------------------------
# print(f"Problemow: {len(problemy)}")
# for opis in problemy:
#     print("  -", opis)

# ------------------------------------------------------------
# BONUS B - najlepszy(dziennik): uczen z najwyzsza srednia (rekord z L12).
# Kroki:
#   1. rekord_imie = "" i rekord_srednia = 0
#   2. 'for imie, oceny in dziennik.items():'
#   3. 'if srednia(oceny) >= rekord_srednia:' zapamietaj imie i srednia
#   4. return rekord_imie
# # oczekiwane: Najlepszy: Kasia
# ------------------------------------------------------------
def najlepszy(dziennik):
    return ""

# print(f"Najlepszy: {najlepszy(dziennik)}")

# ------------------------------------------------------------
# BONUS C - zamien SCIEZKA na lesson_14_utils.BRAK i uruchom program.
# # oczekiwane: komunikat 'Nie ma pliku ...', raport bez uczniow,
# #             'Wszystkich ocen: 0' i ZADEN traceback.
# ------------------------------------------------------------
