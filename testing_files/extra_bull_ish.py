# Set up GPIO
# GPIO.setmode(GPIO.BCM)
# Flask commands
# export FLASK_APP=app.py
# flask run --host=0.0.0.0

# LEFT_MOTOR_PIN = 16  # Controls left deck feeder

# RIGHT_MOTOR_PIN = 19  # Controls right deck feeder


# Set up GPIO
# GPIO.setmode(GPIO.BCM)
# GPIO.setwarnings(False)
# GPIO.setup(LEFT_MOTOR_PIN, GPIO.OUT)
# GPIO.setup(RIGHT_MOTOR_PIN, GPIO.OUT)
# GPIO.setup(SHUFFLE_MOTOR_PIN, GPIO.OUT)


# def run_hardware_cycle(repetitions=3):
#     try:
#         # Print timing information at start
#         print_timing_info()
        
#         image_count = 1
#         start_time = time.time()
        
#         # Perform the sequence for specified number of repetitions
#         for i in range(repetitions):
#             print(f"\nCycle {i+1} of {repetitions}")
            
#             # Camera A + Servo 1 sequence
#             print("Capturing with camera A...")
#             success_a, _ = take_photo('A', image_count)
#             image_count += 1
#             time.sleep(pause_time)
            
#             if success_a:
#                 rotate_servo(1)
#                 time.sleep(pause_time)
#             else:
#                 print("Skipping servo 1 rotation due to camera failure")
            
#             # Camera C + Servo 2 sequence
#             print("Capturing with camera C...")
#             success_c, _ = take_photo('C', image_count)
#             image_count += 1
#             time.sleep(pause_time)
            
#             if success_c:
#                 rotate_servo(2)
#                 time.sleep(pause_time)
#             else:
#                 print("Skipping servo 2 rotation due to camera failure")
        
#         # Calculate actual timing
#         elapsed_time = time.time() - start_time
#         actual_fps = (image_count - 1) / elapsed_time
#         print(f"\nTest complete!")
#         print(f"Total images captured: {image_count - 1}")
#         print(f"Total time elapsed: {elapsed_time:.2f} seconds")
#         print(f"Actual frames per second: {actual_fps:.2f}")
    
#     except KeyboardInterrupt:
#         print("\nProgram stopped by user")
    
#     finally:
#         # Clean up
#         servo1.stop()
#         servo2.stop()
#         GPIO.cleanup()
#         print("Resources released")


# def select_camera(camera_id):
#     """Select which camera to use (A or C)"""
#     if camera_id == 'A':
#         GPIO.output(cam_pin1, 0)
#         GPIO.output(cam_pin2, 0)
#         GPIO.output(cam_pin3, 1)
#         os.system("i2cset -y 1 0x70 0x00 0x04")
#     elif camera_id == 'C':
#         GPIO.output(cam_pin1, 0)
#         GPIO.output(cam_pin2, 1)
#         GPIO.output(cam_pin3, 0)
#         os.system("i2cset -y 1 0x70 0x00 0x06")
    
#     # small pause allow time to init camera
#     time.sleep(camera_init_ms / 1000.0)

# def take_photo(camera_id, image_number):
#     """Take a photo with the specified camera"""
#     # Select the camera
#     select_camera(camera_id)
    
#     # Capture image (reduced exposure time to 30ms for speed)
#     filename = f"{output_dir}/image{image_number}_cam{camera_id}.jpg"
#     cmd = f"libcamera-still -n -t 30 --immediate -o {filename}"
#     result = os.system(cmd)
    
#     # Check if capture succeeded
#     success = os.path.exists(filename) and os.path.getsize(filename) > 0
    
#     if success:
#         print(f"Photo taken with camera {camera_id}: {filename}")
#     else:
#         print(f"Failed to capture photo with camera {camera_id}")
    
#     return success, filename



# ROTATE LEFT/RIGHT
# def rotate_left_servo(spin_time=1.0, sleep_time=0.35):
#     """Rotate only the left servo (servo 1)"""
#     print(f"Rotating left servo for {spin_time} seconds")
#     servo1.ChangeDutyCycle(rotation_speed)
#     time.sleep(spin_time) 
#     servo1.ChangeDutyCycle(7.5)
#     time.sleep(sleep_time)
#     servo1.ChangeDutyCycle(0)
#     print("Left servo stopped")
#     time.sleep(sleep_time)  

# def rotate_right_servo(spin_time=1.0, sleep_time=0.35):
#     """Rotate only the right servo (servo 2)"""
#     print(f"Rotating right servo for {spin_time} seconds")
#     servo2.ChangeDutyCycle(rotation_speed)  
#     time.sleep(spin_time)
#     servo2.ChangeDutyCycle(7.5)  
#     time.sleep(sleep_time)
#     servo2.ChangeDutyCycle(0)  
#     print("Right servo stopped")  
#     time.sleep(sleep_time)


# def rotate_left_servo(spin_time=1.0, sleep_time=0.35):
#     """Rotate only the left servo (servo 1)"""
#     print(f"Rotating left servo for {spin_time} seconds")
    
#     # Start with a proper neutral position
#     servo1.ChangeDutyCycle(7.5)
#     time.sleep(0.2)  # Give it time to center
    
#     # Move forward (value > 7.5 for consistent forward direction)
#     servo1.ChangeDutyCycle(9.5)  # More definitive forward value
#     time.sleep(spin_time)
    
#     # Return to neutral and KEEP IT THERE
#     servo1.ChangeDutyCycle(7.5)  
#     time.sleep(sleep_time)
    
#     print("Left servo stopped")
    
# def rotate_right_servo(spin_time=1.0, sleep_time=0.35):
#     """Rotate only the right servo (servo 2)"""
#     print(f"Rotating right servo for {spin_time} seconds")
    
#     # Start with a proper neutral position
#     servo2.ChangeDutyCycle(7.5)
#     time.sleep(0.2)  # Give it time to center
    
#     # Move forward (value > 7.5 for consistent forward direction)
#     servo2.ChangeDutyCycle(9.5)  # More definitive forward value
#     time.sleep(spin_time)
    
#     # Return to neutral and KEEP IT THERE
#     servo2.ChangeDutyCycle(7.5)  
#     time.sleep(sleep_time)
    
#     print("Right servo stopped")