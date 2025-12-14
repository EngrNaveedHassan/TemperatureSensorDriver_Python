# Temperature Sensor Driver Simulation (Python)

This project simulates a temperature sensor driver for a university System Programming assignment.  
It models a three-layer architecture:

1. **Hardware Layer Simulation**
2. **Driver Layer**
3. **User Application Layer**

## How It Works

### ✓ Hardware Simulation
A virtual sensor generates realistic temperature values with noise and random errors.

### ✓ Driver Layer
The driver:
- Initializes the sensor  
- Reads temperature  
- Handles corrupted data  
- Converts Celsius ↔ Fahrenheit  

### ✓ Application Layer
Displays temperature every second.

## Run the project
-> python3 app/main.py
