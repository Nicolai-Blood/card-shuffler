from flask import Flask, render_template
import random
from python_hardware_files.improved_hw_test import run_hardware_cycle, rotate_left_servo, rotate_right_servo
import time
import RPi.GPIO as GPIO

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


def perform_single_shuffle():
    # This would implement the physical shuffling process
    print("Starting 52-card shuffle cycle")

    # Uncomment and adjust timing for actual hardware
    """
    # Activate shuffle mechanism
    GPIO.output(SHUFFLE_MOTOR_PIN, GPIO.HIGH)
    
    # Run for time required to shuffle 52 cards
    time.sleep(30)  # Adjust based on actual time needed
    
    # Stop shuffle mechanism
    GPIO.output(SHUFFLE_MOTOR_PIN, GPIO.LOW)
    """

    # Simulate processing time for testing
    time.sleep(3)
    print("52-card shuffle completed")


def continuous_shuffle_process():
    global is_shuffling, continuous_mode

    print("Starting continuous shuffle mode")
    is_shuffling = True
    continuous_mode = True

    # Uncomment for actual hardware
    """
    # Start shuffling mechanism
    GPIO.output(SHUFFLE_MOTOR_PIN, GPIO.HIGH)
    """

    # Keep running until stop event is triggered
    while not shuffle_stop_event.is_set():
        time.sleep(0.5)  # Check for stop event every half second

    # Uncomment for actual hardware
    """
    # Stop shuffling mechanism when done
    GPIO.output(SHUFFLE_MOTOR_PIN, GPIO.LOW)
    """

    is_shuffling = False
    continuous_mode = False
    print("Continuous shuffling stopped")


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
    # Simulate a single riffle shuffle using the motors

    for _ in range(10):  # Do 10 "card chunk" movements
        side = random.choice(['left', 'right'])

        if side == 'left':
            rotate_left_servo()
        else:
            rotate_right_servo()
        
        # Short pause between each movement
        time.sleep(0.5)

    return "Physical shuffle complete!"



@app.route("/run_hardware", methods=["GET"])
def hardware():
    run_hardware_cycle()  # Run the hardware cycle
    return "Hardware cycle complete!"


if __name__ == "__main__":
    # try:
    app.run(host="0.0.0.0", debug=True)
# finally:
# GPIO.cleanup()
