import RPi.GPIO as GPIO
import time

# Set BCM mode for GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Servo pin (BCM numbering)
servo_pin = 16  # GPIO number of servos wanted to spin

# Set up servo pin
GPIO.setup(servo_pin, GPIO.OUT)

# Create PWM instance for servo (50Hz frequency)
servo = GPIO.PWM(servo_pin, 50)  

# Start PWM at 0 (no movement)
servo.start(0)

# Parameters for spinning servo
ROTATION_SPEED = 10    # PWM duty cycle for rotation
ROTATION_TIME = 0.7   # Time in seconds for one rotation
PAUSE_TIME = 0.5      # Time to pause between rotations
NUM_ROTATIONS = 26       # Number of rotations to perform

def rotate_servo():
    """Perform a full rotation of the servo"""
    print("Starting rotation")
    # For continuous rotation servo - rotate in one direction
    servo.ChangeDutyCycle(ROTATION_SPEED)  # Value > 7.5 rotates one way
    time.sleep(ROTATION_TIME)
    
    # Stop rotation
    servo.ChangeDutyCycle(7.5)  # 7.5 stops a continuous rotation servo
    time.sleep(0.1)
    servo.ChangeDutyCycle(0)
    print("Rotation complete")

try:
    print(f"Starting servo rotation sequence ({NUM_ROTATIONS} rotations)...")
    
    # Perform the rotations a fixed number of times
    for i in range(NUM_ROTATIONS):
        print(f"Rotation {i+1} of {NUM_ROTATIONS}")
        rotate_servo()
        
        if i < NUM_ROTATIONS - 1:  # Don't pause after the last rotation
            print(f"Pausing for {PAUSE_TIME} seconds...")
            time.sleep(PAUSE_TIME)
    
    print("Test complete!")
    
except KeyboardInterrupt:
    print("\nProgram stopped by user")

finally:
    # Clean up
    servo.stop()
    GPIO.cleanup()
    print("Resources released")