from flask import Blueprint, render_template, request

users_blueprint = Blueprint("users", __name__)


@users_blueprint.route("")
def users():
    users = [
        "Alex",
        "Maria",
        "John"
    ]

    return render_template(
        "users.html",
        users=users
    )

@users_blueprint.route("/<username>")
def user(username):
    user = {
        "name": username,
        "age": 25,
        "is_admin": True
    }

    return render_template(
        "user.html",
        user=user
    )

@users_blueprint.route("/<first_name>/<last_name>")
def user_full(first_name, last_name):
    return f"User: {first_name} {last_name}. Cookies {request.url}!"

