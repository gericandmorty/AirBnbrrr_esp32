from pzem004t import PZEM
from machine import UART

class PowerMeter:
    def __init__(self, uart_id=2, tx=17, rx=16):
        self.uart = UART(uart_id, baudrate=9600, tx=tx, rx=rx)
        self.dev = PZEM(uart=self.uart)
        self.dev.setAddress(0x05)

    def read(self):
        if self.dev.read():
            return {
                "voltage": self.dev.getVoltage(),
                "current": self.dev.getCurrent(),
                "power": self.dev.getActivePower(),
                "energy": self.dev.getActiveEnergy(),
                "frequency": self.dev.getFrequency(),
                "power_factor": self.dev.getPowerFactor()
            }
        return None