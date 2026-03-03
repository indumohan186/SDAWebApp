from flask import Flask
import os

#Flask is the core object that, Receives HTTP requests, Routes URLs, Returns responses
#Flask acts as the web server engine for your application.

def create_app():
    root_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    app = Flask(__name__, template_folder = os.path.join(root_path,"templates"))

    from app.routes import main
    app.register_blueprint(main)

    return app