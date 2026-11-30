import json
from pathlib import Path


class Obstlager():
    def __init__(self) -> None:
        # mein Dictionary
        self.lager = {
            "Apfel": 18,
            "Banane": 24,
            "Kiwi": 10,
            "Mango": 99
        }
   
    def menu(self):
        print(" ============ WARENLAGER =========")
        print(" Alle Produkte anzeigen        - a")
        print(" Produkt hinzufügen            - h")
        print(" Produkt verkaufen             - v")
        print(" Gesamtbestand berechnen       - b")
        print(" Programm beenden              - q")
        _auswahl = str(input("\n Ihre Auswahl ?"))
        print("Ihre Auswahl war:", _auswahl)
        return _auswahl


# --- main -----
obstlager = Obstlager()
datei = Path(__file__).resolve().parent / "obstlager.json"
if datei.exists():
    with open(datei, "r", encoding="utf-8") as f:  # zum Lesen öffnen
        obstlager.lager = json.load(f)  # Dateiinhalt in unseren Dictionary kopieren
else:
    print(" Datei nicht gefunden ")

while True:
    auswahl = obstlager.menu()
    if auswahl == "a":
        # 2c
        print("Aktueller Warenbestand")
        for schluessel, wert in obstlager.lager.items():
            print(schluessel, ": ", wert)
    elif auswahl == "h":
        # 2a, b
        # lager["Erdbeeren"] = 20
        # print("Erdbeeren", lager["Erdbeeren"])
        sorte = str(input("Was wird hinzugefügt? "))
        anz_sorte = int(input("Wieviele? "))
        obstlager.lager[sorte] = anz_sorte

    elif auswahl == "v":
        verkauf = str(input("Was wird verkauft? "))
        anz_verkauf = int(input("Wieviele? "))
        obstlager.lager[verkauf] -= anz_verkauf

    elif auswahl == "q":
        print("Programm wird beendet q")
        # Dictionary in JSON Datei speichern
        print(" speichere Daten in ", datei)
        with open(datei, "w", encoding="utf-8") as f:
            json.dump(obstlager.lager, f, indent=4, ensure_ascii=False)
        exit()

    else:
        print("Fehler: Eingabe nicht bekannt")


"""



# a) 
print(lager["Apfel"])

# b)
lager["Banane"] -= 5   # verkaufe 5
print(lager["Banane"])





# 3 Gesamtzahl
print(lager.values())
print(lager.keys())
ges_zahl = sum(lager.values())
print(f"Gesamtbestand: {ges_zahl} Stück")

# 4 Schlüssel finden
was_schluessel = input("Was wird gesucht ?")

for schluessel, wert in lager.items():
    if was_schluessel == schluessel:
        print("gefunden: ", schluessel, wert)
    
"""