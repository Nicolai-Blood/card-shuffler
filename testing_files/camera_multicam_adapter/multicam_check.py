import RPi.GPIO as gp
import time
import os
import subprocess

# Setup output directory
output_dir = "card_images"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Initialize GPIO
gp.setwarnings(False)
gp.setmode(gp.BOARD)
gp.setup(7, gp.OUT)
gp.setup(11, gp.OUT)
gp.setup(12, gp.OUT)

def select_camera(camera_id):
    """Select camera using GPIO pins"""
    print(f"Switching to camera {camera_id}...")
    
    if camera_id == 'A':
        gp.output(7, 0)
        gp.output(11, 0)
        gp.output(12, 1)
        # Optional: Add I2C command if needed
        os.system("sudo i2cset -y 1 0x70 0x00 0x04")
    elif camera_id == 'C':
        gp.output(7, 0)
        gp.output(11, 1)
        gp.output(12, 0)
        # Optional: Add I2C command if needed
        os.system("sudo i2cset -y 1 0x70 0x00 0x06")
    
    # Give the system time to switch cameras
    time.sleep(0.5)

def capture_image(camera_id, filename):
    """Capture an image using libcamera-still command"""
    print(f"Capturing image from camera {camera_id}...")
    
    # Select the camera
    select_camera(camera_id)
    
    # Use libcamera-still to capture (similar to your original approach)
    cmd = f"libcamera-still -n -t 1000 --immediate -o {filename}"
    result = os.system(cmd)
    
    # Check if command succeeded
    if result == 0:
        print(f"Successfully captured image: {filename}")
        return True
    else:
        print(f"Failed to capture image from camera {camera_id}")
        return False

def main():
    try:
        print("Testing camera capture with direct command approach")
        
        # Test camera A
        print("\nTesting Camera A...")
        a_success = capture_image('A', f"{output_dir}/camera_A_test.jpg")
        
        # Test camera C
        print("\nTesting Camera C...")
        c_success = capture_image('C', f"{output_dir}/camera_C_test.jpg")
        
        # Print summary
        print("\n===== RESULTS =====")
        print(f"Camera A: {'SUCCESS' if a_success else 'FAILED'}")
        print(f"Camera C: {'SUCCESS' if c_success else 'FAILED'}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # Clean up
        gp.cleanup()
        print("Test completed")

if __name__ == "__main__":
    main()
    