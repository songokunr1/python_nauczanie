# ============================================================
# LEKCJA 5 - Listy []: kontener na wiele rzeczy
# (nowe: tworzenie listy, len(), append(), remove(), in, split())
# ============================================================

# ------------------------------------------------------------
# 1. Co to jest lista
#    string = JEDEN napis: "kot"
#    lista  = WIELE rzeczy w jednym miejscu: ["kot", "pies", "chomik"]
# ------------------------------------------------------------

print("===== 1. co to jest lista =====")
a = [] 
miasta = ["Kraków", "Warszawa", "Gdańsk"]
print(miasta)  # ['Kraków', 'Warszawa', 'Gdańsk']
print(miasta[2]) # element na indeksie 0 w liscie miasto z 3 elementami # 

# lista moze miec rozne typy (ale lepiej tak nie robic)
mieszana = [1, "kot", True, 3.14]
print(mieszana)  # [1, 'kot', True, 3.14]

# pusta lista - na razie pusta, bedziemy dodawac
pusta = []
print(pusta)  # []
print(len(pusta))  # 0

# ------------------------------------------------------------
# 2. len() - ile elementow ma lista
#    (ten sam len() co dla stringow w lekcji 4!)
# ------------------------------------------------------------

print("===== 2. len - ile elementow =====")

miasta = ["Kraków", "Warszawa", "Gdańsk"] 

print(len(miasta))  # 3

# analogia: len dla stringa i dla listy - to samo
print(len("kot"))           # 3 znaki
print(len(miasta))          # 3 elementy 

# lista moze byc pusta
zakupy = []
print(len(zakupy))  # 0 - jeszcze nic nie ma

# ------------------------------------------------------------
# 3. append() - dodajemy element na KONIEC listy
#    lista.append("cos") -> dodaje "cos" na sam koniec
# ------------------------------------------------------------

print("===== 3. append - dodawanie =====")

miasta = ["Kraków", "Warszawa"]
print(f"Przed: {miasta}, len={len(miasta)}")

miasta.append("Gdańsk")
print(f"Po: {miasta}, len={len(miasta)}")

# budowanie listy od zera
zakupy = []
zakupy.append("chleb")
zakupy.append("mleko")
zakupy.append("jajka")
print(f"Zakupy: {zakupy}")
print(f"Ile zakupow: {len(zakupy)}")

# praktyczne: zbieranie odpwiedzi od uzytkownika
# imiona = []
# imiona.append(input("Podaj imie: "))
# imiona.append(input("Podaj imie: "))
# ------------------------------------------------------------
# 4. remove() - usuwamy element z listy
#    lista.remove("cos") -> usuwa PIERWSZE wystapienie "cos"
# ------------------------------------------------------------

print("===== 4. remove - usuwanie =====")

miasta = ["Kraków", "Warszawa", "Gdańsk", "Poznań"]
print(f"Przed: {miasta}, len={len(miasta)}")

miasta.remove("Gdańsk")
print(f"Po: {miasta}, len={len(miasta)}")

# uwaga: remove usuwa PIERWSZE wystapienie
zwierzeta = ["kot", "pies", "kot", "chomik"]
zwierzeta.remove("kot")  # usuwa TYLKO pierwsze "kot"
#zwierzeta = remove(zwierzeta, "kot")  # rekomendowana funkcja

print(f"Po remove: {zwierzeta}")

# ------------------------------------------------------------
# 5. in - czy element jest w liście
#    (ten sam operator 'in' co dla stringow w lekcji 1!)
# ------------------------------------------------------------

print("===== 5. in - czy jest w liscie =====")

miasta = ["Kraków ", "Warszawa", "Gdańsk"]
print("Kraków" in miasta)   # True  - jest
print("Lwów" in miasta)     # False - nie ma

# w warunkach (if) - jak w lekcji 3
if "Warszawa" in miasta:
    print("Warszawa jest na liscie")
else:
    print("Warszawy nie ma")

# analogia: 'in' dla stringa i dla listy
print("kot" in "ala ma kota")      # True  (podnapis w stringu)
print('------test--------')
print("Kraków" in miasta)          # True  (element w liscie) # jeden do jednego element musi sie zgadzac!
print('--------------')

# ------------------------------------------------------------
# 6. split() - string -> lista (mostek!)
#    "ala ma kota".split() -> ["ala", "ma", "kota"]
#    teraz to jest LISTA, nie string!
# ------------------------------------------------------------

print("===== 6. split - string do listy =====")

zdanie = "ala ma kota"
print(zdanie)              # "ala ma kota"  (string)

slowa = zdanie.split(" ")    # dzieli po spacjach
print(slowa)              # ['ala', 'ma', 'kota']  (lista!)
print(type(slowa) == list)        # <class 'list'>

# ile slow ma zdanie?
print(len(slowa))         # 3

# split po konkretnym znaku
data = "2026-10-22"
czesci = data.split("-")
print(czesci)            # ['2026', '10', '22']
zdanie = "ala ma kota"

# laczenie z 'in': czy slowo "kot" jest w liscie slow?
print("kot" in zdanie)           # True (ale to podnapis!)
print("kot" in zdanie.split())  # False (caly element listy)
print("ko" in zdanie)           # True (podnapis w stringu)
print("ko" in zdanie.split())   # False (nie ma calego slowa "ko")

# a jakby chciec wyciac tylko jedno slowo z tej listy?
# to bedzie lekcja 6 - indeksowanie i slicing

# ------------------------------------------------------------
# 7. Połączenie: input + strip + append + in (wszystko razem)
# ------------------------------------------------------------

print("===== 7. wszystko razem =====")

imiona = ["Ania", "Marcin", "Kasia"]
print(f"Lista imion: {imiona}")

# symulujemy input (w realnym programie: input("Podaj imie: ").strip())
nowe_imie = "  Tomek  "
nowe_imie = nowe_imie.strip()  # posprzatuj spacje (lekcja 4)

# sprawdzamy czy juz jest
if nowe_imie in imiona:
    print(f"'{nowe_imie}' juz jest na liscie")
else:
    imiona.append(nowe_imie)
    print(f"Dodalem '{nowe_imie}' do listy")

print(f"Teraz: {imiona}, len={len(imiona)}")

# ------------------------------------------------------------
# 8. MINI-ZADANIA (odkomentuj i sprawdz)
# ------------------------------------------------------------
print("===== 8. zadania =====")

# zad 1: stwórz liste 3 zwierzat i wypisz ja oraz jej len()


# zad 2: dodaj 4. zwierzete przez append, wypisz ponownie


# zad 3: usun "pies" przez remove, wypisz


# zad 4: sprawdz 'in' - czy "kot" jest w Twojej liscie?


# zad 5: "ala ma kota i psa".split() - ile slow? wypisz len()


# zad 6: zapytaj input() o imie, dodaj do listy, sprawdz 'in'


# zad 7 (bonus): pusta lista + 3x append + wypisz calosc
