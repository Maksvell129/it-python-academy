from flask import Blueprint, render_template, request

products_blueprint = Blueprint("products", __name__)

@products_blueprint.get("")
def get_products():
    category = request.args.get("category")
    page = request.args.get("page")

    return f"Страница продуктов: {category=}, {page=}"


@products_blueprint.post("")
def create_product():
    return "Create product"


@products_blueprint.route("/<int:product_id>")
def product(product_id):
    return f"Product: {product_id}"