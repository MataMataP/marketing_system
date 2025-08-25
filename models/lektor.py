class Lektor:
    def __init__(self, jmeno, email, specializace):
        self.jmeno = jmeno
        self.email = email
        self.specializace = specializace

    def __str__(self):
        return f"Lektor: {self.jmeno}, Specializace: {self.specializace}"
