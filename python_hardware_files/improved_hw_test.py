#!/usr/bin/env python3 
# TODO: above can probably go
import RPi.GPIO as GPIO
import time
import os
# import sys



# Set BCM mode for GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# servo pins (BCM numbering layout)
servo_pin1 = 19  # First servo
servo_pin2 = 16  # Second servo


# Set up servo pins
GPIO.setup(servo_pin1, GPIO.OUT)
GPIO.setup(servo_pin2, GPIO.OUT)



# Create PWM instances for servos
# 50 is frequency of servos or something like that
servo1 = GPIO.PWM(servo_pin1, 50)  
servo2 = GPIO.PWM(servo_pin2, 50)  

# Start PWMs at 0 (no movement)
servo1.start(0)
servo2.start(0)

# Configuration parameters
rotation_speed = 10    # PWM (servo motor) duty cycle for rotation (slightly reduced for safer operation)
rotation_time = 0.75   # Time in seconds for one rotation (moderate duration)
pause_time = 0.4      # Time to pause between actions (reduced for speed)
repetitions = 3       # Number of times to repeat the cycle
camera_init_ms = 45   # Camera initialization delay in milliseconds based on speed tests



def rotate_servo(servo_num):
    """Rotate the specified servo"""
    if servo_num == 1:
        print(f"Rotating servo 1")
        servo1.ChangeDutyCycle(rotation_speed)
        time.sleep(pause_time)
        
        # return to initial
        servo1.ChangeDutyCycle(7.5)
        time.sleep(pause_time)  # Can be made longer to make the cycle less rapid
        servo1.ChangeDutyCycle(0)
        print("Servo 1 stopped")
    
    elif servo_num == 2:
        print(f"Rotating servo 2")
        servo2.ChangeDutyCycle(rotation_speed)
        time.sleep(pause_time)
        
        # Return to initial position
        servo2.ChangeDutyCycle(7.5)
        time.sleep(pause_time)  # same goes as above
        servo2.ChangeDutyCycle(0)
        print("Servo 2 stopped")

def initialize_servos():
    """Initialize servos to neutral position"""
    print("Initializing servos to neutral position...")
    
    # First stop any current movement
    servo1.ChangeDutyCycle(0)
    servo2.ChangeDutyCycle(0)
    time.sleep(0.1)
    
    # Set to neutral position
    servo1.ChangeDutyCycle(7.5)
    time.sleep(0.5)
    servo2.ChangeDutyCycle(7.5)
    time.sleep(0.5)  # Give servos time to reach position
    
    # Leave at neutral rather than turning off
    print("Servos initialized")   

def rotate_left_servo(spin_time=1.0, sleep_time=0.35):
    """Rotate only the left servo (servo 1)"""
    print(f"Rotating left servo for {spin_time} seconds")
    
    # Start with a proper neutral position
    servo1.ChangeDutyCycle(7.5)
    time.sleep(0.2)  # Give it time to center
    
    # Move forward
    servo1.ChangeDutyCycle(10)  # Use the same value as alternate_spin.py
    time.sleep(spin_time)
    
    # Return to neutral and then turn off (exactly like alternate_spin.py)
    servo1.ChangeDutyCycle(7.5)  
    time.sleep(0.1)  # Short pause at neutral (like alternate_spin.py)
    servo1.ChangeDutyCycle(0)   # Turn off signal (like alternate_spin.py)
    
    print("Left servo stopped")
    
def rotate_right_servo(spin_time=1.0, sleep_time=0.35):
    """Rotate only the right servo (servo 2)"""
    print(f"Rotating right servo for {spin_time} seconds")
    
    # Start with a proper neutral position
    servo2.ChangeDutyCycle(7.5)
    time.sleep(0.2)  # Give it time to center
    
    # Move forward
    servo2.ChangeDutyCycle(10)  # Use the same value as alternate_spin.py
    time.sleep(spin_time)
    
    # Return to neutral and then turn off (exactly like alternate_spin.py)
    servo2.ChangeDutyCycle(7.5)  
    time.sleep(0.1)  # Short pause at neutral (like alternate_spin.py)
    servo2.ChangeDutyCycle(0)   # Turn off signal (like alternate_spin.py)
    
    print("Right servo stopped")


def stop_servos():
    """Stop both servos completely"""
    print("Stopping servos...")
    # First, return to neutral
    servo1.ChangeDutyCycle(7.5)
    servo2.ChangeDutyCycle(7.5)
    time.sleep(0.2)
    
    # Then turn off PWM signals
    servo1.ChangeDutyCycle(0)
    servo2.ChangeDutyCycle(0)
    print("Servos stopped")