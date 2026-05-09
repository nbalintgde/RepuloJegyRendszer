from models import LegiTarsasag, BelfoldiJarat, NemzetkoziJarat
from services import FoglalasiRendszer

def rendszer_inicializalasa():
    legitarsasag = LegiTarsasag("SkyLink Airlines")
    
    legitarsasag.jarat_hozzaadas(BelfoldiJarat("B100", "Budapest - Debrecen", 15000))
    legitarsasag.jarat_hozzaadas(BelfoldiJarat("B110", "Budapest - Sárvár", 20000))
    legitarsasag.jarat_hozzaadas(NemzetkoziJarat("N200", "Budapest - Párizs", 55000))
    legitarsasag.jarat_hozzaadas(NemzetkoziJarat("N300", "Budapest - Róma", 60000))
    
    szerviz = FoglalasiRendszer(legitarsasag)
    
    szerviz.jegy_foglalas("B100", "Kovács János", "2026-06-10")
    szerviz.jegy_foglalas("B100", "Nagy Petra", "2026-06-11")
    szerviz.jegy_foglalas("B110", "Kiss Anna", "2026-06-11")
    szerviz.jegy_foglalas("N200", "Kiss László", "2026-07-20")
    szerviz.jegy_foglalas("N200", "Szabó Éva", "2026-07-21")
    szerviz.jegy_foglalas("N300", "Tóth Gábor", "2026-08-05")
    szerviz.jegy_foglalas("N300", "Molnár Anna", "2026-08-06")
    
    return legitarsasag, szerviz

def main():
    legitarsasag, szerviz = rendszer_inicializalasa()

    while True:
        print(f"\n=== {legitarsasag.nev} - Repülőjegy Foglalási Rendszer ===")
        print("1. Jegy foglalása")
        print("2. Foglalás lemondása")
        print("3. Foglalások listázása")
        print("4. Kilépés")
        
        valasztas = input("\nKérem, válasszon egy menüpontot (1-4): ")

        if valasztas == "1":
            print("\nElérhető járatok:")
            print("\n" + legitarsasag.jaratok_listazasa())
            
            jaratszam = input("\nAdja meg a járatszámot: ")
            nev = input("Adja meg az utas nevét: ")
            datum = input("Adja meg a dátumot (ÉÉÉÉ-HH-NN): ")

            print("\n" + szerviz.jegy_foglalas(jaratszam, nev, datum))

        elif valasztas == "2":
            print("\nAktuális foglalások:")
            print("\n" + szerviz.listazas())
            
            pnr = input("\nAdja meg a törölni kívánt PNR kódot: ").strip().upper()
            print("\n" + szerviz.jegy_torles(pnr))

        elif valasztas == "3":
            print("\n--- Aktuális Foglalások ---")
            print("\n" + szerviz.listazas())

        elif valasztas == "4":
            print("Kilépés a rendszerből. Köszönjük!")
            break
        else:
            print("Hiba: Érvénytelen választás! Kérjük, 1 és 4 közötti számot adjon meg.")

if __name__ == "__main__":
    main()