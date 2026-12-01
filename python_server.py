# -*- coding: utf-8 -*-
"""
Serwer lokalnego playgroundu Pythona (lekcje 01..).
  - serwuje lesson_*.html
  - POST /run -> wykonuje kod Pythona (venv), zwraca stdout/stderr
  - POST /ask  -> most do lokalnego modelu (:8010) ze strumieniowaniem SSE
Zero zaleznosci (stdlib). Port: 9001
Start:  venv\\Scripts\\python.exe python_server.py
"""
import json
import os
import sys
import uuid
import subprocess
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 9001
BASE = os.path.dirname(os.path.abspath(__file__))
RUN_TIMEOUT = 10          # sekundy na wykonanie kodu
MODEL_URL = "http://127.0.0.1:8010/v1/chat/completions"   # OpenAI-compatible
MODEL_NAME = "local"

# Interpretera: zawsze ten z venv (3.15), nawet gdy serwer odpalony z innej sciezki
PY = sys.executable


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):      # ciszej, bez spamu
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Access-Control-Allow-Origin", "*")
        if body is not None:
            self.send_header("Content-Length", str(len(body)))
        if extra:
            for k, v in extra.items():
                self.send_header(k, v)
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("", "/", "/quest_map.html"):
            fname = "quest_map.html"
        else:
            fname = path.lstrip("/")
        fpath = os.path.join(BASE, fname)
        if os.path.isfile(fpath):
            with open(fpath, "rb") as f:
                self._send(200, f.read(), "text/html; charset=utf-8")
        else:
            self._send(404, b'{"error":"not found"}')

    def _read_body(self):
        n = int(self.headers.get("Content-Length", 0) or 0)
        return self.rfile.read(n) if n else b""

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        raw = self._read_body()
        try:
            data = json.loads(raw.decode("utf-8")) if raw else {}
        except Exception:
            data = {}
        if path == "/run":
            self._handle_run(data.get("code", ""))
        elif path == "/explain":
            self._handle_explain(data)
        elif path == "/ask":
            self._handle_ask(data)
        elif path == "/complete":
            self._handle_complete(data)
        else:
            self._send(404, json.dumps({"error": "not found"}).encode())

    def _handle_run(self, code):
        code = code or ""
        tmp = os.path.join(BASE, "_tmp_" + uuid.uuid4().hex + ".py")
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(code)
            try:
                p = subprocess.run([PY, tmp], capture_output=True, text=True,
                                   timeout=RUN_TIMEOUT, cwd=BASE, input="")
                out, err, rc = p.stdout or "", p.stderr or "", p.returncode
            except subprocess.TimeoutExpired:
                out, rc = "", 124
                err = ("Przekroczono limit czasu (%ds). Czy kod nie czyta z input() "
                       "albo nie ma nieskonczacej petli?") % RUN_TIMEOUT
        except Exception as e:
            out, rc = "", 1
            err = "Blad serwera: %s" % e
        finally:
            try:
                os.remove(tmp)
            except OSError:
                pass
        self._send(200, json.dumps({"stdout": out, "stderr": err, "returncode": rc}))

    def _handle_complete(self, data):
        # Autouzupeanianie (ghost-text). Kontekst = kod do kursora, prefix = biezaca linia.
        context = data.get("code", "") or ""
        prefix = data.get("prefix", "") or ""
        messages = [
            {"role": "system",
             "content": ("You are an autocomplete engine for beginner Python. "
                         "Given the code so far, output ONLY the rest of the "
                         "current line to complete it. No explanation, no quotes.")},
            {"role": "user", "content": "CODE SO FAR:\n" + context + "\nCURRENT LINE PREFIX: " + prefix}
        ]
        payload = json.dumps({"model": MODEL_NAME, "messages": messages,
                              "stream": False, "temperature": 0.0,
                              "max_tokens": 40}).encode("utf-8")
        try:
            req = urllib.request.Request(MODEL_URL, data=payload, method="POST",
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                data2 = json.loads(resp.read().decode("utf-8"))
            text = data2.get("choices", [{}])[0].get("message", {}).get("content", "")
            # wycinamy wszystko po pierwszej nowej linii / komentarzu
            text = text.strip()
            text = text.split("\n")[0] if text else ""
            self._send(200, json.dumps({"completion": text}))
        except Exception:
            self._send(200, json.dumps({"completion": ""}))

    def _handle_explain(self, data):
        # AI-tutor: po polsku, w 1-2 zdaniach, wyjaśnia bled i wskazuje linie.
        quest = data.get("quest") or {}
        code = data.get("code", "") or ""
        actual = data.get("actual", "") or ""
        expected = data.get("expected", "") or ""
        misja = quest.get("misja", "") or ""
        test = quest.get("test") or {}
        if test.get("type") == "exact":
            exp_str = "\n".join(test.get("expected", []))
        else:
            exp_str = " ".join(test.get("lines", []))
        sys_p = ("Jestes cierpliwym polskim trenerem Pythona dla zupelnie poczatkujacej. "
                 "Uczennica wykonala kod i otrzymala wynik, ale zadanie wymaga innego. "
                 "W 1-2 zwięzlych zdaniach po polsku, prostym jezykiem, powiedz, co dokładnie "
                 "zmienic i dlaczego. Wskaż numery linii (od 1) w jejkim kodzie, które musza "
                 "byc zmienione. Zwracaj WYŁĄCZNIE JSON bez dodatkowego tekstu w formacie: "
                 '{"lines": [numery], "text": "tlumaczenie"}')
        user_p = ("ZADANIE: " + misja + "\n"
                  "OCZEKIWANY WYNIK:\n" + (expected or exp_str) + "\n"
                  "FETYCZNY WYNIK:\n" + actual + "\n"
                  "KOD UCZENNIC:\n" + code)
        messages = [{"role": "system", "content": sys_p},
                    {"role": "user", "content": user_p}]
        payload = json.dumps({"model": MODEL_NAME, "messages": messages,
                              "stream": False, "temperature": 0.2,
                              "max_tokens": 220}).encode("utf-8")
        try:
            req = urllib.request.Request(MODEL_URL, data=payload, method="POST",
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=25) as resp:
                data2 = json.loads(resp.read().decode("utf-8"))
            text = (data2.get("choices", [{}])[0].get("message", {})
                    .get("content", "")) or ""
            parsed = _parse_explain_json(text)
            if parsed:
                self._send(200, json.dumps(parsed))
                return
            # model zwracil nie-JSON — traktujemy calosc jako tekst
            self._send(200, json.dumps({"lines": [], "text": text.strip()}))
        except Exception:
            # brak modelu — sytuacyjna, użyteczna rada + linie do podswietlenia
            self._send(200, json.dumps(_fallback_explain(code, actual, expected or exp_str)))

    def _handle_ask(self, data):
        messages = data.get("messages") or []
        if not messages:
            self._send(200, json.dumps({"error": "empty messages"}).encode())
            return
        payload = json.dumps({
            "model": MODEL_NAME,
            "messages": messages,
            "stream": bool(data.get("stream", False)),
            "temperature": data.get("temperature", 0.2),
        }).encode("utf-8")
        stream = bool(data.get("stream", False))

        if stream:
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()

            def send_chunk(chunk):
                self.wfile.write(("data: " + chunk + "\n\n").encode("utf-8"))
                self.wfile.flush()

            try:
                req = urllib.request.Request(MODEL_URL, data=payload, method="POST",
                                             headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=120) as resp:
                    for raw_line in resp:
                        line = raw_line.decode("utf-8", "ignore").strip()
                        if not line.startswith("data: "):
                            continue
                        content = line[6:]
                        if content == "[DONE]":
                            send_chunk("[DONE]")
                            break
                        try:
                            chunk = json.loads(content)
                            delta = chunk.get("choices", [{}])[0].get("delta", {})
                            text = delta.get("content", "")
                            if text:
                                send_chunk(text)
                        except Exception:
                            pass
            except Exception as e:
                send_chunk("__ERROR__" + str(e))
        else:
            try:
                req = urllib.request.Request(MODEL_URL, data=payload, method="POST",
                                             headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=120) as resp:
                    data2 = json.loads(resp.read().decode("utf-8"))
                text = data2.get("choices", [{}])[0].get("message", {}).get("content", "")
                self._send(200, json.dumps({"reply": text}))
            except Exception as e:
                self._send(200, json.dumps({"error": str(e)}).encode())


def _fallback_explain(code, actual, expected):
    # Zapasowe, sytuacyjne tlumaczenie (dziala nawet bez modelu) + linie do podswietlenia.
    code_lines = code.split("\n")
    # linie faktycznego kodu ucznia — IGNORUJEMY komentarze (to specyfikacja zadania)
    student_lines = [i + 1 for i, l in enumerate(code_lines)
                     if l.strip() and not l.strip().startswith("#")]
    if not actual.strip():
        if not student_lines:
            # calkowity brak kodu — pusty plik / same komentarze
            return {"lines": [1], "text": "Kod nic nie wypisal — napisz linie "
                    "z if/elif i print(...), ktore wypisz wynik."}
        # uczen napisal kod, ale wynik pusty — brakujaca galaz elif/else dla tej wartosci
        last = student_lines[-1]
        text = ("Twój kod nic nie wypisał dla tej wartości — brakuje gałęzi elif/else "
                "dla niej. Uzupełnij łańcuch elif zgodnie ze specyfikacją (komentarze), "
                "żeby każda wartość miała swój print.")
        return {"lines": [last], "text": text}
    # wynik jest, ale inny — wskazuje linie z print( ucznia (bez komentarzy)
    print_lines = [i + 1 for i, l in enumerate(code_lines)
                   if "print(" in l and not l.strip().startswith("#")]
    text = ("Wypisałeś „%s”, a trzeba „%s”. Popraw zapis w print(...) — "
            "np. użyj f-stringa, żeby wynik był identyczny co do znaku."
            % (actual.strip(), expected.strip()))
    return {"lines": print_lines, "text": text}


def _parse_explain_json(text):
    # Wyciaga {"lines":[...],"text":"..."} z odpowiedzi modelu (zabezpieczenie przed
    # otoczka ```json ... ``` i nadmiernym tekstem).
    t = (text or "").strip()
    if t.startswith("```"):
        t = t.strip("`").strip()
        if t.lower().startswith("json"):
            t = t[4:].strip()
    start = t.find("{")
    end = t.rfind("}")
    if start == -1 or end == -1 or end < start:
        return None
    try:
        obj = json.loads(t[start:end + 1])
    except Exception:
        return None
    lines = obj.get("lines") or []
    lines = [int(n) for n in lines if str(n).strip().lstrip("-").isdigit()]
    txt = (obj.get("text") or "").strip()
    if not txt:
        return None
    return {"lines": lines, "text": txt}


if __name__ == "__main__":
    print("Serwer lesson: http://%s:%d/" % (HOST, PORT))
    print("Model AI      : %s" % MODEL_URL)
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()