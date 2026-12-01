"""
Task solution 1: Sanityzacja nazw kolumn.
"""

import re
from collections import Counter


# --- FakeDataFrame ---
class FakeDataFrame:
    def __init__(self, columns):
        self.columns = list(columns)


# --- Rozwiazanie ---
def sanitize_columns(df):
    """Sanityzuje nazwy kolumn. Zwraca liste."""
    # Krok 1: usun znaki specjalne (zostaw alfanum i spacje)
    cleaned = [re.sub(r'[^a-zA-Z0-9 _]', '', col) for col in df.columns]
    # Krok 2: zamien spacje na "_", sklej wielokrotne
    cleaned = [re.sub(r' +', '_', col).lower().strip('_') for col in cleaned]
    # Krok 3: puste -> "_"
    cleaned = [c if c else '_' for c in cleaned]
    # Krok 4: kolizje
    seen = Counter()
    result = []
    for col in cleaned:
        if seen[col] == 0:
            result.append(col)
        else:
            result.append(f"{col}_{seen[col]}")
        seen[col] += 1
    return result


# --- TESTY (identyczne jak w 1.py) ---
def run_tests():
    df1 = FakeDataFrame(['User Name$', 'User location## '])
    result = sanitize_columns(df1)
    assert result == ['user_name', 'user_location'], f"FAIL test1: {result}"

    df2 = FakeDataFrame(['User Name$', 'User Name @'])
    result = sanitize_columns(df2)
    assert result == ['user_name', 'user_name_1'], f"FAIL test2: {result}"

    df3 = FakeDataFrame(['user_name', 'user_location'])
    result = sanitize_columns(df3)
    assert result == ['user_name', 'user_location'], f"FAIL test3: {result}"

    df4 = FakeDataFrame(['   ', 'a  b   c'])
    result = sanitize_columns(df4)
    assert result == ['_', 'a_b_c'], f"FAIL test4: {result}"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
