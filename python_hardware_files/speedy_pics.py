#!/usr/bin/env python3
import RPi.GPIO as GPIO
import time
import os
import sys

# Create output directory for photos
output_dir = "camera_servo_captures"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Set BCM mode for GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# Define servo pins (BCM numbering)
servo_pin1 = 16  # First servo
servo_pin2 = 19  # Second servo

# Define camera selection pins (convert from BOARD to BCM)
# BOARD pin 7 → BCM pin 4
# BOARD pin 11 → BCM pin 17
# BOARD pin 12 → BCM pin 18
cam_pin1 = 4   # BOARD pin 7
cam_pin2 = 17  # BOARD pin 11
cam_pin3 = 18  # BOARD pin 12

# Set up servo pins
GPIO.setup(servo_pin1, GPIO.OUT)
GPIO.setup(servo_pin2, GPIO.OUT)

# Set up camera pins
GPIO.setup(cam_pin1, GPIO.OUT)
GPIO.setup(cam_pin2, GPIO.OUT)
GPIO.setup(cam_pin3, GPIO.OUT)

# Create PWM instances for servos
pwm1 = GPIO.PWM(servo_pin1, 50)  # 50Hz frequency
pwm2 = GPIO.PWM(servo_pin2, 50)  # 50Hz frequency

# Start PWMs at 0 (no movement)
pwm1.start(0)
pwm2.start(0)

# Configuration parameters
rotation_speed = 9    # PWM duty cycle for rotation (slightly reduced for safer operation)
rotation_time = 1.0   # Time in seconds for one rotation (moderate duration)
pause_time = 0.2      # Time to pause between actions (reduced for speed)
repetitions = 3       # Number of times to repeat the cycle
camera_init_ms = 45   # Camera initialization delay in milliseconds (optimized based on speed test)

def select_camera(camera_id):
    """Select which camera to use (A or C)"""
    if camera_id == 'A':
        GPIO.output(cam_pin1, 0)
        GPIO.output(cam_pin2, 0)
        GPIO.output(cam_pin3, 1)
        os.system("i2cset -y 1 0x70 0x00 0x04")
    elif camera_id == 'C':
        GPIO.output(cam_pin1, 0)
        GPIO.output(cam_pin2, 1)
        GPIO.output(cam_pin3, 0)
        os.system("i2cset -y 1 0x70 0x00 0x06")
    
    # Allow time for camera to initialize
    time.sleep(camera_init_ms / 1000.0)

def take_photo(camera_id, image_number):
    """Take a photo with the specified camera"""
    # Select the camera
    select_camera(camera_id)
    
    # Capture image (reduced exposure time to 30ms for speed)
    filename = f"{output_dir}/image{image_number}_cam{camera_id}.jpg"
    cmd = f"libcamera-still -n -t 30 --immediate -o {filename}"
    result = os.system(cmd)
    
    # Check if capture succeeded
    success = os.path.exists(filename) and os.path.getsize(filename) > 0
    
    if success:
        print(f"Photo taken with camera {camera_id}: {filename}")
    else:
        print(f"Failed to capture photo with camera {camera_id}")
    
    return success, filename

def rotate_servo(servo_num):
    """Rotate the specified servo"""
    if servo_num == 1:
        print(f"Rotating servo 1")
        pwm1.ChangeDutyCycle(rotation_speed)
        time.sleep(rotation_time)
        
        # Return to neutral position
        pwm1.ChangeDutyCycle(7.5)
        time.sleep(0.1)  # Reduced from 0.2
        pwm1.ChangeDutyCycle(0)
        print("Servo 1 stopped")
    
    elif servo_num == 2:
        print(f"Rotating servo 2")
        pwm2.ChangeDutyCycle(rotation_speed)
        time.sleep(rotation_time)
        
        # Return to neutral position
        pwm2.ChangeDutyCycle(7.5)
        time.sleep(0.1)  # Reduced from 0.2
        pwm2.ChangeDutyCycle(0)
        print("Servo 2 stopped")

def print_timing_info():
    """Print information about the timing of operations"""
    camera_time = camera_init_ms + 30  # Init + capture time
    total_cycle_time = (camera_time * 2) + (rotation_time * 1000 * 2) + (pause_time * 1000 * 4)
    fps_per_camera = 1000 / (total_cycle_time / 2)
    combined_fps = 1000 / (total_cycle_time / 4)
    
    print(f"\nTiming Information:")
    print(f"Camera initialization: {camera_init_ms}ms")
    print(f"Camera capture time: 30ms")
    print(f"Servo rotation time: {rotation_time * 1000}ms")
    print(f"Pause between operations: {pause_time * 1000}ms")
    print(f"Estimated cycle time: {total_cycle_time:.1f}ms")
    print(f"Estimated frames per second per camera: {fps_per_camera:.2f}")
    print(f"Estimated total frames per second: {combined_fps:.2f}")

try:
    # Print timing information at start
    print_timing_info()
    
    image_count = 1
    start_time = time.time()
    
    # Perform the sequence for specified number of repetitions
    for i in range(repetitions):
        print(f"\nCycle {i+1} of {repetitions}")
        
        # Camera A + Servo 1 sequence
        print("Capturing with camera A...")
        success_a, _ = take_photo('A', image_count)
        image_count += 1
        time.sleep(pause_time)
        
        if success_a:
            rotate_servo(1)
            time.sleep(pause_time)
        else:
            print("Skipping servo 1 rotation due to camera failure")
        
        # Camera C + Servo 2 sequence
        print("Capturing with camera C...")
        success_c, _ = take_photo('C', image_count)
        image_count += 1
        time.sleep(pause_time)
        
        if success_c:
            rotate_servo(2)
            time.sleep(pause_time)
        else:
            print("Skipping servo 2 rotation due to camera failure")
    
    # Calculate actual timing
    elapsed_time = time.time() - start_time
    actual_fps = (image_count - 1) / elapsed_time
    print(f"\nTest complete!")
    print(f"Total images captured: {image_count - 1}")
    print(f"Total time elapsed: {elapsed_time:.2f} seconds")
    print(f"Actual frames per second: {actual_fps:.2f}")

except KeyboardInterrupt:
    print("\nProgram stopped by user")

finally:
    # Clean up
    pwm1.stop()
    pwm2.stop()
    GPIO.cleanup()
    print("Resources released")