from picamera2 import Picamera2
import time
# Not successful in making multicam adapter work
def test_basic_camera():
    try:
        print("Initializing camera...")
        picam2 = Picamera2()

        # Get available cameras
        cam_info = picam2.global_camera_info()
        print(f"Available cameras: {cam_info}")

        # Create a very simple configuration
        config = picam2.create_preview_configuration()
        print("Applying configuration...")
        picam2.configure(config)

        print("Starting camera...")
        picam2.start()

        print("Camera started successfully!")
        print("Waiting 3 seconds...")
        time.sleep(3)

        print("Stopping camera...")
        picam2.stop()
        picam2.close()

        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

print("Basic camera test - NO GPIO operations")
result = test_basic_camera()
print(f"Test result: {'PASSED' if result else 'FAILED'}")
