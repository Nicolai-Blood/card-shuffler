from flask import Flask, render_template
import RPi.GPIO as GPIO

app = Flask(__name__)
# Flask commands
# export FLASK_APP=app.py
# flask run --host=0.0.0.0
@app.route("/stop_shuffle", methods=["POST"])
def stop_the_shuffle():

@app.route("/start_shuffle", methods=["POST"])
def start_the_shuffle():


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")
