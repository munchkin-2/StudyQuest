from flask import Flask, render_template
from users_table import innit_users_table
from users_table_routes import users_table_bp

app = Flask(__name__)

app.secret_key = "change-this-later"

innit_users_table()

app.register_blueprint(users_table_bp)

@app.route('/')
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
