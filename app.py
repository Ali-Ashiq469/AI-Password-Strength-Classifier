from flask import Flask, render_template, request, jsonify
import joblib
import sqlite3
import random
import string
import math
from database import init_db, save_history

app = Flask(__name__)

# Initialize Database
init_db()

# Load ML Model
try:
    model = joblib.load("model/password_model.pkl")
except:
    model = None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/history")
def history():

    conn = sqlite3.connect("passwords.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT password,strength,score,entropy FROM history ORDER BY id DESC"
    )

    history = cursor.fetchall()

    conn.close()

    return render_template(
        "history.html",
        history=history
    )


@app.route("/stats")
def stats():

    conn = sqlite3.connect("passwords.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT strength,COUNT(*) FROM history GROUP BY strength"
    )

    rows = cursor.fetchall()

    conn.close()

    result = {

        "Weak":0,
        "Medium":0,
        "Strong":0

    }

    for row in rows:

        result[row[0]] = row[1]

    return jsonify(result)


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    password = data["password"]

    # --------------------
    # Machine Learning
    # --------------------

    if model:

        prediction = model.predict([password])[0]

    else:

        prediction = "Weak"

    # --------------------
    # Score
    # --------------------

    if prediction == "Weak":

        score = 30

    elif prediction == "Medium":

        score = 65

    else:

        score = 95

    # --------------------
    # Password Entropy
    # --------------------

    charset = 0

    if any(c.islower() for c in password):
        charset += 26

    if any(c.isupper() for c in password):
        charset += 26

    if any(c.isdigit() for c in password):
        charset += 10

    if any(c in "!@#$%^&*()_+-={}[]:;" for c in password):
        charset += 32

    entropy = 0

    if charset != 0:

        entropy = round(
            len(password) * math.log2(charset),
            2
        )

    # --------------------
    # Crack Time
    # --------------------

    if entropy < 40:

        crack = "Few Seconds"

    elif entropy < 60:

        crack = "Few Days"

    elif entropy < 80:

        crack = "Several Years"

    else:

        crack = "Billions of Years"

    # --------------------
    # AI Password Suggestion
    # --------------------

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    suggestion = "".join(
        random.choice(characters)
        for _ in range(18)
    )

    # --------------------
    # Save History
    # --------------------

    save_history(
        password,
        prediction,
        score,
        entropy
    )

    return jsonify({

        "strength":prediction,

        "score":score,

        "entropy":entropy,

        "crack":crack,

        "suggestion":suggestion

    })


if __name__ == "__main__":

    app.run(debug=True)