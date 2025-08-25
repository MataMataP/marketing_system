class Ucastnik:
    def __init__(self, jmeno, email):
        self.jmeno = jmeno
        self.email = email
        self.kurzy = []

    def prihlas_do_kurzu(self, kurz):
        self.kurzy.append(kurz)
        print(f"Účastník {self.jmeno} byl přihlášen do kurzu {kurz.nazev}.")

    def __str__(self):
        return f"Účastník: {self.jmeno}, Email: {self.email}"
