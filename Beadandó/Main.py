import sys
import os
from datetime import datetime

# Saját modulok importálása
from Jarat import Jarat
from BelfoldiJarat import BelfoldiJarat
from NemzetkoziJarat import NemzetkoziJarat
from LegiTarsasag import LegiTarsasag
from JegyFoglalas import JegyFoglalas


# ─────────────────────────────────────────────
#  Előkészítés: adatok betöltése induláskor
# ─────────────────────────────────────────────

def adatok_betoltese() -> tuple[LegiTarsasag, list[JegyFoglalas]]:
    """Létrehozza az előre beállított légitársaságot, járatokat és foglalásokat."""

    # Légitársaság
    wizz = LegiTarsasag("Wizz Air Hungary", "W6")

    # Járatok létrehozása
    j1 = BelfoldiJarat(
        jaratszam="W6-101",
        celallomas="Debrecen",
        jegyar=18000,
        indulas=datetime(2026, 8, 15, 9, 30),
        ferohely=10,
        repulesi_ido_perc=55
    )
    j2 = BelfoldiJarat(
        jaratszam="W6-102",
        celallomas="Pécs",
        jegyar=15000,
        indulas=datetime(2026, 9, 1, 14, 0),
        ferohely=8,
        repulesi_ido_perc=45
    )
    j3 = NemzetkoziJarat(
        jaratszam="W6-301",
        celallomas="London Luton",
        jegyar=42000,
        indulas=datetime(2026, 8, 20, 6, 45),
        ferohely=12,
        celorszag="Egyesült Királyság",
        viza_koteles=False
    )

    wizz.jarat_hozzaadasa(j1)
    wizz.jarat_hozzaadasa(j2)
    wizz.jarat_hozzaadasa(j3)

    # Előre betöltött foglalások
    foglalasok: list[JegyFoglalas] = []
    elofoglalasok = [
        ("Kovács Péter",   j1),
        ("Nagy Anna",      j1),
        ("Szabó László",   j1),
        ("Tóth Mária",     j3),
        ("Horváth Gábor",  j3),
        ("Fekete Eszter",  j2),
    ]

    for nev, jarat in elofoglalasok:
        try:
            f = JegyFoglalas(nev, jarat)
            foglalasok.append(f)
        except ValueError as e:
            print(f"[FIGYELMEZTETÉS] Nem sikerült foglalást létrehozni ({nev}): {e}")

    return wizz, foglalasok


# ─────────────────────────────────────────────
#  Felhasználói interfész segédfüggvények
# ─────────────────────────────────────────────

ELVALASZTO = "─" * 60

def fejlec(cim: str):
    print(f"\n{ELVALASZTO}")
    print(f"  {cim}")
    print(ELVALASZTO)

def menu_kiiras():
    fejlec("*** REPULOJEGY FOGLALASI RENDSZER ***")
    print("  1. Jegy foglalása")
    print("  2. Foglalás lemondása")
    print("  3. Foglalások listázása")
    print("  4. Elérhető járatok listázása")
    print("  0. Kilépés")
    print(ELVALASZTO)


# ─────────────────────────────────────────────
#  Főbb műveletek
# ─────────────────────────────────────────────

def jegy_foglalas(legitarsasag: LegiTarsasag, foglalasok: list[JegyFoglalas]):
    fejlec("JEGY FOGLALÁSA")

    elerheto = legitarsasag.elerheto_jaratok()
    if not elerheto:
        print("  [INFO] Jelenleg nincs elerheto jarat foglalasra.")
        return

    print("  Elérhető járatok:")
    for i, jarat in enumerate(elerheto, 1):
        print(f"  {i}. {jarat}")

    # Járat kiválasztása
    try:
        valasztas = int(input("\n  Adja meg a járat sorszámát: ").strip())
        if not (1 <= valasztas <= len(elerheto)):
            print("  [HIBA] Ervenytelen sorszam!")
            return
        kivalasztott_jarat = elerheto[valasztas - 1]
    except ValueError:
        print("  [HIBA] Csak szamot adjon meg!")
        return

    # Utas neve
    utas_nev = input("  Adja meg az utas nevét: ").strip()

    # Foglalás létrehozása
    try:
        foglalas = JegyFoglalas(utas_nev, kivalasztott_jarat)
        foglalasok.append(foglalas)
        print(f"\n  [OK] Sikeres foglalas!")
        print(f"  {foglalas}")
    except (ValueError, TypeError) as e:
        print(f"  [HIBA] Hiba a foglalas soran: {e}")


