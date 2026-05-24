from Jarat import Jarat


class LegiTarsasag:
    def __init__(self, nev: str, iata_kod: str):
        self.__nev = nev
        self.__iata_kod = iata_kod
        self.__jaratok: list[Jarat] = []

    # --- Getterek / Setterek ---
    @property
    def nev(self) -> str:
        return self.__nev

    @nev.setter
    def nev(self, ertek: str):
        if not ertek.strip():
            raise ValueError("A légitársaság neve nem lehet üres!")
        self.__nev = ertek.strip()

    @property
    def iata_kod(self) -> str:
        return self.__iata_kod

    @property
    def jaratok(self) -> list[Jarat]:
        return list(self.__jaratok)  # másolat, hogy kívülről ne módosíthassák

    # --- Metódusok ---
    def jarat_hozzaadasa(self, jarat: Jarat):
        """Hozzáad egy járatot a légitársaság járataihoz."""
        if not isinstance(jarat, Jarat):
            raise TypeError("Csak Jarat típusú objektum adható hozzá!")
        for meglevo in self.__jaratok:
            if meglevo.jaratszam == jarat.jaratszam:
                raise ValueError(f"A(z) '{jarat.jaratszam}' járatszám már létezik!")
        self.__jaratok.append(jarat)
        print(f"[OK] Jarat hozzaadva: {jarat.jaratszam} -> {jarat.celallomas}")

    def jarat_torlese(self, jaratszam: str):
        """Eltávolít egy járatot járatszám alapján."""
        for jarat in self.__jaratok:
            if jarat.jaratszam == jaratszam:
                self.__jaratok.remove(jarat)
                print(f"[OK] Jarat torolve: {jaratszam}")
                return
        raise ValueError(f"Nem található járat ezzel a számmal: {jaratszam}")

    def jarat_kereses(self, jaratszam: str) -> Jarat:
        """Visszaadja a megadott járatszámú járatot, vagy hibát dob."""
        for jarat in self.__jaratok:
            if jarat.jaratszam == jaratszam:
                return jarat
        raise ValueError(f"Nem található járat ezzel a számmal: {jaratszam}")

    def elerheto_jaratok(self) -> list[Jarat]:
        """Visszaadja az összes foglalható járatot."""
        return [j for j in self.__jaratok if j.elerheto()]

    def __str__(self):
        return (
            f"[REPULO] Légitársaság: {self.__nev} ({self.__iata_kod}) | "
            f"Járatok száma: {len(self.__jaratok)}"
        )
