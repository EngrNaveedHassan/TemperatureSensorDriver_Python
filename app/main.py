import sys
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT)

from driver.temp_driver import TemperatureDriver
import time

driver = TemperatureDriver()

print("Initializing temperature sensor driver...")

try:
    driver.initialize()
    print("Driver initialized successfully.\n")

except Exception as e:
    print("Error initializing driver:", e)
    exit()

print("Reading sensor data...\n")

while True:
    try:
        c = driver.read_celsius()
        f = driver.read_fahrenheit()
        print(f"Temperature: {c} °C | {f} °F")

    except Exception as e:
        print("Error:", e)

    driver.update()
    time.sleep(1)
