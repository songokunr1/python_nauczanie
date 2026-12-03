# ZADANIA REKRUTACYJNE (Python / PySpark / data engineer)

Forma kazdego zadania jest taka sama:
  * `N.py`            - tresc zadania + testy do odpalenia (`python N.py`)
  * `N_rozwiazanie.py` - rozwiazanie + testy (nie otwieraj przed proba)

Testy sa napisane tak, zeby dzialaly BEZ zainstalowanego PySparka i bez
Javy - logika jest czystym Pythonem, a FakeDataFrame udaje DataFrame.
Tam, gdzie warto zobaczyc prawdziwego Sparka, w rozwiazaniu jest funkcja
`demo_spark()`, sama sie pomija, gdy brak `pyspark`.

| # | plik | temat | sprawdza |
|---|------|-------|----------|
| 1 | `1.py` | sanityzacja nazw kolumn | regex, kolizje, idempotentnosc |
| 2 | `2.py` | znajdz najnowszy wiersz per id | dict, porownanie stringow |
| 3 | `3.py` | polacz dwie liste dykcjonarzy z roznymi kluczami | set, dict.get, None |
| 4 | `4.py` | sparsuj date z 3 formatow | strptime, try/except, fallback |
| 5 | `5.py` | wyczysc tekst: strip + lower + spacje->"_" | split/join, None safety |
| 6 | `6.py` | agregacja per user (suma + count) | dict, walidacja typow |
| 7 | `7.py` | parsowanie logow serwerowych | regex, try/except, int() |
| 8 | `8.py` | splaszczenie zagniezdzonego dict | rekurencja, laczanie kluczy |
| 9 | `9.py` | dense_rank po score | sorted, set, mapowanie rang |
| 10 | `10.py` | podzial listy na batche | range z krokiem, walidacja, ValueError |
| 11 | `11.py` | bezpieczny odczyt po sciezce "a.b.c" | defensywne dict.get, brak wyjatkow |
| 12 | `12.py` | deep merge dwoch dictow | rekurencja, kopie, brak mutacji |
| 13 | `13.py` | srednia kroczaca | sliding window, walidacja |
| 14 | `14.py` | top-N per grupa | sort stabilny, group-by |
| 15 | `15.py` | nakladajace sie przedzialy | sortowanie, przedzialy polotwarte |
| 16 | `16.py` | parsowanie CSV z naglowkiem | zip, dopelnianie None, skip nadmiaru |
| 17 | `17.py` | normalizacja telefonow (PL) | czyszczenie stringow, galazie formatow |
| 18 | `18.py` | percentyl z interpolacja | math.floor/ceil, walidacja |
| 19 | `19.py` | walidacja rekordu wg schematu | isinstance, pułapki int/bool/float |
| 20 | `20.py` | scalenie K posortowanych list | heapq.merge, zlozonosc |

Jak odpalic (Windows):

    venv\Scripts\activate
    python rekrutacja\1.py
    python rekrutacja\1_rozwiazanie.py

Jak odpalic (Linux/macOS):

    python3 rekrutacja/1.py
    python3 rekrutacja/1_rozwiazanie.py
