from flask import Flask, render_template, request, url_for, redirect
from cs50 import SQL
app = Flask (__name__)

db = SQL("sqlite:///skills.db")

@app.route("/", methods = ["GET", "POST"])
def hello_world():
    if request.method == "POST":
        skill = request.form.get("new_skill")
        db.execute("INSERT INTO skills (name) VALUES (?)", skill)
        return redirect(url_for('hello_world'))
    skills_data = db.execute ("SELECT * FROM skills")

    return render_template("index.html", name = "Ener", skills = skills_data)

@app.route("/hi/<name>")
def welcome(name):
    return f"Hi! {name}, welcome 🎉"

@app.route("/aboutme")
def about():
    return render_template("aboutme.html")