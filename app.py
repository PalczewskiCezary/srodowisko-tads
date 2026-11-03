from flask import Flask, request, abort, jsonify
from services import dostepne_regiony, policz_wskazniki

app = Flask(__name__)
SCIEZKA_DANYCH = "dane/zamowienia.csv"
@app.route("/")
def index():
    return "<p>Panel wskaźników</p>"
@app.route("/kpi")
def kpi_html():
    region = request.args.get("region")
    regiony = dostepne_regiony(SCIEZKA_DANYCH)
    if region is not None and region not in regiony:
        abort(404, description=f"Nieznany region: {region}")
    wyniki = policz_wskazniki(SCIEZKA_DANYCH, region)
    return f"<h1>Wskaźniki: {region}</h1><p>Marża: {wyniki['marza']:.2%}</p>"
@app.route("/api/kpi")
def kpi_json():
    region = request.args.get("region")
    
    regiony = dostepne_regiony(SCIEZKA_DANYCH)
    if region is not None and region not in regiony:
        abort(404, description=f"Nieznany region: {region}")
        
    wyniki = policz_wskazniki(SCIEZKA_DANYCH, region)
    
    return jsonify(wyniki)