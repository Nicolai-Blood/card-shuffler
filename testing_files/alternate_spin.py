#!/usr/bin/env python3
import RPi.GPIO as GPIO
import time
import random

# Set BCM mode for GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Servo pins (BCM numbering)
LEFT_SERVO_PIN = 19  # Left servo
RIGHT_SERVO_PIN = 16  # Right servo

# Set up servo pins
GPIO.setup(LEFT_SERVO_PIN, GPIO.OUT)
GPIO.setup(RIGHT_SERVO_PIN, GPIO.OUT)

# Create PWM instances for servos (50Hz frequency - standard for servos)
left_servo = GPIO.PWM(LEFT_SERVO_PIN, 50)
right_servo = GPIO.PWM(RIGHT_SERVO_PIN, 50)

# Start PWMs at 0 (no movement)
left_servo.start(0)
right_servo.start(0)

# Configuration parameters
ROTATION_SPEED = 10       # PWM duty cycle for rotation (values: 2.5 to 12.5)
ROTATION_TIME = 0.25      # Time in seconds for one rotation
PAUSE_TIME = 0.1          # Time to pause between rotations
NUM_SHUFFLES = 20         # Number of card shuffling actions to perform
RANDOM_SHUFFLING = True   # Use random pattern instead of strictly alternating

def rotate_left_servo():
    """Rotate the left servo to push a card"""
    print("Left servo pushing card...")
    left_servo.ChangeDutyCycle(ROTATION_SPEED)
    time.sleep(ROTATION_TIME)
    
    # Return to neutral position
    left_servo.ChangeDutyCycle(7.5)
    time.sleep(0.1)
    left_servo.ChangeDutyCycle(0)

def rotate_right_servo():
    """Rotate the right servo to push a card"""
    print("Right servo pushing card...")
    right_servo.ChangeDutyCycle(ROTATION_SPEED)
    time.sleep(ROTATION_TIME)
    
    # Return to neutral position
    right_servo.ChangeDutyCycle(7.5)
    time.sleep(0.1)
    right_servo.ChangeDutyCycle(0)

def shuffle_cards():
    """Alternate between servos to shuffle cards"""
    try:
        print(f"Starting card shuffling sequence ({NUM_SHUFFLES} actions)...")
        
        for i in range(NUM_SHUFFLES):
            print(f"Shuffle action {i+1} of {NUM_SHUFFLES}")
            
            # Determine which servo to use (random or alternating)
            if RANDOM_SHUFFLING:
                if random.random() < 0.5:
                    rotate_left_servo()
                else:
                    rotate_right_servo()
            else:
                # Simple alternating pattern
                if i % 2 == 0:
                    rotate_left_servo()
                else:
                    rotate_right_servo()
            
            # Pause between actions
            time.sleep(PAUSE_TIME)
        
        print("Shuffling complete!")
        
    except KeyboardInterrupt:
        print("\nShuffling stopped by user")
    
    finally:
        # Clean up
        left_servo.stop()
        right_servo.stop()
        GPIO.cleanup()
        print("Resources released")

if __name__ == "__main__":
    # Seed the random number generator for more unpredictable shuffling
    random.seed()
    
    # Start the shuffling process
    shuffle_cards()