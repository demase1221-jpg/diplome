from flask import Flask
from flask import render_template

from extensions import db
from extensions import login_manager

from routes.auth import auth_bp
from routes.qr import qr_bp

from models.user import User


app = Flask(__name__)

app.config.from_object("config")


db.init_app(app)

login_manager.init_app(app)


login_manager.login_view = "auth.login"

app.register_blueprint(auth_bp)

app.register_blueprint(qr_bp)

@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))


@app.route("/")
def index():

    return render_template("index.html")

@app.errorhandler(404)
def not_found(error):

    return render_template("errors/404.html"), 404


@app.errorhandler(500)
def server_error(error):

    return render_template("errors/500.html"), 500

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )