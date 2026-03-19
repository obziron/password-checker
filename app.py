from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_strength(password):
    strength = "Weak"
    suggestions = []

    if len(password) >= 8:
        strength = "Medium"

    if (len(password) >= 10 and
        re.search("[A-Z]", password) and
        re.search("[a-z]", password) and
        re.search("[0-9]", password) and
        re.search("[!@#$%^&*(),.?\":{}|<>]", password)):
        strength = "Strong"

    if not re.search("[A-Z]", password):
        suggestions.append("Add uppercase letter")
    if not re.search("[a-z]", password):
        suggestions.append("Add lowercase letter")
    if not re.search("[0-9]", password):
        suggestions.append("Add number")
    if not re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Add special character")
    if len(password) < 10:
        suggestions.append("Use at least 10 characters")

    return strength, suggestions


@app.route("/", methods=["GET", "POST"])
def home():
    strength = ""
    suggestions = []

    if request.method == "POST":
        password = request.form["password"]
        strength, suggestions = check_strength(password)

    return render_template("index.html", strength=strength, suggestions=suggestions)


if __name__ == "__main__":
    app.run(debug=True)


