#!/usr/bin/env python3
import RPi.GPIO as GPIO
import time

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
rotation_speed = 9    # PWM duty cycle for rotation
rotation_time = 1.0   # Time in seconds for one movement
pause_time = 0.5      # Time to pause between movements

def move_servo(servo_num, speed=rotation_speed):
    """
    Move the specified servo with given speed.
    Note: This performs a movement in one direction and then returns to center.
    """
    if servo_num == 1:
        print(f"Moving servo 1")
        servo1.ChangeDutyCycle(speed)
        time.sleep(rotation_time)
        
        # Return to initial position
        servo1.ChangeDutyCycle(7.5)  # 7.5 is center position
        time.sleep(0.1)
        servo1.ChangeDutyCycle(0)
        print("Servo 1 returned to center")
    
    elif servo_num == 2:
        print(f"Moving servo 2")
        servo2.ChangeDutyCycle(speed)
        time.sleep(rotation_time)
        
        # Return to initial position
        servo2.ChangeDutyCycle(7.5)
        time.sleep(0.1)
        servo2.ChangeDutyCycle(0)
        print("Servo 2 returned to center")

try:
    # Get user input for which servo to use
    servo_choice = int(input("Which servo would you like to move? (1 or 2): "))
    if servo_choice not in [1, 2]:
        print("Invalid choice. Please enter 1 or 2.")
        exit()
        
    # Get user input for number of movements
    num_moves = int(input("How many times do you want to move the servo? "))
    if num_moves <= 0:
        print("Number of movements must be positive.")
        exit()
    
    # Get user input for movement speed (optional)
    user_speed = input("Enter movement speed (2-12, 7.5 is center, default is 9) or press Enter for default: ")
    if user_speed:
        movement_speed = float(user_speed)
    else:
        movement_speed = rotation_speed
    
    print(f"Moving servo {servo_choice} {num_moves} times...")
    
    # Perform the movements
    for i in range(num_moves):
        print(f"Movement {i+1} of {num_moves}")
        move_servo(servo_choice, movement_speed)
        if i < num_moves - 1:  # Don't pause after the last movement
            time.sleep(pause_time)
    
    print("Movement sequence complete!")
    
except KeyboardInterrupt:
    print("\nProgram stopped by user")
except ValueError:
    print("Invalid input. Please enter numeric values.")

finally:
    # Clean up
    servo1.stop()
    servo2.stop()
    GPIO.cleanup()
    print("Resources released")