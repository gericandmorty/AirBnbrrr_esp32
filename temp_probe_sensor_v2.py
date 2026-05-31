from machine import Pin
import onewire
import ds18x20
import time

class TemperatureProbe:
    def __init__(self, pin):
        self.ow = onewire.OneWire(Pin(pin))
        self.ds = ds18x20.DS18X20(self.ow)

    def read(self):
        roms = self.ds.scan()
        if not roms:
            return None
        self.ds.convert_temp()
        time.sleep(1)
        return self.ds.read_temp(roms[0])