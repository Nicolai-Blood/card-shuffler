#!/usr/bin/env python3
import RPi.GPIO as GPIO
import os
import time
import subprocess
import argparse

# Set reference directory to the exact path you specified
reference_dir = "/home/nicolai/card-shuffler/references"

# Initialize GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(7, GPIO.OUT)
GPIO.setup(11, GPIO.OUT)
GPIO.setup(12, GPIO.OUT)

# Camera initialization delay (milliseconds)
init_delay = 100

def select_camera_a():
    """Select camera A using GPIO pins and I2C commands"""
    GPIO.output(7, 0)
    GPIO.output(11, 0)
    GPIO.output(12, 1)
    os.system("i2cset -y 1 0x70 0x00 0x04")
    
    # Wait for camera to initialize
    time.sleep(init_delay / 1000.0)

def capture_reference_image(card_name):
    """Capture a reference image for a specific card using camera A"""
    # Ensure the directory exists
    os.makedirs(reference_dir, exist_ok=True)
    
    # Define the output filename
    filename = os.path.join(reference_dir, f"{card_name.replace(' ', '_')}.jpg")
    
    print(f"\n{'='*50}")
    print(f"Capturing reference image for: {card_name}")
    print(f"Saving to: {filename}")
    print(f"{'='*50}")
    print("1. Place the card under camera A with the corner visible")
    print("2. Make sure lighting is consistent")
    print("3. Press ENTER when ready")
    
    input("> ")
    
    # Select camera A
    select_camera_a()
    
    # Capture image using libcamera-still
    cmd = f"libcamera-still -n -t 1000 --immediate -o {filename}"
    result = subprocess.run(cmd, shell=True)
    
    # Check if capture succeeded
    if os.path.exists(filename) and os.path.getsize(filename) > 0:
        print(f"Successfully captured: {filename}")
        return True
    else:
        print(f"Failed to capture {card_name}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Capture reference images of playing cards')
    parser.add_argument('--full-deck', action='store_true', help='Capture all 52 cards')
    args = parser.parse_args()
    
    # Define card values
    ranks = ["ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", 
             "jack", "queen", "king"]
    suits = ["clubs", "diamonds", "hearts", "spades"]
    
    # Display where images will be saved
    print(f"Reference images will be saved to: {reference_dir}")
    
    if args.full_deck:
        # Capture full deck
        print("=== Capturing Full Deck References ===")
        
        for suit in suits:
            for rank in ranks:
                card_name = f"{rank}_of_{suit}"
                capture_reference_image(card_name)
                
                # Ask if user wants to continue
                if not (suit == suits[-1] and rank == ranks[-1]):
                    choice = input("Continue to next card? (y/n): ")
                    if choice.lower() != 'y':
                        print("Capture session ended by user")
                        break
    else:
        # Manual mode - capture one card
        card_name = input("Enter card name (e.g., 'ace_of_spades'): ")
        capture_reference_image(card_name)
    
    print("\nCapture session complete!")
    print(f"Reference images saved to: {reference_dir}")
    
    # Clean up GPIO
    GPIO.cleanup()

if __name__ == "__main__":
    main()