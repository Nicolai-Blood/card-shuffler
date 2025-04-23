from flask import Flask, render_template, request
from shuffling import shuffle
# import RPi.GPIO as GPIO
from python_hardware_files.improved_hw_test import run_hardware_cycle


app = Flask(__name__)

# Set up GPIO
# GPIO.setmode(GPIO.BCM)
# Flask commands
# export FLASK_APP=app.py
# flask run --host=0.0.0.0

@app.route("/stop_shuffle", methods=["POST"])
def stop_the_shuffle():
    # Implementation for stopping the shuffle
    return "Shuffle stopped"

@app.route("/start_shuffle", methods=["POST"])
def start_the_shuffle():
    # Implementation for starting the shuffle
    return "Shuffle started"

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

@app.route("/run_hardware", methods=["GET"])
def hardware():
    run_hardware_cycle()  # Run the hardware cycle
    return "Hardware cycle complete!"

if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", debug=True)
    finally:
        print("All done")

