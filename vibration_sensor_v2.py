from machine import Pin, SoftI2C
import time
import math
from adxl345 import ADXL345  # Your ADXL345 driver

class VibrationSensor:
    def __init__(self, sda_pin=21, scl_pin=22):
        self.i2c = SoftI2C(scl=Pin(scl_pin), sda=Pin(sda_pin))
        devices = self.i2c.scan()
        if not devices:
            raise Exception("ADXL345 not detected! I2C scan: []")
        self.accel = ADXL345(self.i2c)
        self.prev_mag = 0
        self.counter = 0

    def read(self):
        x, y, z = self.accel.read()
        mag = math.sqrt(x*x + y*y + z*z)
        vibration = abs(mag - self.prev_mag)
        self.prev_mag = mag
        
        if(self.counter <=0):
            self.counter +=1
            return 0
        
        return vibration