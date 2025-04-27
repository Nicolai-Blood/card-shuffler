from flask import Flask, render_template
import random
import time
import RPi.GPIO as GPIO
from shuffling import shuffle
from python_hardware_files.improved_hw_test import run_hardware_cycle


# TODO: move moters slower
# TODO: Match side with taped side
# TODO: Switch supports
# TODO: make total number of rotations less TODO Maybe??

# , request
app = Flask(__name__)

# Set up GPIO
# GPIO.setmode(GPIO.BCM)
# Flask commands
# export FLASK_APP=app.py
# flask run --host=0.0.0.0

LEFT_MOTOR_PIN = 16  # Controls left deck feeder

RIGHT_MOTOR_PIN = 19  # Controls right deck feeder


"""
# Set up GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(LEFT_MOTOR_PIN, GPIO.OUT)
GPIO.setup(RIGHT_MOTOR_PIN, GPIO.OUT)
GPIO.setup(SHUFFLE_MOTOR_PIN, GPIO.OUT)
"""


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")



@app.route("/shuffle", methods=["GET"])
def run_shuffle():
    total_cards = 52
    left_deck = list(range(1, total_cards // 2 + 1))  # Left deck (26 cards)
    right_deck = list(range(total_cards // 2 + 1, total_cards + 1))  # Right deck (26 cards)

    # Shuffle the deck (using shuffle from shuffling.py)
    shuffled_deck = shuffle(left_deck, right_deck)

    # After shuffling, you can render a shuffled deck view
    return render_template("shuffled.html", deck=shuffled_deck)


@app.route("/run_hardware", methods=["GET"])
def hardware():
    run_hardware_cycle()  # Run the hardware cycle
    return "Hardware cycle complete!"


if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", debug=True)
    finally:
        GPIO.cleanup()
