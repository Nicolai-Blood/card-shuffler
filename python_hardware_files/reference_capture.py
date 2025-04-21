#!/usr/bin/env python3
import RPi.GPIO as GPIO
import subprocess
import time
import os
import sys

# Create directory for reference images
reference_dir = "references"
os.makedirs(reference_dir, exist_ok=True)

# Initialize GPIO for camera control
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(7, GPIO.OUT)
GPIO.setup(11, GPIO.OUT)
GPIO.setup(12, GPIO.OUT)

# Camera ID to use (use 'A' or 'C' depending on which one you have connected)
camera_id = 'A'  # Change to 'C' if needed

# Camera initialization delay (milliseconds)
init_delay = 200

# Define card ranks and suits
ranks = ["ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"]
suits = ["clubs", "diamonds", "hearts", "spades"]

def select_camera():
    """Select the camera based on camera_id"""
    if camera_id == 'A':
        GPIO.output(7, 0)
        GPIO.output(11, 0)
        GPIO.output(12, 1)
        os.system("i2cset -y 1 0x70 0x00 0x04")
    elif camera_id == 'C':
        GPIO.output(7, 0)
        GPIO.output(11, 1)
        GPIO.output(12, 0)
        os.system("i2cset -y 1 0x70 0x00 0x06")
    
    # Wait for camera to initialize
    time.sleep(init_delay / 1000.0)

def capture_image(filename):
    """Capture an image using libcamera-still"""
    select_camera()
    cmd = f"libcamera-still -n -t 1000 --immediate -o {filename}"
    result = subprocess.run(cmd, shell=True)
    
    # Check if capture was successful
    return os.path.exists(filename) and os.path.getsize(filename) > 0

def display_instructions(card_name):
    """Display instructions for current card"""
    print("\n" + "=" * 50)
    print(f"Now capturing: {card_name}")
    print("=" * 50)
    print("1. Place the card under the camera with the corner visible")
    print("2. Press ENTER to capture")
    print("3. Type 's' to skip this card")
    print("4. Type 'q' to quit")
    print("=" * 50)

def preview_camera():
    """Show a preview of the camera (optional)"""
    preview_cmd = "libcamera-still -t 2000 --immediate"
    subprocess.run(preview_cmd, shell=True)

def main():
    print("=== Card Reference Image Capture Tool ===")
    print("This will help you create reference images for all 52 cards.")
    print("For each card, you'll be prompted to place it under the camera.")
    
    # Ask if user wants to see which camera is active
    choice = input("Do you want to see a quick camera preview? (y/n): ")
    if choice.lower() == 'y':
        preview_camera()
    
    # Ask which camera ID to use if not already set
    global camera_id
    choice = input(f"Current camera ID is {camera_id}. Change to a different camera? (y/n): ")
    if choice.lower() == 'y':
        camera_id = input("Enter camera ID (A or C): ").upper()
        if camera_id not in ['A', 'C']:
            print("Invalid camera ID. Defaulting to A.")
            camera_id = 'A'
    
    # Process each card
    try:
        for suit in suits:
            for rank in ranks:
                card_name = f"{rank}_of_{suit}"
                display_instructions(card_name)
                
                user_input = input("ENTER to capture, 's' to skip, 'q' to quit: ")
                
                if user_input.lower() == 'q':
                    print("Exiting...")
                    break
                elif user_input.lower() == 's':
                    print(f"Skipped: {card_name}")
                    continue
                else:
                    # Capture and save the reference image
                    filename = os.path.join(reference_dir, f"{card_name}.jpg")
                    success = capture_image(filename)
                    
                    if success:
                        print(f"Successfully captured: {filename}")
                    else:
                        print(f"Failed to capture {card_name}. Please try again.")
                        # Retry option
                        if input("Try again? (y/n): ").lower() == 'y':
                            success = capture_image(filename)
                            print("Capture " + ("successful" if success else "failed"))
            
            # Break outer loop too if user quit
            if user_input.lower() == 'q':
                break
        
        print("\nReference image capture complete!")
        print(f"Images saved to {os.path.abspath(reference_dir)}")
        
    finally:
        # Clean up
        GPIO.cleanup()

if __name__ == "__main__":
    main()