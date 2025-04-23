from flask import Flask, render_template
from shuffling import shuffle
import RPi.GPIO as GPIO
from improved_hw_test.py import run_hardware_cycle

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

@app.route("/shuffle", methods=["GET"])
def run_shuffle():
    # Fake decks of 26 cards each for testing
    left_deck = [f"L{i}" for i in range(26)]
    right_deck = [f"R{i}" for i in range(26)]

    shuffled_deck = shuffle(left_deck, right_deck)

    return render_template("shuffled.html", deck=shuffled_deck)

@app.route("/run_hardware")
def hardware():
    run_hardware_cycle()  # Run the hardware cycle
    return "Hardware cycle complete!"

