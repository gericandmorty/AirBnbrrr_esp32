from machine import Pin, ADC
import time

class DustSensor:
    def __init__(self, led_pin, analog_pin):
        self.led = Pin(led_pin, Pin.OUT)
        self.adc = ADC(Pin(analog_pin))
        self.adc.atten(ADC.ATTN_11DB)

    def read(self):
        self.led.value(0)
        time.sleep_us(280)
        value = self.adc.read()
        time.sleep_us(40)
        self.led.value(1)
        time.sleep_ms(10)
        return value