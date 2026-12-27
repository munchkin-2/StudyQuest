from flask import Flask

app = Flask(__name__)
app.secret_key = "change-this-later"   # placeholder only

from gamification_routes import gamification_bp
app.register_blueprint(gamification_bp)


@app.route("/")
def home():
    return "StudyQuest is running"


if __name__ == "__main__":
    app.run(debug=True)