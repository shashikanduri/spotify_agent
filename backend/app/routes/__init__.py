from flask import Flask
from .auth import auth_bp
from .chat import chat_bp

def register_routes(app: Flask):
    app.register_blueprint(auth_bp)
    app.register_blueprint(chat_bp)
