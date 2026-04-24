from flask import Flask, url_for
from flask_cors import CORS

from config import Config
from spotipy import SpotifyOAuth


# app factory pattern - create flask app and set configs
def create_app():
    
    app = Flask(__name__)
    CORS(
        app,
        origins=['*'],
        methods=["GET", "POST", "OPTIONS"],
        supports_credentials=True
    )

    # register blueprints
    from .routes import register_routes
    register_routes(app)

    # set configs
    app.config.from_object(Config())
    
    # set spotify oauth
    with app.app_context():
        app.config['SP_OAUTH'] = SpotifyOAuth(
            client_id = app.config['CLIENT_ID'],
            client_secret = app.config['CLIENT_SECRET'],
            redirect_uri = "http://127.0.0.1:5001/callback",
            scope = app.config['SPOTIFY_SCOPES']
        )

    return app
