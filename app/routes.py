from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Product

@Blueprint.route("/")
def index():
    products = Product.findAll()
    return render_template("index.html", products=products)

@Blueprint.route("/new", methods=["GET", "POST"])
def new():
    if request.method == "POST":
        p = Product(
            name = request.form["name"],
            price = float(request.form["price"]),
            amount = int(request.form["amount"])
        )
        p.save()
        return redirect(url_for("main.index"))
    return  render_template("form.html", product=None)

@Blueprint.route("/edit/<int:id>", methods=["GET", "POST"])
def product(id):
    p = Product.findById(id)
    if request.method == "POST":
        p.name = request.form["name"]
        p.price = float(request.form["price"])
        p.amount = int(request.form["amount"])
        p.save()
        return redirect(url_for("main.index"))
    return render_template("form.html", product=p)

@Blueprint.route("/delete/<int:id>")
def delete(id):
    Product.deleteById(id)
    return redirect(url_for("main.index"))