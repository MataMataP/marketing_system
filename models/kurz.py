class Kurz:
    def __init__(self, nazev, popis, cena, lektor):
        self.nazev = nazev
        self.popis = popis
        self.cena = cena
        self.lektor = lektor

    def __str__(self):
        return f"Kurz: {self.nazev}, Lektor: {self.lektor}, Cena: {self.cena} Kč"
