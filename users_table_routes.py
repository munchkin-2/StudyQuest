from flask import Blueprint, render_template, request, redirect, url_for, flash
from users_table import register_user

users_table_bp = Blueprint("users_table", __name__)


@users_table_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")
        success, message = register_user(name, email, password, confirm)
        flash(message)
        if success:
            return redirect(url_for("home"))
    return render_template("register.html")