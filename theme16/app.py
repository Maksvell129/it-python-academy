from flask import Flask, render_template, request
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column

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
