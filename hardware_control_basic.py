#!/usr/bin/env python3
import RPi.GPIO as GPIO
import time
import threading

# Set BCM mode for GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Servo pins (BCM numbering layout)
servo_pin1 = 16  # First servo
servo_pin2 = 19  # Second servo

# Set up servo pins
GPIO.setup(servo_pin1, GPIO.OUT)
GPIO.setup(servo_pin2, GPIO.OUT)

# Create PWM instances for servos (50Hz frequency)
servo1 = GPIO.PWM(servo_pin1, 50)
servo2 = GPIO.PWM(servo_pin2, 50)

# Start PWMs at 0 (no movement)
servo1.start(0)
servo2.start(0)

# Configuration parameters
rotation_speed = 9  # PWM duty cycle for rotation
rotation_time = 1.0  # Time in seconds for one movement
pause_time = 0.35  # Time to pause between movements

# Threading control
shuffle_thread = None
shuffle_active = False


def rotate_servo(servo_num):
    """Rotate the specified servo"""
    if servo_num == 1:
        print(f"Rotating servo 1")
        servo1.ChangeDutyCycle(rotation_speed)
        time.sleep(rotation_time)

        # Return to neutral position
        servo1.ChangeDutyCycle(7.5)  # 7.5 is center position
        time.sleep(0.1)
        servo1.ChangeDutyCycle(0)
        print("Servo 1 returned to center")

    elif servo_num == 2:
        print(f"Rotating servo 2")
        servo2.ChangeDutyCycle(rotation_speed)
        time.sleep(rotation_time)

        # Return to neutral position
        servo2.ChangeDutyCycle(7.5)
        time.sleep(0.1)
        servo2.ChangeDutyCycle(0)
        print("Servo 2 returned to center")


def shuffle_continuously():
    """Function to run in a separate thread that alternates between servos"""
    global shuffle_active

    try:
        while shuffle_active:
            # Rotate servo 1
            rotate_servo(1)
            time.sleep(pause_time)

            # Check if we should continue
            if not shuffle_active:
                break

            # Rotate servo 2
            rotate_servo(2)
            time.sleep(pause_time)
    except Exception as e:
        print(f"Error in shuffle thread: {e}")
    finally:
        # Ensure servos are stopped
        stop_servos()


def start_shuffle():
    """Start the continuous shuffling"""
    global shuffle_thread, shuffle_active

    # Check if already running
    if shuffle_thread is not None and shuffle_thread.is_alive():
        print("Shuffling already running")
        return "Shuffling already running"

    # Set the active flag and start the thread
    shuffle_active = True
    shuffle_thread = threading.Thread(target=shuffle_continuously)
    shuffle_thread.daemon = True  # Thread will exit when main program exits
    shuffle_thread.start()
    print("Shuffling started")
    return "Shuffling started"


def stop_shuffle():
    """Stop the continuous shuffling"""
    global shuffle_active

    # Set the flag to signal the thread to stop
    shuffle_active = False

    # Ensure servos are stopped
    stop_servos()
    print("Shuffling stopped")
    return "Shuffling stopped"


def stop_servos():
    """Stop both servos immediately"""
    servo1.ChangeDutyCycle(0)
    servo2.ChangeDutyCycle(0)
    print("Servos stopped")


def cleanup():
    """Clean up GPIO resources"""
    # This can be called when the Flask app is shutting down
    stop_shuffle()
    servo1.stop()
    servo2.stop()
    GPIO.cleanup()
    print("Resources released")