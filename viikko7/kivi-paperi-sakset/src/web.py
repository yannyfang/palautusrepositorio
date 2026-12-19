import os
import secrets

from flask import Flask, flash, redirect, render_template, request, session, url_for

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)

PELIMUODOT = {
    "a": "Ihminen vastaan ihminen",
    "b": "Ihminen vastaan tekoäly",
    "c": "Ihminen vastaan parannettu tekoäly",
}
SIIRROT = {"k", "p", "s"}
SIIRTOJEN_NIMET = {"k": "kivi", "p": "paperi", "s": "sakset"}


def peli_ohi(ekan_pisteet, tokan_pisteet):
    return max(ekan_pisteet, tokan_pisteet) >= 3 and abs(ekan_pisteet - tokan_pisteet) >= 2


def _uusi_peli(pelimuoto=None):
    return {
        "pelimuoto": pelimuoto,
        "ekan_pisteet": 0,
        "tokan_pisteet": 0,
        "tasapelit": 0,
        "kierrokset": 0,
        "ihmisen_siirrot": [],
        "viimeisin_siirto": None,
    }


def _hae_tekoalyn_siirto(peli, ekan_siirto):
    if peli["pelimuoto"] == "b":
        tekoaly = Tekoaly()
        for _ in range(peli["kierrokset"]):
            tekoaly.anna_siirto()
    else:
        tekoaly = TekoalyParannettu(10)
        for siirto in peli["ihmisen_siirrot"]:
            tekoaly.aseta_siirto(siirto)

    tokan_siirto = tekoaly.anna_siirto()
    tekoaly.aseta_siirto(ekan_siirto)
    return tokan_siirto


@app.get("/")
def etusivu():
    peli = session.get("peli", _uusi_peli())
    return render_template(
        "index.html",
        peli=peli,
        pelimuodot=PELIMUODOT,
        peli_ohi=peli_ohi,
        siirtojen_nimet=SIIRTOJEN_NIMET,
    )


@app.post("/valitse")
def valitse_pelimuoto():
    pelimuoto = request.form.get("pelimuoto")
    if pelimuoto not in PELIMUODOT:
        flash("Valitse jokin tarjolla olevista pelimuodoista.")
        return redirect(url_for("etusivu"))

    session["peli"] = _uusi_peli(pelimuoto)
    return redirect(url_for("etusivu"))


@app.post("/uusi-peli")
def uusi_peli():
    peli = session.get("peli", _uusi_peli())
    session["peli"] = _uusi_peli(peli["pelimuoto"])
    return redirect(url_for("etusivu"))


@app.post("/siirto")
def tee_siirto():
    peli = session.get("peli", _uusi_peli())
    if peli_ohi(peli["ekan_pisteet"], peli["tokan_pisteet"]):
        return redirect(url_for("etusivu"))

    ekan_siirto = request.form.get("ekan_siirto")
    tokan_siirto = request.form.get("tokan_siirto")

    if peli["pelimuoto"] not in PELIMUODOT or ekan_siirto not in SIIRROT:
        flash("Valitse pelimuoto ja kelvollinen siirto.")
        return redirect(url_for("etusivu"))

    if peli["pelimuoto"] == "a":
        if tokan_siirto not in SIIRROT:
            flash("Molempien pelaajien pitää valita siirto.")
            return redirect(url_for("etusivu"))
    else:
        tokan_siirto = _hae_tekoalyn_siirto(peli, ekan_siirto)
        peli["kierrokset"] += 1
        peli["ihmisen_siirrot"] = (
            peli["ihmisen_siirrot"] + [ekan_siirto]
        )[-10:]

    tuomari = Tuomari()
    tuomari.ekan_pisteet = peli["ekan_pisteet"]
    tuomari.tokan_pisteet = peli["tokan_pisteet"]
    tuomari.tasapelit = peli["tasapelit"]
    tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
    peli["ekan_pisteet"] = tuomari.ekan_pisteet
    peli["tokan_pisteet"] = tuomari.tokan_pisteet
    peli["tasapelit"] = tuomari.tasapelit
    peli["viimeisin_siirto"] = {
        "eka": ekan_siirto,
        "toka": tokan_siirto,
    }
    session["peli"] = peli
    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(port=8000)
