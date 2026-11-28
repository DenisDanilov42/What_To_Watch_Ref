# opinions_app/__init__.py
from flask import Flask, render_template
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from settings import Config

conf = Config()
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = conf.SQLALCHEMY_DATABASE_URI
app.config['SECRET_KEY'] = conf.SECRET_KEY
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Импорты модулей приложения — САМЫМИ ПОСЛЕДНИМИ!
from . import models, views, forms, cli_commands, error_handlers