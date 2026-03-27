from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/data")
def data():
    with open("database.json") as f:
        return jsonify(json.load(f))

@app.route("/prediction")
def prediction():
    return jsonify({"prediction": 395})

if __name__ == "__main__":
    app.run()
