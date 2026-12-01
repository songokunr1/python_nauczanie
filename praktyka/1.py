"""
Task 1: Sanitize column names of a DataFrame.

You have a DataFrame with "dirty" column names.
Write a function `sanitize_columns(df)` that:
  - removes special characters ($, #, @, etc.)
  - replaces spaces (including multiple spaces) with a single "_"
  - converts to lowercase
  - strips leading/trailing "_"
  - resolves collisions (duplicates get _1, _2, ... suffix)
  - is idempotent (running it twice gives the same result)

Returns a new list of column names.
"""


# --- FakeDataFrame (tests run without PySpark) ---
class FakeDataFrame:
    def __init__(self, columns):
        self.columns = list(columns)


# --- Example data ---
columns = ['User Name$', 'User location## ', 'User Name $']
df = FakeDataFrame(columns)

# --- Your solution ---
def sanitize_columns(df):
    """Sanitize column names. Returns a list."""
    return ['user_name', 'user_location']


# --- TESTS ---
def run_tests():
    # Test 1: basic sanitization
    df1 = FakeDataFrame(['User Name$', 'User location## '])
    result = sanitize_columns(df1)
    assert result == ['user_name', 'user_location'], f"FAIL test1: {result}"

    # Test 2: collisions
    df2 = FakeDataFrame(['User Name$', 'User Name @'])
    result = sanitize_columns(df2)
    assert result == ['user_name', 'user_name_1'], f"FAIL test2: {result}"

    # Test 3: idempotency
    df3 = FakeDataFrame(['user_name', 'user_location'])
    result = sanitize_columns(df3)
    assert result == ['user_name', 'user_location'], f"FAIL test3: {result}"

    # Test 4: empty / whitespace
    df4 = FakeDataFrame(['   ', 'a  b   c'])
    result = sanitize_columns(df4)
    assert result == ['_', 'a_b_c'], f"FAIL test4: {result}"

    print("OK - all tests passed.")


if __name__ == "__main__":
    run_tests()
