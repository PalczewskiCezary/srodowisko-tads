from flask import Blueprint, request, abort, current_app
from .services import dostepne_regiony, policz_wskazniki, zapisz_raport
from .services import raporty_roku
from flask import redirect, url_for

ROK_DOMYSLNY = 2026
panel_bp = Blueprint('panel', __name__)

@panel_bp.route("/")
def index():
    return "<p>Panel wskaźników</p>"

@panel_bp.route("/kpi")
def kpi():
    region = request.args.get("region")
    sciezka = current_app.config["SCIEZKA_DANYCH"]
    regiony = dostepne_regiony(sciezka)   
    if region is not None and region not in regiony:
        abort(404, description=f"Nieznany region: {region}")      
    wyniki = policz_wskazniki(sciezka, region)
    current_app.logger.info("Obliczono wskaźniki dla regionu %s", wyniki["region"])
    return f"<h1>Wskaźniki: {region}</h1><p>Marża: {wyniki['marza']:.2%}</p>"

@panel_bp.route("/regiony/<region:kod>")
def region(kod):
    regiony = dostepne_regiony(current_app.config["SCIEZKA_DANYCH"])
    if kod not in regiony:
        abort(404, description=f"Nieznany region: {kod}")
    wyniki = policz_wskazniki(current_app.config["SCIEZKA_DANYCH"], kod)
    liczba = wyniki["liczba_zamowien"]
    return f"<h1>Region {kod}</h1><p>Zamówień: {liczba}</p>"

@panel_bp.get("/raporty/", defaults={"rok": ROK_DOMYSLNY})
@panel_bp.get("/raporty/<int(min=2020, max=2030):rok>")
def raport(rok):
    raporty = raporty_roku(rok)
    n = len(raporty)
    return f"<h1>Raport {rok}</h1><p>Zapisane raporty: {n}</p>"

@panel_bp.route("/raporty/nowy", methods=["GET", "POST"])
def nowy_raport():
    if request.method == "GET":
        return "Podaj dane aby zapisać raport."
    rok = request.form.get("rok", type=int)
    region = request.form.get("region")
    regiony = dostepne_regiony(current_app.config["SCIEZKA_DANYCH"]) 
    if rok is None or region not in regiony:
        abort(400, description="Niepoprawne dane formularza")      
    if not (2020 <= rok <= 2030):
        abort(422, description="Rok poza zakresem 2020-2030")  
    zapisz_raport(rok, region)
    return redirect(url_for("panel.raport", rok=rok), 303)

@panel_bp.route("/stary-panel")
def stary_panel():
    return redirect(url_for("panel.kpi"), 301)