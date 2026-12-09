import csv
import io
_RAPORTY = []
def wczytaj_zamowienia(sciezka):
    dane = []
    with open(sciezka, encoding="utf-8", newline="") as plik:
        czytnik = csv.DictReader(plik)
        for wiersz in czytnik:
            dane.append({
                "region": wiersz["region"],
                "przychod": float(wiersz["przychod"]),
                "koszt": float(wiersz["koszt"])
            })
    return dane

def dostepne_regiony(sciezka):
    dane = wczytaj_zamowienia(sciezka)
    regiony = {wiersz["region"] for wiersz in dane}
    return sorted(list(regiony))

def policz_wskazniki(sciezka, region=None, rok=None):
    with open(sciezka, encoding="utf-8-sig", newline="") as plik:
        zamowienia = list(csv.DictReader(plik))

    if region:
        zamowienia = [z for z in zamowienia if z["region"] == region]
    if rok is not None:
        zamowienia = [z for z in zamowienia if z["data"].startswith(str(rok))]

    przychod = sum(float(z["przychod"]) for z in zamowienia)
    koszt = sum(float(z["koszt"]) for z in zamowienia)
    marza = (przychod - koszt) / przychod if przychod else 0.0

    return {
        "region": region or "wszystkie",
        "przychod": przychod,
        "koszt": koszt,
        "marza": marza,
        "liczba_zamowien": len(zamowienia),
    }

def zapisz_raport(rok, region, uwagi=""):
    _RAPORTY.append({"rok": int(rok), "region": region, "uwagi": uwagi})


def wykaz_raportow():
    return list(_RAPORTY)


def raporty_roku(rok):
    return [r for r in _RAPORTY if r["rok"] == int(rok)]

def zestawienie_regionow(sciezka):
    regiony = dostepne_regiony(sciezka)
    wyniki = [policz_wskazniki(sciezka, r) for r in sorted(regiony)]
    return wyniki

def wczytaj_zbior(strumien):
    tekst = strumien.read().decode("utf-8")
    czytnik = csv.DictReader(io.StringIO(tekst))
    kolumny = set(czytnik.fieldnames or [])
    wymagane = {"data", "region", "przychod", "koszt"}
    brakujace = sorted(wymagane - kolumny)
    if brakujace:
        raise ValueError(f"brak kolumn: {', '.join(brakujace)}")
    return sum(1 for _ in czytnik)