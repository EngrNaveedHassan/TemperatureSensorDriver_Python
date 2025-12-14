import random
import time

class FakeTemperatureSensor:
    def __init__(self):
        self.base_temp = 25.0
        self.connected = True

    def read_raw_temperature(self):
        """Simulates reading from a hardware register."""

        if not self.connected:
            return None  # Like hardware not responding

        # Add +/- 0.4°C noise
        noise = random.uniform(-0.4, 0.4)
        temperature = self.base_temp + noise

        # 2% chance of corrupted data
        if random.random() < 0.02:
            return "ERR"

        return temperature

    def simulate_environment_change(self):
        """Temperature changes over time (like real sensor)."""
        self.base_temp += random.uniform(-0.2, 0.2)
