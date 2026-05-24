from datetime import datetime
from Jarat import Jarat


class NemzetkoziJarat(Jarat):
    # Nemzetközi járatoknál felár kerül felszámításra
    FELSZOLGALASI_DIJ = 5000  # fix Ft

    def __init__(self, jaratszam: str, celallomas: str, jegyar: float,
                 indulas: datetime, ferohely: int, celorszag: str, viza_koteles: bool = False):
        super().__init__(jaratszam, celallomas, jegyar, indulas, ferohely)
        self.__celorszag = celorszag
        self.__viza_koteles = viza_koteles

    @property
    def celorszag(self) -> str:
        return self.__celorszag

    @property
    def viza_koteles(self) -> bool:
        return self.__viza_koteles

    @viza_koteles.setter
    def viza_koteles(self, ertek: bool):
        self.__viza_koteles = ertek

    def jarat_tipus(self) -> str:
        return "Nemzetközi"

    def ar_szamitas(self) -> float:
        """Nemzetközi járatnál fix felszolgálási díjjal számolt ár."""
        return self.jegyar + self.FELSZOLGALASI_DIJ

    #def __str__(self):
        alap = super().__str__()
        viza_info = "Vízaköteles" if self.__viza_koteles else "Vízamentes"
        return f"{alap} | Ország: {self.__celorszag} | {viza_info}"
