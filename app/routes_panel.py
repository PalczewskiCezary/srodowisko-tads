from flask import Blueprint, request, abort, current_app
from .services import dostepne_regiony, policz_wskazniki

panel_bp = Blueprint('panel', __name__)

@panel_bp.route("/")
def index():
    return "<p>Panel wskaźników</p>"

@panel_bp.route("/kpi")
def kpi_html():
    region = request.args.get("region")
    sciezka = current_app.config["SCIEZKA_DANYCH"]
    regiony = dostepne_regiony(sciezka)   
    if region is not None and region not in regiony:
        abort(404, description=f"Nieznany region: {region}")      
    wyniki = policz_wskazniki(sciezka, region)
    current_app.logger.info("Obliczono wskaźniki dla regionu %s", wyniki["region"])
    return f"<h1>Wskaźniki: {region}</h1><p>Marża: {wyniki['marza']:.2%}</p>"