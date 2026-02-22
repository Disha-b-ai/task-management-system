import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template
from database import db
import config

from flask_jwt_extended import JWTManager

from routes.auth_routes import auth_bp
from routes.task_routes import task_bp
from routes.analytics_routes import analytics_bp

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)
jwt = JWTManager(app)

# API blueprints
app.register_blueprint(auth_bp, url_prefix="/api")
app.register_blueprint(task_bp, url_prefix="/api")
app.register_blueprint(analytics_bp, url_prefix="/api")

# FRONTEND ROUTES
@app.route("/")
def home():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/tasks")
def tasks():
    return render_template("tasks.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

