#!/usr/bin/env python3
import RPi.GPIO as GPIO
import cv2
import numpy as np
import os
import time
import subprocess

# Set paths
reference_dir = "/home/nicolai/card-shuffler/references"
test_image_path = "/tmp/test_card.jpg"

# Initialize GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(7, GPIO.OUT)
GPIO.setup(11, GPIO.OUT)
GPIO.setup(12, GPIO.OUT)

# Camera initialization delay
init_delay = 100  # milliseconds

def select_camera_a():
    """Select camera A using GPIO pins and I2C commands"""
    GPIO.output(7, 0)
    GPIO.output(11, 0)
    GPIO.output(12, 1)
    os.system("i2cset -y 1 0x70 0x00 0x04")
    
    # Wait for camera to initialize
    time.sleep(init_delay / 1000.0)

def preprocess_image(image):
    """Preprocess an image for comparison"""
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply thresholding to reduce lighting effects
    _, thresh = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)
    
    return thresh

def capture_test_image():
    """Capture a test image using camera A"""
    print("Capturing test image...")
    
    # Select camera A
    select_camera_a()
    
    # Capture image using libcamera-still
    cmd = f"libcamera-still -n -t 1000 --immediate -o {test_image_path}"
    subprocess.run(cmd, shell=True)
    
    # Check if capture succeeded
    if os.path.exists(test_image_path) and os.path.getsize(test_image_path) > 0:
        print("Test image captured successfully")
        return cv2.imread(test_image_path)
    else:
        print("Failed to capture test image")
        return None

def load_reference_images():
    """Load reference images from the references directory"""
    references = {}
    
    # Check if directory exists
    if not os.path.exists(reference_dir):
        print(f"Error: Reference directory {reference_dir} not found")
        return references
    
    # Load each reference image
    for filename in os.listdir(reference_dir):
        if filename.endswith((".jpg", ".png")):
            # Extract card name from filename
            card_name = os.path.splitext(filename)[0].replace('_', ' ')
            
            # Load the image
            path = os.path.join(reference_dir, filename)
            img = cv2.imread(path)
            
            if img is None:
                print(f"Warning: Could not load {path}")
                continue
            
            # Preprocess reference image
            processed = preprocess_image(img)
            
            # Store processed reference
            references[card_name] = {
                'image': processed,
                'name': card_name,
                'path': path
            }
            print(f"Loaded reference image: {card_name}")
    
    return references

def match_card(test_image, references):
    """Match test image against reference images"""
    # Preprocess test image
    processed_test = preprocess_image(test_image)
    
    best_match = None
    highest_score = 0
    
    # Compare against each reference image
    for card_name, reference in references.items():
        # Resize reference to match test image if needed
        ref_img = reference['image']
        if ref_img.shape != processed_test.shape:
            ref_img = cv2.resize(ref_img, (processed_test.shape[1], processed_test.shape[0]))
        
        # Perform template matching
        result = cv2.matchTemplate(processed_test, ref_img, cv2.TM_CCOEFF_NORMED)
        score = np.max(result)
        
        print(f"Match score for {card_name}: {score:.4f}")
        
        # Track the best match
        if score > highest_score:
            highest_score = score
            best_match = card_name
    
    # Determine result
    if highest_score > 0.6:  # Confidence threshold
        return best_match, highest_score
    else:
        return None, highest_score

def main():
    try:
        # Load reference images
        print("\n=== Loading Reference Images ===")
        references = load_reference_images()
        
        if not references:
            print("No reference images found. Please capture reference images first.")
            return
        
        # Capture test image
        print("\n=== Capturing Test Image ===")
        print("Place a card under the camera and press Enter")
        input("> ")
        test_image = capture_test_image()
        
        if test_image is None:
            print("Test failed: Could not capture test image")
            return
        
        # Identify the card
        print("\n=== Identifying Card ===")
        card_name, confidence = match_card(test_image, references)
        
        # Display result
        print("\n=== Result ===")
        if card_name:
            print(f"Card identified as: {card_name}")
            print(f"Confidence: {confidence:.2f}")
            
            # Highly confident match
            if confidence > 0.8:
                print("Status: HIGH CONFIDENCE MATCH")
            # Moderate match
            elif confidence > 0.6:
                print("Status: MODERATE CONFIDENCE MATCH")
            else:
                print("Status: LOW CONFIDENCE MATCH")
        else:
            print(f"Could not identify card (best match confidence: {confidence:.2f})")
            print("Status: NO MATCH")
        
        # Optionally save and display the matching visualization
        if card_name and confidence > 0.6:
            # Load original reference for visualization
            ref_path = references[card_name]['path']
            ref_image = cv2.imread(ref_path)
            
            # Create a visualization showing the match
            vis_path = "/tmp/match_visualization.jpg"
            
            # Resize images to same height for side-by-side display
            h1, w1 = test_image.shape[:2]
            h2, w2 = ref_image.shape[:2]
            target_height = 480
            
            test_resized = cv2.resize(test_image, (int(w1 * target_height / h1), target_height))
            ref_resized = cv2.resize(ref_image, (int(w2 * target_height / h2), target_height))
            
            # Create side-by-side visualization
            visualization = np.hstack((test_resized, ref_resized))
            
            # Add text labels
            font = cv2.FONT_HERSHEY_SIMPLEX
            cv2.putText(visualization, "Test Image", (10, 30), font, 1, (0, 255, 0), 2)
            cv2.putText(visualization, f"Reference: {card_name}", (test_resized.shape[1] + 10, 30), 
                        font, 1, (0, 255, 0), 2)
            cv2.putText(visualization, f"Confidence: {confidence:.2f}", 
                        (10, visualization.shape[0] - 20), font, 1, (0, 255, 0), 2)
            
            # Save visualization
            cv2.imwrite(vis_path, visualization)
            print(f"Visualization saved to {vis_path}")
            
            # Suggest how to view the visualization if on a system with a display
            print("To view the visualization:")
            print(f"  - From the terminal: 'xdg-open {vis_path}'")
            print("  - Or view the file in your file manager")
    
    finally:
        # Clean up GPIO
        GPIO.cleanup()
        print("\nTest completed")

if __name__ == "__main__":
    main()
    