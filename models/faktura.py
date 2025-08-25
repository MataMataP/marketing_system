import datetime

class Faktura:
    def __init__(self, ucastnik, kurz, castka):
        self.ucastnik = ucastnik
        self.kurz = kurz
        self.castka = castka
        self.datum_vystaveni = datetime.date.today()
        self.splatnost = self.datum_vystaveni + datetime.timedelta(days=14)
        self.stav = "nezaplacena"

    def zaplatit(self):
        self.stav = "zaplacena"
        print(f"Faktura pro {self.ucastnik.jmeno} za kurz {self.kurz.nazev} byla zaplacena.")

    def __str__(self):
        return f"Faktura pro: {self.ucastnik.jmeno}\nKurz: {self.kurz.nazev}\nČástka: {self.castka} Kč\nStav: {self.stav}"
