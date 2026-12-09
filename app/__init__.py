import logging
import time
from datetime import date
from flask import Flask, g
from flask_wtf.csrf import CSRFProtect
from app.converters import RegionConverter
from .config import KONFIGURACJE
from .errors import zarejestruj_obsluge_bledow
from .services import dostepne_regiony
from .filters import zarejestruj_filtry

csrf = CSRFProtect()

def create_app(nazwa_konfiguracji="rozwojowa"):
    app = Flask(__name__)
    app.config.from_object(KONFIGURACJE[nazwa_konfiguracji])
    app.logger.setLevel(logging.INFO)

    zarejestruj_filtry(app)

    @app.context_processor
    def dane_wspolne():
        return {
            "regiony": dostepne_regiony(app.config["SCIEZKA_DANYCH"]),
            "rok_biezacy": date.today().year,
        }

    @app.before_request
    def przed_zadaniem():
        g.start = time.perf_counter()

    @app.after_request
    def po_zadaniu(response):
        czas = time.perf_counter() - g.start
        response.headers["X-Czas-Ms"] = f"{czas*1000:.2f}" 
        return response
    
    csrf.init_app(app)

    from .routes_api import api_bp
    from .routes_panel import panel_bp
    from .converters import RegionConverter

    app.url_map.converters["region"] = RegionConverter
    app.register_blueprint(panel_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(api_bp, url_prefix="/api/v2", name="api_v2")
    
    zarejestruj_obsluge_bledow(app)

    return app