import csv
lista_RAPORTY = []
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

def policz_wskazniki(sciezka, region=None):
    dane = wczytaj_zamowienia(sciezka) 
    if region is not None:
        dane = [wiersz for wiersz in dane if wiersz["region"] == region]    
    liczba_zamowien = len(dane)
    przychod = sum(wiersz["przychod"] for wiersz in dane)
    koszt = sum(wiersz["koszt"] for wiersz in dane)
    if przychod == 0:
        marza = 0.0
    else:
        marza = round((przychod - koszt) / przychod, 4)     
    return {
        "region": region,
        "liczba_zamowien": liczba_zamowien,
        "przychod": przychod,
        "koszt": koszt,
        "marza": marza
    }

def zapisz_raport(rok, region):
    lista_RAPORTY.append({"rok": rok, "region": region})

def raporty_roku(rok):
    return [r for r in lista_RAPORTY if r["rok"] == rok]

def zestawienie_regionow(sciezka):
    regiony = dostepne_regiony(sciezka)
    wyniki = [policz_wskazniki(sciezka, r) for r in sorted(regiony)]
    return wyniki