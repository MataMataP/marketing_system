import unittest
import sys
import os

# Přidáme kořenový adresář projektu do cesty, aby bylo možné importovat 'main'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Nyní můžeme importovat z main.py a models
# Musíme importovat specifické objekty, které chceme testovat
from main import (
    vytvor_lektora, vytvor_kurz, prihlas_ucastnika_na_kurz,
    lektori, kurzy, ucastnici, faktury
)
from models.lektor import Lektor

class TestSystem(unittest.TestCase):

    def setUp(self):
        """
        Tato metoda se volá před každým testem.
        Vyčistí "databázi", aby se testy neovlivňovaly navzájem.
        """
        lektori.clear()
        kurzy.clear()
        ucastnici.clear()
        faktury.clear()

    def test_vytvor_lektora(self):
        """Testuje vytvoření nového lektora."""
        self.assertEqual(len(lektori), 0)
        lektor = vytvor_lektora("Test Lektor", "lektor@test.cz", "Testování")
        self.assertEqual(len(lektori), 1)
        self.assertEqual(lektori[0].jmeno, "Test Lektor")
        self.assertIsInstance(lektori[0], Lektor)

    def test_vytvor_kurz(self):
        """Testuje vytvoření nového kurzu."""
        lektor = vytvor_lektora("Lektor pro Kurz", "kurz@lektor.cz", "Kurzy")
        self.assertEqual(len(kurzy), 0)
        vytvor_kurz("Test Kurz", "Popis", 1000, lektor)
        self.assertEqual(len(kurzy), 1)
        self.assertEqual(kurzy[0].nazev, "Test Kurz")
        self.assertEqual(kurzy[0].lektor.jmeno, "Lektor pro Kurz")

    def test_prihlas_ucastnika_na_kurz(self):
        """Testuje přihlášení účastníka na kurz."""
        lektor = vytvor_lektora("Lektor", "l@l.cz", "Vše")
        kurz = vytvor_kurz("Můj Kurz", "Info", 2500, lektor)

        self.assertEqual(len(ucastnici), 0)
        self.assertEqual(len(faktury), 0)

        prihlas_ucastnika_na_kurz("Test Ucastnik", "ucastnik@test.com", "Můj Kurz")

        self.assertEqual(len(ucastnici), 1)
        self.assertEqual(len(faktury), 1)
        self.assertEqual(ucastnici[0].jmeno, "Test Ucastnik")
        self.assertEqual(len(ucastnici[0].kurzy), 1)
        self.assertEqual(ucastnici[0].kurzy[0].nazev, "Můj Kurz")
        self.assertEqual(faktury[0].ucastnik.jmeno, "Test Ucastnik")
        self.assertEqual(faktury[0].castka, 2500)

    def test_prihlas_na_neexistujici_kurz(self):
        """Testuje pokus o přihlášení na kurz, který neexistuje."""
        prihlas_ucastnika_na_kurz("Duch", "duch@email.com", "Neexistující Kurz")
        self.assertEqual(len(ucastnici), 0)
        self.assertEqual(len(faktury), 0)

if __name__ == '__main__':
    unittest.main()
