import RPi.GPIO as GPIO
import time
import sys

def setup_gpio():
    # Use board pin numbering
    GPIO.setmode(GPIO.BOARD)
    
    # Setup GPIO pins
    GPIO.setup(7, GPIO.OUT)
    GPIO.setup(11, GPIO.OUT)
    GPIO.setup(12, GPIO.OUT)

def init_camera_a():
    # Set for camera A
    GPIO.output(7, 0)
    GPIO.output(11, 0)
    GPIO.output(12, 1)
    print("Camera A initialized")

def init_camera_c():
    # Set for camera C
    GPIO.output(7, 0)
    GPIO.output(11, 1)
    GPIO.output(12, 0)
    print("Camera C initialized")

def init_all_cameras():
    # Initialize all cameras in sequence
    camera_settings = {
        'A': [0, 0, 1],
        'B': [1, 0, 1], 
        'C': [0, 1, 0],
        'D': [1, 1, 0]
    }
    
    for camera, settings in camera_settings.items():
        GPIO.output(7, settings[0])
        GPIO.output(11, settings[1])
        GPIO.output(12, settings[2])
        print(f"Camera {camera} initialized")
        time.sleep(1)  # Wait briefly between camera switches

def main():
    setup_gpio()
    
    # Check command-line arguments
    if len(sys.argv) > 1:
        camera = sys.argv[1].upper()
        if camera == 'A':
            init_camera_a()
        elif camera == 'C':
            init_camera_c()
        elif camera == 'ALL':
            init_all_cameras()
        else:
            print(f"Unknown camera: {camera}")
            print("Usage: python3 init_cameras.py [A|C|ALL]")
    else:
        # No arguments, so initialize both A and C with pause between
        print("Initializing both cameras A and C...")
        init_camera_a()
        time.sleep(2)  # Wait between camera switches
        init_camera_c()
    
    time.sleep(1)
    GPIO.cleanup()

if __name__ == "__main__":
    main()