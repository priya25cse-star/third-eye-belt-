Project Name: ThirdEye Belt: AI-Powered Assistive Wearable  
Overview
Traditional navigation aids for the visually impaired often detect obstacles but fail to provide environmental context. The ThirdEye Belt is a discreet, ergonomic, and low-cost solution that transforms visual data into auditory narratives. Mounted on a comfortable belt buckle, the device uses an ESP32-CAM and a suite of sensors to identify objects, recognize faces, and provide haptic safety alerts in real-time.  
Key Features
Scene Intelligence: Captures surroundings using an ESP32-CAM and utilizes cloud-based machine learning for object and facial recognition.  
Haptic Safety Layer: Uses an ultrasonic sensor (HC-SR04) and a vibration motor to provide immediate feedback when obstacles are within 1 meter.  
Emergency SOS: Integrated GPS (Neo-6M) and GSM (SIM800L) modules allow for real-time location tracking and emergency alerts to caretakers.  
Lightweight & Affordable: Uses low-power microcontrollers instead of bulky, high-power alternatives like Raspberry Pi.  
Hardware Components  
Microcontroller: ESP32 (Dual-core, Wi-Fi & BT)
Camera: ESP32-CAM (2MP Camera)
Sensors: Ultrasonic Sensor (HC-SR04), GPS Module (Neo-6M)
Connectivity: GSM Module (SIM800L)
Feedback: Vibration Motor (3V Disc Motor)
Input: Momentary Push Button
How It Works
Continuous Scanning: The ultrasonic sensor scans for physical obstacles.  
Haptic Alert: If an object is detected within 1 meter, the vibration motor triggers.  
Visual Capture: When the user presses the push button, the ESP32-CAM captures a frame.  
Cloud Analysis: The image is sent via GSM to a cloud API (e.g., Google Vision) for scene description.  
Audio Output: The cloud-generated description is converted to speech and played back to the user.  
Conceptual Cloud Processing Code (Python)
This script demonstrates how the cloud backend processes images received from the belt using the Google Vision API and converts the result to speech.