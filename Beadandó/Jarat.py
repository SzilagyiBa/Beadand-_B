from abc import ABC, abstractmethod
from datetime import datetime


class Jarat(ABC):
    def __init__(self, jaratszam: str, celallomas: str, jegyar: float, indulas: datetime, ferohely: int):
        self.__jaratszam = jaratszam
        self.__celallomas = celallomas
        self.__jegyar = jegyar
        self.__indulas = indulas
        self.__ferohely = ferohely
        self.__foglalt_helyek = 0

    # --- Getterek ---
    @property
    def jaratszam(self) -> str:
        return self.__jaratszam

    @property
    def celallomas(self) -> str:
        return self.__celallomas

    @property
    def jegyar(self) -> float:
        return self.__jegyar

    @property
    def indulas(self) -> datetime:
        return self.__indulas

    @property
    def ferohely(self) -> int:
        return self.__ferohely

    @property
    def foglalt_helyek(self) -> int:
        return self.__foglalt_helyek

    @property
    def szabad_helyek(self) -> int:
        return self.__ferohely - self.__foglalt_helyek

    # --- Setterek ---
    @jegyar.setter
    def jegyar(self, ertek: float):
        if ertek < 0:
            raise ValueError("A jegyár nem lehet negatív!")
        self.__jegyar = ertek

    def hely_foglal(self):
        """Egy szabad helyet lefoglal."""
        if self.__foglalt_helyek >= self.__ferohely:
            raise ValueError(f"A(z) {self.__jaratszam} járaton nincs szabad hely!")
        self.__foglalt_helyek += 1

    def hely_felszabadit(self):
        """Egy foglalt helyet felszabadít."""
        if self.__foglalt_helyek <= 0:
            raise ValueError("Nincs foglalt hely a járaton!")
        self.__foglalt_helyek -= 1

    def elerheto(self) -> bool:
        """Visszaadja, hogy a járat elérhető-e foglalásra (van szabad hely és jövőbeli)."""
        return self.__foglalt_helyek < self.__ferohely and self.__indulas > datetime.now()

    @abstractmethod
    def jarat_tipus(self) -> str:
        """Visszaadja a járat típusát (absztrakt)."""
        pass

    @abstractmethod
    def ar_szamitas(self) -> float:
        """Kiszámítja a tényleges jegyárat (absztrakt)."""
        pass

    def __str__(self):
        return (
            f"[{self.jarat_tipus()}] {self.__jaratszam} | "
            f"Célállomás: {self.__celallomas} | "
            f"Indulás: {self.__indulas.strftime('%Y.%m.%d %H:%M')} | "
            f"Ár: {self.ar_szamitas():,.0f} Ft | "
            f"Szabad helyek: {self.szabad_helyek}/{self.__ferohely}"
        )
