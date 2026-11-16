from flask import Blueprint, flash, request, abort, current_app, render_template, redirect, url_for
from .services import dostepne_regiony, policz_wskazniki, zestawienie_regionow, zapisz_raport, raporty_roku
import datetime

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
    zestawienie = zestawienie_regionow(sciezka)
    return render_template("panel.html", wskazniki=wyniki, zestawienie=zestawienie, dzisiaj=datetime.date.today())

@panel_bp.route("/regiony/<region:kod>")
def region(kod):
    sciezka = current_app.config["SCIEZKA_DANYCH"]
    regiony = dostepne_regiony(sciezka)
    
    if kod not in regiony:
        abort(404, description=f"Nieznany region: {kod}")
        
    wyniki = policz_wskazniki(sciezka, kod)
    zestawienie = zestawienie_regionow(sciezka)
    return render_template("panel.html", wskazniki=wyniki, zestawienie=zestawienie, dzisiaj=datetime.date.today())

@panel_bp.get("/raporty/", defaults={"rok": ROK_DOMYSLNY})
@panel_bp.get("/raporty/<int(min=2020, max=2030):rok>")
def raport(rok):
    raporty = raporty_roku(rok)
    return render_template("report.html", rok=rok, zapisane=raporty)

@panel_bp.route("/raporty/nowy", methods=["GET", "POST"])
def nowy_raport():
    if request.method == "GET":
        return render_template("nowy_raport.html")
    rok = request.form.get("rok", type=int)
    region = request.form.get("region")
    regiony = dostepne_regiony(current_app.config["SCIEZKA_DANYCH"]) 
    if rok is None or region not in regiony:
        abort(400, description="Niepoprawne dane formularza")      
    if not (2020 <= rok <= 2030):
        abort(422, description="Rok poza zakresem 2020-2030")  
    zapisz_raport(rok, region)
    flash(f"Raport za rok {rok} został zapisany", "sukces")
    return redirect(url_for("panel.raport", rok=rok), 303)

@panel_bp.route("/stary-panel")
def stary_panel():
    return redirect(url_for("panel.kpi"), 301)