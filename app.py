import os
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request

app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///project.db")

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

@app.route("/", methods=["GET", "POST"])
def index():
    """Handle student registrations"""
    if request.method == "POST":
        name = request.form.get("name")
        roll_number = request.form.get("roll_number")
        branch = request.form.get("branch")
        phone = request.form.get("phone")

        # Basic validation error check
        if not name or not roll_number or not branch or not phone:
            return "Missing fields! Please go back and fill out the form entirely.", 400

        # Insert data into database
        db.execute(
            "INSERT INTO registrations (name, roll_number, branch, phone) VALUES (?, ?, ?, ?)",
            name, roll_number, branch, phone
        )
        return render_template("success.html", name=name)

    else:
        return render_template("index.html")

@app.route("/admin")
def admin():
    """View all registered students in a clean table"""
    rows = db.execute("SELECT * FROM registrations ORDER BY timestamp DESC")
    return render_template("admin.html", registrations=rows)
