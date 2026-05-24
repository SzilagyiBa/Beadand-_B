from datetime import datetime
from Jarat import Jarat


class BelfoldiJarat(Jarat):
    # Belföldi járatoknál fix kedvezmény érvényes
    #KEDVEZMENY_SZAZALEK = 0.10  # 10% kedvezmény

    def __init__(self, jaratszam: str, celallomas: str, jegyar: float,
                 indulas: datetime, ferohely: int, repulesi_ido_perc: int):
        super().__init__(jaratszam, celallomas, jegyar, indulas, ferohely)
        self.__repulesi_ido_perc = repulesi_ido_perc

    @property
    def repulesi_ido_perc(self) -> int:
        return self.__repulesi_ido_perc

    @repulesi_ido_perc.setter
    def repulesi_ido_perc(self, ertek: int):
        if ertek <= 0:
            raise ValueError("A repülési idő nem lehet nulla vagy negatív!")
        self.__repulesi_ido_perc = ertek

    def jarat_tipus(self) -> str:
        return "Belföldi"

    def ar_szamitas(self) -> float:
        """Belföldi járatnál 10% kedvezménnyel számolt ár."""
        return self.jegyar #* (1 - self.KEDVEZMENY_SZAZALEK)

    def __str__(self):
        alap = super().__str__()
        return f"{alap} | Repülési idő: {self.__repulesi_ido_perc} perc"
