from flask import Blueprint, render_template, request, redirect, url_for

from exceptions import NotFoundError, ConflictError
from services import UserService

users_blueprint = Blueprint("users", __name__)


@users_blueprint.get("")
def users():
    db_users = UserService().get_all()

    return render_template("users.html", users=db_users)


@users_blueprint.get("/create")
def create_user_get():
    return render_template("create_user.html")


@users_blueprint.post("/create")
def create_user_post():
    name = request.form["name"]
    email = request.form["email"]
    country_code = request.form["country_code"] if request.form["country_code"] else None
    clean_phone = int(request.form["clean_phone"]) if request.form["clean_phone"] else None

    UserService().create(name, email, country_code, clean_phone)

    return redirect(url_for("users.users"))


@users_blueprint.post("/<int:user_id>/delete/")
def delete_user(user_id):
    from app import db, User

    db_user = db.session.get(User, user_id)

    if db_user is None:
        raise NotFoundError("User not found")

    db.session.delete(db_user)
    db.session.commit()

    return redirect(url_for("users.users"))


@users_blueprint.get("/<int:user_id>/edit")
def edit_user_get(user_id):
    from app import db, User

    db_user = db.session.get(User, user_id)

    if db_user is None:
        raise NotFoundError("User not found")

    return render_template("user_detail.html", user=db_user)


# эмуляция put запроса
@users_blueprint.post("/<int:user_id>/edit")
def edit_user(user_id):
    from app import db, User

    db_user = db.session.get(User, user_id)

    if db_user is None:
        raise NotFoundError("User not found")

    db_user.name = request.form["name"]
    db_user.email = request.form["email"]
    db_user.country_code = request.form["country_code"] if request.form["country_code"] else None
    db_user.clean_phone = int(request.form["clean_phone"]) if request.form["clean_phone"] else None

    db.session.commit()

    return redirect(url_for("users.edit_user", user_id=db_user.id))
