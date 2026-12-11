
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
app.config['SECRET_KEY'] = 'SECRET KEY'

db = SQLAlchemy(app)

migrate = Migrate(app, db)

from . import (  # noqa: E402, F401
    models,
    views,
    forms,
    error_handlers,
    cli_commands,
)

if __name__ == '__main__':
    app.run()
