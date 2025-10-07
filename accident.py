import numpy as np
import time
import random

def generate_normal_driving_data():
    """Generates accelerometer data simulating normal driving."""
    ax = random.uniform(-0.5, 0.5)
    ay = random.uniform(-1.2, -0.8)
    az = random.uniform(-0.5, 0.5)
    return ax, ay, az

def generate_accident_data():
    """Generates a spike in accelerometer data simulating an impact."""
    ax = random.uniform(-6.0, 6.0)
    ay = random.uniform(-6.0, 6.0)
    az = random.uniform(4.0, 9.0)
    return ax, ay, az

def detect_accident(ax, ay, az, threshold=6.0):
    """Detects an accident based on a G-force magnitude threshold."""
    magnitude = np.sqrt(ax**2 + ay**2 + az**2)
    return magnitude > threshold, magnitude

def send_alert(location):
    """Simulates sending an alert."""
    print("\n" + "="*40)
    print("!!! ACCIDENT DETECTED !!!")
    print(f"  > High G-force event registered.")
    print(f"  > Alerting first responders with location: {location}")
    print("="*40 + "\n")

def main():
    print("--- IoT Accident Detection Simulator ---")
    print("Simulating driving... Press Ctrl+C to exit.")
    
    mock_location = "34.0522° N, 118.2437° W"
    
    try:
        is_accident_imminent = False
        while True:
            if is_accident_imminent:
                ax, ay, az = generate_accident_data()
                is_accident_imminent = False
            else:
                ax, ay, az = generate_normal_driving_data()
                if random.randint(1, 15) == 1:
                    print("\n[INFO] Simulating a sudden event...")
                    is_accident_imminent = True

            accident_detected, magnitude = detect_accident(ax, ay, az)
            
            print(f"Reading: Ax={ax:.2f}, Ay={ay:.2f}, Az={az:.2f} | Magnitude={magnitude:.2f}g")
            
            if accident_detected:
                send_alert(mock_location)
                time.sleep(5)
            
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n--- Simulator stopped ---")

if __name__ == "__main__":
    main()

