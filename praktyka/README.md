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

Jak odpalic (Windows):

    venv\Scripts\activate
    python rekrutacja\1.py
    python rekrutacja\1_rozwiazanie.py

Jak odpalic (Linux/macOS):

    python3 rekrutacja/1.py
    python3 rekrutacja/1_rozwiazanie.py
