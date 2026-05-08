from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flasgger import Swagger

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todos.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SWAGGER"] = {"title": "Todo API", "uiversion": 3}

    db.init_app(app)
    Swagger(app)

    from .routes import todos_bp
    app.register_blueprint(todos_bp, url_prefix="/api")

    with app.app_context():
        db.create_all()

    return app
