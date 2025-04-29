#!/usr/bin/env python3
import RPi.GPIO as GPIO
import time

# Set BCM mode for GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Servo pin (BCM numbering)
servo_pin = 16  # GPIO pin 3

# Set up servo pin
GPIO.setup(servo_pin, GPIO.OUT)

# Create PWM instance for servo (50Hz frequency - standard for servos)
servo = GPIO.PWM(servo_pin, 50)  

# Start PWM at 0 (no movement)
servo.start(0)

# Configuration parameters
rotation_speed = 8.5    # PWM duty cycle for rotation
rotation_time = 0.7   # Time in seconds for one rotation
pause_time = 0.5      # Time to pause between rotations
repetitions = 26       # Number of rotations to perform

def rotate_servo():
    """Perform a full rotation of the servo"""
    print("Starting rotation")
    # For continuous rotation servo - rotate in one direction
    servo.ChangeDutyCycle(rotation_speed)  # Value > 7.5 rotates one way
    time.sleep(rotation_time)
    
    # Stop rotation
    servo.ChangeDutyCycle(7.5)  # 7.5 stops a continuous rotation servo
    time.sleep(0.1)
    servo.ChangeDutyCycle(0)
    print("Rotation complete")

try:
    print(f"Starting servo rotation sequence ({repetitions} rotations)...")
    
    # Perform the rotations a fixed number of times
    for i in range(repetitions):
        print(f"Rotation {i+1} of {repetitions}")
        rotate_servo()
        
        if i < repetitions - 1:  # Don't pause after the last rotation
            print(f"Pausing for {pause_time} seconds...")
            time.sleep(pause_time)
    
    print("Test complete!")
    
except KeyboardInterrupt:
    print("\nProgram stopped by user")

finally:
    # Clean up
    servo.stop()
    GPIO.cleanup()
    print("Resources released")