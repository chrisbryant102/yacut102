from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

app = Flask(__name__)
app.config.from_object('yacut.config.Config')

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from yacut import views
from yacut import api_views
from yacut import error_handlers
