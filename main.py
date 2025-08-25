# Hlavní soubor aplikace
from models.kurz import Kurz
from models.lektor import Lektor
from models.ucastnik import Ucastnik
from models.faktura import Faktura

# "Databáze" v paměti
kurzy = []
lektori = []
ucastnici = []
faktury = []

def vytvor_lektora(jmeno, email, specializace):
    """Vytvoří nového lektora a přidá ho do seznamu."""
    lektor = Lektor(jmeno, email, specializace)
    lektori.append(lektor)
    return lektor

def zobraz_lektory():
    """Zobrazí všechny lektory."""
    print("\n--- Seznam lektorů ---")
    if not lektori:
        print("Žádní lektoři nebyli nalezeni.")
    for i, lektor in enumerate(lektori, 1):
        print(f"{i}. {lektor}")
    print("----------------------\n")
    return lektori

def vytvor_kurz(nazev, popis, cena, lektor):
    """Vytvoří nový kurz a přidá ho do seznamu."""
    kurz = Kurz(nazev, popis, cena, lektor)
    kurzy.append(kurz)
    print(f"\nKurz '{nazev}' byl úspěšně vytvořen.")
    return kurz

def zobraz_kurzy():
    """Zobrazí všechny dostupné kurzy."""
    print("\n--- Seznam všech kurzů ---")
    if not kurzy:
        print("Zatím nebyly vytvořeny žádné kurzy.")
    for kurz in kurzy:
        print(kurz)
    print("--------------------------\n")

def prihlas_ucastnika_na_kurz(jmeno_ucastnika, email_ucastnika, nazev_kurzu):
    """Přihlásí účastníka na kurz a vystaví fakturu."""
    kurz_k_prihlaseni = next((k for k in kurzy if k.nazev.lower() == nazev_kurzu.lower()), None)

    if not kurz_k_prihlaseni:
        print(f"\nChyba: Kurz s názvem '{nazev_kurzu}' nebyl nalezen.")
        return

    ucastnik = next((u for u in ucastnici if u.email.lower() == email_ucastnika.lower()), None)

    if not ucastnik:
        ucastnik = Ucastnik(jmeno_ucastnika, email_ucastnika)
        ucastnici.append(ucastnik)

    ucastnik.prihlas_do_kurzu(kurz_k_prihlaseni)
    nova_faktura = Faktura(ucastnik, kurz_k_prihlaseni, kurz_k_prihlaseni.cena)
    faktury.append(nova_faktura)
    print(f"\nByla vystavena faktura pro {ucastnik.jmeno} na kurz {kurz_k_prihlaseni.nazev}.")

def zobraz_ucastniky_kurzu(nazev_kurzu):
    """Zobrazí všechny účastníky daného kurzu."""
    print(f"\n--- Účastníci kurzu: {nazev_kurzu} ---")

    ucastnici_v_kurzu = [u for u in ucastnici for k in u.kurzy if k.nazev.lower() == nazev_kurzu.lower()]

    if not ucastnici_v_kurzu:
        print("Tento kurz zatím nemá žádné účastníky nebo neexistuje.")
    else:
        for u in ucastnici_v_kurzu:
            print(f"- {u.jmeno} ({u.email})")
    print("-------------------------------------\n")

def zobraz_faktury():
    """Zobrazí všechny vystavené faktury."""
    print("\n--- Přehled všech faktur ---")
    if not faktury:
        print("Nebyly vystaveny žádné faktury.")
    for f in faktury:
        print(f)
        print("---")
    print("----------------------------\n")

def main_menu():
    """Zobrazí hlavní menu a zpracuje volbu uživatele."""
    while True:
        print("\n===== HLAVNÍ MENU =====")
        print("1. Zobrazit kurzy")
        print("2. Vytvořit kurz")
        print("3. Přihlásit účastníka na kurz")
        print("4. Zobrazit účastníky kurzu")
        print("5. Zobrazit lektory")
        print("6. Zobrazit faktury")
        print("7. Konec")
        print("=======================")

        volba = input("Zadejte vaši volbu: ")

        if volba == '1':
            zobraz_kurzy()
        elif volba == '2':
            handle_vytvor_kurz()
        elif volba == '3':
            handle_prihlas_ucastnika()
        elif volba == '4':
            handle_zobraz_ucastniky()
        elif volba == '5':
            zobraz_lektory()
        elif volba == '6':
            zobraz_faktury()
        elif volba == '7':
            print("Děkujeme za použití systému. Na shledanou!")
            break
        else:
            print("Neplatná volba, zkuste to znovu.")

def handle_vytvor_kurz():
    """Zpracuje vstup pro vytvoření kurzu."""
    print("\n--- Vytvoření nového kurzu ---")
    nazev = input("Zadejte název kurzu: ")
    popis = input("Zadejte popis kurzu: ")
    while True:
        try:
            cena = float(input("Zadejte cenu kurzu: "))
            break
        except ValueError:
            print("Chyba: Cena musí být číslo.")

    dostupni_lektori = zobraz_lektory()
    if not dostupni_lektori:
        print("Nelze vytvořit kurz, nejprve musíte vytvořit lektora.")
        return

    while True:
        try:
            vyber_lektora = int(input("Vyberte číslo lektora: "))
            if 1 <= vyber_lektora <= len(dostupni_lektori):
                lektor = dostupni_lektori[vyber_lektora - 1]
                vytvor_kurz(nazev, popis, cena, lektor)
                break
            else:
                print("Neplatná volba lektora.")
        except ValueError:
            print("Chyba: Zadejte prosím číslo.")

def handle_prihlas_ucastnika():
    """Zpracuje vstup pro přihlášení účastníka."""
    print("\n--- Přihlášení účastníka na kurz ---")
    jmeno = input("Zadejte jméno účastníka: ")
    email = input("Zadejte email účastníka: ")
    nazev_kurzu = input("Zadejte název kurzu, na který se chcete přihlásit: ")
    prihlas_ucastnika_na_kurz(jmeno, email, nazev_kurzu)

def handle_zobraz_ucastniky():
    """Zpracuje vstup pro zobrazení účastníků."""
    print("\n--- Zobrazení účastníků kurzu ---")
    nazev_kurzu = input("Zadejte název kurzu: ")
    zobraz_ucastniky_kurzu(nazev_kurzu)


if __name__ == "__main__":
    # Předpřipravená data pro snazší testování
    lektor_pepa = vytvor_lektora("Pepa Novák", "pepa@email.cz", "Python")
    lektor_jana = vytvor_lektora("Jana Veselá", "jana@email.cz", "Marketing")
    vytvor_kurz("Základy Pythonu", "Naučte se základy programování v Pythonu.", 5000, lektor_pepa)

    print("\nVítejte v marketingovém systému pro správu kurzů!")
    main_menu()
