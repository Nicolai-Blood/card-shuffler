#!/usr/bin/env python3
import RPi.GPIO as GPIO
# import subprocess
import time
import os
import sys

# Create output directory
output_dir = "camera_speed_test"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Initialize GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(7, GPIO.OUT)
GPIO.setup(11, GPIO.OUT)
GPIO.setup(12, GPIO.OUT)

# Starting delay times (milliseconds)
init_delay = 200  # Camera initialization delay
switch_delay = 100  # Delay between camera switches

def take_photo(camera_id, init_ms, test_num):
    """Take a photo with specified initialization delay"""
    # Set GPIO pins based on camera ID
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

    # Convert milliseconds to seconds for sleep
    time.sleep(init_ms / 1000.0)

    # Capture image
    filename = f"{output_dir}/test{test_num}_cam{camera_id}_{init_ms}ms.jpg"
    cmd = f"libcamera-still -n -t 50 --immediate -o {filename}"
    result = os.system(cmd)

    # Check if capture succeeded
    success = os.path.exists(filename) and os.path.getsize(filename) > 0

    return success, filename

def speed_test():
    """Run speed tests with progressively faster timings"""
    current_init_delay = init_delay

    print("Starting camera speed tests")
    # print("===========================")

    test_num = 1
    while current_init_delay >= 20:  # Don't go below 20ms
        print(f"\nTest #{test_num} with {current_init_delay}ms initialization delay")

        # Try camera A
        success_a, file_a = take_photo('A', current_init_delay, test_num)
        time.sleep(switch_delay / 1000.0)

        # Try camera C
        success_c, file_c = take_photo('C', current_init_delay, test_num)

        # Report results
        print(f"Camera A: {'SUCCESS' if success_a else 'FAILED'}")
        print(f"Camera C: {'SUCCESS' if success_c else 'FAILED'}")

        # If either failed, we've reached the limit
        if not success_a or not success_c:
            print(f"\nReached speed limit at {current_init_delay}ms initialization delay")
            print(f"Recommended setting: {current_init_delay + 20}ms for reliability")
            break

        # Otherwise, speed up for next test
        test_num += 1
        current_init_delay = int(current_init_delay * 0.75)  # Reduce by 25%

    print("\nSpeed test complete!")
    print(f"Fastest reliable initialization time: {current_init_delay + 20}ms")

    # Calculate theoretical max captures per second
    max_rate = 1000 / ((current_init_delay + 20) + 50)  # init time + capture time
    print(f"Theoretical maximum: {max_rate:.2f} images per second per camera")
    print(f"                     {max_rate * 2:.2f} total images per second alternating cameras")

try:
    speed_test()
finally:
    GPIO.cleanup()
