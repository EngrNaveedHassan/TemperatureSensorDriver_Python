class SensorError(Exception):
    """General sensor/driver error."""
    pass

class SensorDisconnectedError(SensorError):
    """Sensor not found / no hardware response."""
    pass
