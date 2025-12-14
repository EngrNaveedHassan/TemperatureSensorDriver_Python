from .hardware_sim import FakeTemperatureSensor
from .exceptions import SensorError, SensorDisconnectedError

class TemperatureDriver:
    def __init__(self):
        self.sensor = FakeTemperatureSensor()
        self.initialized = False

    def initialize(self):
        """Initialize the temperature sensor driver."""
        if not self.sensor.connected:
            raise SensorDisconnectedError("Sensor not connected.")
        
        self.initialized = True
        return True

    def read_celsius(self):
        """Read temperature in Celsius."""

        if not self.initialized:
            raise SensorError("Driver not initialized.")

        raw = self.sensor.read_raw_temperature()

        if raw is None:
            raise SensorDisconnectedError("Sensor not responding.")

        if raw == "ERR":
            raise SensorError("Corrupted temperature reading.")

        return round(raw, 2)

    def read_fahrenheit(self):
        c = self.read_celsius()
        return round((c * 9/5) + 32, 2)

    def update(self):
        self.sensor.simulate_environment_change()
