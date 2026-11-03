import logging
from flask import Flask, app

from app.converters import RegionConverter
from .config import KONFIGURACJE

def create_app(nazwa_konfiguracji="rozwojowa"):
    app = Flask(__name__)
    app.config.from_object(KONFIGURACJE[nazwa_konfiguracji])
    app.logger.setLevel(logging.INFO)
    
    from .routes_api import api_bp
    from .routes_panel import panel_bp
    from .converters import RegionConverter
    app.url_map.converters["region"] = RegionConverter
    app.register_blueprint(panel_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    return app