def foglalas_lemondas(foglalasok: list[JegyFoglalas]):
    fejlec("FOGLALÁS LEMONDÁSA")

    aktiv = [f for f in foglalasok if f.aktiv]
    if not aktiv:
        print("  [INFO] Nincs aktiv foglalas, amit le lehetne mondani.")
        return

    print("  Aktív foglalások:")
    for i, f in enumerate(aktiv, 1):
        print(f"  {i}. {f}")

    try:
        valasztas = int(input("\n  Adja meg a lemondandó foglalás sorszámát: ").strip())
        if not (1 <= valasztas <= len(aktiv)):
            print("  [HIBA] Ervenytelen sorszam!")
            return
        kivalasztott = aktiv[valasztas - 1]
    except ValueError:
        print("  [HIBA] Csak szamot adjon meg!")
        return

    megerosites = input(
        f"  Biztosan lemondja a(z) {kivalasztott.foglalas_id} foglalást? (i/n): "
    ).strip().lower()

    if megerosites == "i":
        try:
            kivalasztott.lemondas()
        except ValueError as e:
            print(f"  [HIBA] {e}")
    else:
        print("  [INFO] Lemondas megszakitva.")


def foglalasok_listazasa(foglalasok: list[JegyFoglalas]):
    fejlec("ÖSSZES FOGLALÁS")

    if not foglalasok:
        print("  [INFO] Meg nincs egyetlen foglalas sem.")
        return

    aktiv_db = sum(1 for f in foglalasok if f.aktiv)
    lemondott_db = len(foglalasok) - aktiv_db
    ossz_bevetel = sum(f.ar for f in foglalasok if f.aktiv)

    print(f"  Összes foglalás: {len(foglalasok)} db  |  "
          f"Aktív: {aktiv_db}  |  Lemondott: {lemondott_db}")
    print(f"  Aktív foglalások bevétele: {ossz_bevetel:,.0f} Ft")
    print(ELVALASZTO)

    for f in foglalasok:
        print(f"  {f}")


def elerheto_jaratok_listazasa(legitarsasag: LegiTarsasag):
    fejlec(f"ELÉRHETŐ JÁRATOK – {legitarsasag.nev}")

    elerheto = legitarsasag.elerheto_jaratok()
    if not elerheto:
        print("  [INFO] Jelenleg nincs elerheto jarat.")
        return

    for i, jarat in enumerate(elerheto, 1):
        print(f"  {i}. {jarat}")


# ─────────────────────────────────────────────
#  Belépési pont
# ─────────────────────────────────────────────

def main():
    print("\n  Rendszer inicializálása, adatok betöltése...")
    legitarsasag, foglalasok = adatok_betoltese()
    print(f"  [OK] {legitarsasag}")
    print(f"  [OK] {len(foglalasok)} elore betoltott foglalas kesz.")

    while True:
        menu_kiiras()
        valasztas = input("  Válasszon menüpontot (0–4): ").strip()

        if valasztas == "1":
            jegy_foglalas(legitarsasag, foglalasok)
        elif valasztas == "2":
            foglalas_lemondas(foglalasok)
        elif valasztas == "3":
            foglalasok_listazasa(foglalasok)
        elif valasztas == "4":
            elerheto_jaratok_listazasa(legitarsasag)
        elif valasztas == "0":
            print("\n  Viszontlatasra! A rendszer lealllt.\n")
            sys.exit(0)
        else:
            print("  [HIBA] Ervenytelen menupontot adott meg! Kerem, 0 es 4 kozotti szamot adjon meg.")

        input("\n  [Enter] a folytatáshoz...")


if __name__ == "__main__":
    main()
