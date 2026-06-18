from flask import Flask, render_template, request
import math
import os

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    wynik = None
    bledy_pol = {}
    pola = {"a": "", "b": "", "c": ""}

    if request.method == "POST":
        a_raw = request.form.get("a", "").strip().replace(",", ".")
        b_raw = request.form.get("b", "").strip().replace(",", ".")
        c_raw = request.form.get("c", "").strip().replace(",", ".")
        pola = {"a": a_raw, "b": b_raw, "c": c_raw}

        for klucz, wartosc in pola.items():
            try:
                float(wartosc)
            except ValueError:
                bledy_pol[klucz] = "Wpisz liczbę!"

        if not bledy_pol:
            a = float(a_raw)
            b = float(b_raw)
            c = float(c_raw)

            if a == 0:
                bledy_pol['a'] = "a nie może być 0!"
            else:
                # Usunięto funkcję round() – brak jakichkolwiek zaokrągleń
                delta = b ** 2 - 4 * a * c
                wynik = {"delta": delta, "a": a, "b": b, "c": c}

                if delta > 0:
                    x1 = (-b - math.sqrt(delta)) / (2 * a)
                    x2 = (-b + math.sqrt(delta)) / (2 * a)
                    wynik.update({"typ": "dodatnia", "x1": x1, "x2": x2})
                elif delta == 0:
                    x0 = -b / (2 * a)
                    wynik.update({"typ": "zero", "x0": x0})
                else:
                    wynik.update({"typ": "ujemna"})

    return render_template("index.html", wynik=wynik, bledy_pol=bledy_pol, pola=pola)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
