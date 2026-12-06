
import os

from flask import Flask, render_template, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

from models import db, User
from forms import RegistrationForm, LoginForm

from analysis.data_analysis import (
    load_dataset,
    clean_dataset,
    get_dataset_info,
    get_statistics
)

from analysis.visualizations import (
    create_all_charts,
    create_daily_animation,
    create_meter_animation
)

app = Flask(__name__)

# Application configuration
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "development-key-change-before-submission"
)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///smart_meter.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db.init_app(app)

# Initialize login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to access the dashboard."


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Home page
@app.route("/")
def index():
    return render_template("index.html")


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = RegistrationForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered.", "danger")
            return render_template("register.html", form=form)

        user = User(
            username=form.username.data.strip(),
            email=email
        )

        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html", form=form)


# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = LoginForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(form.password.data):
            login_user(user)
            flash("Welcome! Login successful.", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html", form=form)



# PROJECT RESEARCH DASHBOARD
@app.route('/dashboard')
@login_required
def dashboard():

    df = clean_dataset(load_dataset())

    dataset_info = get_dataset_info(df)
    statistics = get_statistics(df)

    create_all_charts(df)
    create_daily_animation(df)
    create_meter_animation(df)

    return render_template(
        'dashboard.html',
        username=current_user.username,
        topic='GRD-01 Smart Meter Load Forecasting',
        project_title='Smart Meter Load Forecasting',
        dataset_info=dataset_info,
        statistics=statistics
    )



# Logout
@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have successfully logged out.", "success")
    return redirect(url_for("index"))



# Create database tables
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)


from analysis.data_analysis import (
    load_dataset,
    clean_dataset,
    get_dataset_info,
    get_statistics
)

from analysis.visualizations import (
    create_all_charts,
    create_daily_animation,
    create_meter_animation
)
