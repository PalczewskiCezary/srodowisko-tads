from flask import request, abort

def parametr_int(nazwa, minimum, maksimum):
    wartosc_str = request.args.get(nazwa)
    if wartosc_str is None:
        abort(400, description=f"Brak parametru {nazwa}")
        
    try:
        wartosc = int(wartosc_str)
    except ValueError:
        abort(400, description=f"Parametr {nazwa} nie jest liczbą")
        
    if not (minimum <= wartosc <= maksimum):
        abort(422, description=f"Parametr {nazwa} poza zakresem {minimum}-{maksimum}")
        
    return wartosc