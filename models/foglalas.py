import random
import string

class JegyFoglalás:
    def __init__(self, jarat, utazo_neve, datum):
        self._pnr = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        self._jarat = jarat
        self._utazo_neve = utazo_neve
        self._datum = datum

    @property
    def pnr(self):
        return self._pnr

    @property
    def megjelenites(self):
        return f"PNR: {self._pnr} | Utas: {self._utazo_neve} | Járat: {self._jarat.jaratszam} | Dátum: {self._datum}"
    
    @property
    def utazo_neve(self): return self._utazo_neve
    
    @property
    def jaratszam(self): return self._jarat.jaratszam