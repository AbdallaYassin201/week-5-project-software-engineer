import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from config import Config
from extensions import db, migrate, jwt
from models import User
from werkzeug.security import generate_password_hash, check_password_hash

from routes.auth import auth_bp
from routes.user import user_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.secret_key = app.config['SECRET_KEY']

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")

    @app.route("/")
    def index():
        return redirect(url_for("login_page"))

    @app.route("/login", methods=["GET", "POST"])
    def login_page():
        if request.method == "POST":
            email = request.form.get("email")
            password = request.form.get("password")

            if not email or not password:
                flash("Email and password are required.", "error")
                return render_template("login.html")

            user = User.query.filter_by(email=email).first()
            if not user or not check_password_hash(user.password, password):
                flash("Invalid email or password.", "error")
                return render_template("login.html")

            session["user_id"] = user.id
            return redirect(url_for("profile_page"))

        return render_template("login.html")

    @app.route("/register", methods=["GET", "POST"])
    def register_page():
        if request.method == "POST":
            username = request.form.get("username")
            email = request.form.get("email")
            password = request.form.get("password")
            phone = request.form.get("phone")
            age = request.form.get("age")
            major = request.form.get("major")
            skills = request.form.get("skills")

            if not username or not email or not password:
                flash("Username, email, and password are required.", "error")
                return render_template("register.html")

            existing_user = User.query.filter((User.username == username) | (User.email == email)).first()
            if existing_user:
                flash("Username or email already exists.", "error")
                return render_template("register.html")

            hashed_password = generate_password_hash(password)
            user = User(
                username=username,
                email=email,
                password=hashed_password,
                phone=phone,
                age=int(age) if age else None,
                major=major,
            )
            db.session.add(user)
            db.session.commit()

            flash("Registration successful. Please log in.", "success")
            return redirect(url_for("login_page"))

        return render_template("register.html")

    @app.route("/courses")
    def courses_page():
        return render_template("courses.html")

    @app.route("/profile")
    def profile_page():
        user_id = session.get("user_id")
        if not user_id:
            return redirect(url_for("login_page"))

        user = User.query.get(user_id)
        return render_template("profile.html", user=user)

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=app.config['DEBUG'])
