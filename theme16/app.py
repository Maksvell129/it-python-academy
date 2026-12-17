from flask import Flask, render_template, request
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column

from exceptions import NotFoundError, ConflictError, InternalServerError
from routes import users_blueprint, products_blueprint

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)
migrate = Migrate(app, db)

app.register_blueprint(users_blueprint, name="users", url_prefix="/users")
app.register_blueprint(products_blueprint, name="products", url_prefix="/products")


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column(unique=True)
    country_code: Mapped[str] = mapped_column(nullable=True)
    clean_phone: Mapped[int] = mapped_column(nullable=True)


@app.errorhandler(NotFoundError)
def page_not_found(e):
    return render_template("404.html", e=e), NotFoundError.status_code

@app.errorhandler(ConflictError)
def conflict(e):
    return render_template("409.html", e=e), ConflictError.status_code

@app.errorhandler(InternalServerError)
def internal_server_error(e):
    return render_template("500.html", e=e), InternalServerError.status_code


@app.route("/")
def index():
    name = "Alex"
    age = 16
    is_admin = False
    return render_template("index.html", name=name, age=age, is_admin=is_admin)


@app.route("/about")
def about():
    return "О Нас: что-то крутое!"


@app.route("/contacts")
def contacts():
    return "Наши контакты:\nemail@gmail.com\n+375292888888"


@app.route("/api/user")
def user_api():
    return {
        "id": 1,
        "name": "Alex"
    }
