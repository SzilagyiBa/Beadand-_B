from datetime import datetime
from Jarat import Jarat


class JegyFoglalas:
    _foglalas_szamlalo = 1  # osztályszintű számláló az egyedi azonosítókhoz

    def __init__(self, utas_nev: str, jarat: Jarat, foglalas_datum: datetime = None):
        self.__foglalas_id = f"FOG-{JegyFoglalas._foglalas_szamlalo:04d}"
        JegyFoglalas._foglalas_szamlalo += 1

        self.__utas_nev = self.__validalt_nev(utas_nev)
        self.__jarat = self.__validalt_jarat(jarat)
        self.__foglalas_datum = foglalas_datum or datetime.now()
        self.__aktiv = True
        self.__ar = jarat.ar_szamitas()

        # Hely lefoglalása a járaton
        self.__jarat.hely_foglal()

    # --- Validációs segédmetódusok ---
    @staticmethod
    def __validalt_nev(nev: str) -> str:
        if not nev or not nev.strip():
            raise ValueError("Az utas neve nem lehet üres!")
        if len(nev.strip()) < 3:
            raise ValueError("Az utas neve legalább 3 karakter hosszú legyen!")
        return nev.strip()

    @staticmethod
    def __validalt_jarat(jarat: Jarat) -> Jarat:
        if not isinstance(jarat, Jarat):
            raise TypeError("Érvénytelen járat objektum!")
        if not jarat.elerheto():
            raise ValueError(
                f"A(z) {jarat.jaratszam} járat nem elérhető foglalásra "
                f"(nincs szabad hely vagy már elindult)!"
            )
        return jarat

    # --- Getterek ---
    @property
    def foglalas_id(self) -> str:
        return self.__foglalas_id

    @property
    def utas_nev(self) -> str:
        return self.__utas_nev

    @property
    def jarat(self) -> Jarat:
        return self.__jarat

    @property
    def foglalas_datum(self) -> datetime:
        return self.__foglalas_datum

    @property
    def aktiv(self) -> bool:
        return self.__aktiv

    @property
    def ar(self) -> float:
        return self.__ar

    # --- Metódusok ---
    def lemondas(self):
        """Lemondja a foglalást, ha még aktív."""
        if not self.__aktiv:
            raise ValueError(f"A(z) {self.__foglalas_id} foglalás már le van mondva!")
        self.__aktiv = False
        self.__jarat.hely_felszabadit()
        print(f"[OK] Foglalas sikeresen lemondva: {self.__foglalas_id}")

    def __str__(self):
        allapot = "[AKTIV]" if self.__aktiv else "[LEMONDVA]"
        return (
            f"Foglalás ID: {self.__foglalas_id} | "
            f"Utas: {self.__utas_nev} | "
            f"Járat: {self.__jarat.jaratszam} → {self.__jarat.celallomas} | "
            f"Indulás: {self.__jarat.indulas.strftime('%Y.%m.%d %H:%M')} | "
            f"Ár: {self.__ar:,.0f} Ft | "
            f"Állapot: {allapot}"
        )
