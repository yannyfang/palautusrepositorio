class Komento:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edellinen_arvo = 0

    def suorita(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()
        self._toteuta()

    def kumoa(self):
        self._sovelluslogiikka.nollaa()
        self._sovelluslogiikka.plus(self._edellinen_arvo)

    def _toteuta(self):
        raise NotImplementedError()

    def _lue_luku(self):
        try:
            return int(self._lue_syote())
        except Exception:
            return 0


class Summa(Komento):
    def _toteuta(self):
        self._sovelluslogiikka.plus(self._lue_luku())


class Erotus(Komento):
    def _toteuta(self):
        self._sovelluslogiikka.miinus(self._lue_luku())


class Nollaus(Komento):
    def _toteuta(self):
        self._sovelluslogiikka.nollaa()