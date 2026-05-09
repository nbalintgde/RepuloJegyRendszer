from abc import ABC, abstractmethod

class Jarat(ABC):
    def __init__(self, jaratszam, celallomas, jegyar):
        self._jaratszam = jaratszam
        self._celallomas = celallomas
        self._jegyar = jegyar

    @property
    def jaratszam(self): return self._jaratszam

    @property
    def celallomas(self): return self._celallomas

    @property
    def jegyar(self): return self._jegyar

    @abstractmethod
    def get_tipus(self): pass

class BelfoldiJarat(Jarat):
    def get_tipus(self): return "Belföldi"

class NemzetkoziJarat(Jarat):
    def get_tipus(self): return "Nemzetközi"