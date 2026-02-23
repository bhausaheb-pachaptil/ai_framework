from flask import Flask, render_template, request
from cognitive_engine import process_request
from database import setup_db

app = Flask(__name__)

setup_db()   # initialize database

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        user_input = request.form["message"]
        response = process_request(user_input)

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)