
from flask import Flask, render_template

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Login page
@app.route("/login")
def login():
    return render_template("auth/login.html")

# Registration page
@app.route("/register")
def register():
    return render_template("auth/register.html")

# Student dashboard
@app.route("/dashboard")
def dashboard():
    return render_template("student/dashboard.html")

# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
