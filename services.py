from datetime import datetime
from models import JegyFoglalás

class FoglalasiRendszer:
    def __init__(self, legitarsasag):
        self._legitarsasag = legitarsasag
        self._foglalasok = []

    def jegy_foglalas(self, jaratszam, nev, datum_str):
        try:
            datum = datetime.strptime(datum_str, "%Y-%m-%d")
            if datum < datetime.now():
                return "Hiba: Csak jövőbeli dátumra lehet foglalni!"
        except ValueError:
            return "Hiba: Érvénytelen dátumformátum! Helyes formátum: ÉÉÉÉ-HH-NN."

        valasztott_jarat = next((j for j in self._legitarsasag.jaratok if j.jaratszam == jaratszam), None)
        
        if not valasztott_jarat:
            return f"Hiba: A '{jaratszam}' számú járat nem létezik!"

        uj_foglalas = JegyFoglalás(valasztott_jarat, nev, datum_str)
        self._foglalasok.append(uj_foglalas)
        
        return f"Sikeres foglalás! PNR kód: {uj_foglalas.pnr}, Ár: {valasztott_jarat.jegyar} Ft"

    def jegy_torles(self, pnr_kod):
        keresett = next((f for f in self._foglalasok if f.pnr == pnr_kod.upper()), None)
        
        if keresett:
            self._foglalasok.remove(keresett)
            return f"Sikeresen lemondva: [{keresett.pnr}] - {keresett.utazo_neve} foglalása a {keresett.jaratszam} járatra."
        
        return "Hiba: Nem található ilyen foglalás a rendszerben!"

    def listazas(self):
        if not self._foglalasok:
            return "Jelenleg nincsenek aktív foglalások."
        
        return "\n".join([f.megjelenites for f in self._foglalasok])