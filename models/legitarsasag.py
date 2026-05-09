from .jarat import Jarat

class LegiTarsasag:
    def __init__(self, nev):
        self._nev = nev
        self._jaratok = []

    def jarat_hozzaadas(self, jarat):
        if isinstance(jarat, Jarat):
            self._jaratok.append(jarat)

    @property
    def jaratok(self): return self._jaratok
    
    @property
    def nev(self): return self._nev

    def jaratok_listazasa(self):
        if not self._jaratok:
            return "Nincsenek rögzített járatok."
        
        lista = [f"[{j.jaratszam}] {j.celallomas} | Típus: {j.get_tipus()} | Ár: {j.jegyar} Ft" for j in self._jaratok]
        return "\n".join(lista)