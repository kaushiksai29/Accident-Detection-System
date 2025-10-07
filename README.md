# Automatic Accident Detection System (IoT Simulation)
This project simulates an IoT system for automatic vehicle accident detection. It demonstrates the core logic of using sensor data (accelerometer) to detect high-G-force events indicative of a crash and trigger an alert.

# Features
- Sensor Data Simulation: Generates mock accelerometer data for normal driving and high-impact events.

- Accident Detection Algorithm: Implements a simple but effective threshold-based detection logic based on the magnitude of the acceleration vector.

- Alert Simulation: Simulates sending an alert to first responders with a mock GPS location.

# How to Run
1. Clone the repository and cd into it.

2. Install dependencies: pip install -r requirements.txt

3. Run the simulator: python simulator.py

4. Observe the output: The script prints sensor readings in real-time. Periodically, it will simulate a high-impact event and print an alert. Press Ctrl+C to stop.
