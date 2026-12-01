# -*- coding: utf-8 -*-
"""Twarda weryfikacja questow: odpalam gotowe rozwiazanie i niedokonczony starter
przez serwer /run i sędziuje ta sama logika co frontend. Dokazuje, ze expected
jest poprawne a testy sa deterministyczne."""
import json, urllib.request

BASE = "http://127.0.0.1:9001"

def run(code):
    req = urllib.request.Request(BASE + "/run",
        data=json.dumps({"code": code}).encode(),
        headers={"Content-Type": "application/json"})
    body = urllib.request.urlopen(req).read().decode()
    return json.loads(body)["stdout"]

def norm(lines):
    return [l.rstrip() for l in lines if l.rstrip() != ""]

def judge(test, stdout):
    out = stdout or ""
    if test["type"] == "exact":
        exp = norm(test["expected"])
        act = norm(out.split("\n"))
        if len(exp) != len(act):
            return False
        return all(e == a for e, a in zip(exp, act))
    else:
        return all(sub in out for sub in test["lines"])

# Modelowe rozwiazania kazdego questu
SOL = {
 "q1": 'wiek = 20\nif wiek >= 18:\n    print(f"Wiek: {wiek} -> Pelnoletni")\nelse:\n    print(f"Wiek: {wiek} -> Niepelnoletni")\n',
 "q2": 'ocena = 4\nif ocena == 5:\n    print("celujacy")\nelif ocena == 4:\n    print("dobry")\nelif ocena == 3:\n    print("poprawny")\nelif ocena == 2:\n    print("dostateczny")\nelse:\n    print("niezadowalajacy")\n',
 "q3": 'wiek = 25\nma_bilet = True\nif wiek >= 18 and ma_bilet:\n    print("Moze wejsc do klubu")\nelse:\n    print("Nie moze wejsc")\n',
 "q4": 'wiek = 15\ntowarzysz_pelnoletni = True\nif wiek >= 18 or towarzysz_pelnoletni:\n    print("Moze wejsc")\nelse:\n    print("Nie moze wejsc")\n',
 "q5": 'czekoladka = True\nif not czekoladka:\n    print("Nie ma czekoladki")\nelse:\n    print("Ma czekoladke")\n',
 "q6": 'punkty = 72\nif punkty >= 90:\n    ocena = "celujacy (5)"\nelif punkty >= 75:\n    ocena = "dobry (4)"\nelif punkty >= 60:\n    ocena = "poprawny (3)"\nelif punkty >= 50:\n    ocena = "dostateczny (2)"\nelse:\n    ocena = "niezadowalajacy (1)"\nprint(f"Punkty: {punkty} -> {ocena}")\n',
 "q7": 'liczba = -7\nif liczba > 0:\n    print(f"{liczba} jest dodatnia")\nelif liczba < 0:\n    print(f"{liczba} jest ujemna")\nelse:\n    print(f"{liczba} to zero")\n',
 "q8": 'liczba = 7\nif liczba % 2 == 0:\n    print(f"{liczba} jest parzysta")\nelse:\n    print(f"{liczba} jest nieparzysta")\n',
 "q9": 'rok = 2024\nif rok % 4 == 0 and rok % 100 != 0:\n    print(f"{rok} jest rokiem przestepnym")\nelse:\n    print(f"{rok} nie jest rokiem przestepnym")\n',
 "q10": 'rok_urodzenia = 1990\nwiek = 2026 - rok_urodzenia\nprint(f"Masz {wiek} lat")\n',
}

lesson = json.load(open('e:/Programming/2026/python_nauczanie/lekcja_03.json', encoding='utf-8'))
ok = True
for q in lesson["quests"]:
    qid = q["id"]
    # 1) rozwiazanie MUSI przechodzic
    sol_out = run(SOL[qid])
    sol_pass = judge(q["test"], sol_out)
    # 2) starter (niedokonczony) NIE powinien przechodzic
    starter_out = run(q["starter_code"])
    starter_pass = judge(q["test"], starter_out)
    status = "OK" if (sol_pass and not starter_pass) else "FAIL"
    if not (sol_pass and not starter_pass):
        ok = False
    print(f"[{status}] {qid}: solution_pass={sol_pass} starter_pass={starter_pass} | solution_out={sol_out.strip()!r}")

print("ALL_PASS" if ok else "SOME_FAILED")