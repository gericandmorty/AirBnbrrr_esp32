from dust_sensor_v2 import DustSensor
from dht_sensor_v2 import DHTSensor
from vibration_sensor_v2 import VibrationSensor
from power_meter_v2 import PowerMeter
from temp_probe_sensor_v2 import TemperatureProbe
from api_client import APIClient
from wifi_manager import WiFiManager
import time

class SensorSystem:
    def __init__(self):
        self.dust = DustSensor(4, 34)
        self.dht = DHTSensor(18)
        try:
            self.vibration = VibrationSensor(sda_pin=21, scl_pin=22)
        except Exception as e:
            print("Warning: ADXL345 Vibration Sensor failed to initialize. Falling back. Error:", e)
            self.vibration = None
            
        self.power = PowerMeter()
        self.temp1 = TemperatureProbe(33)
        self.temp2 = TemperatureProbe(25)

        self.api = APIClient("http://airbnbrrr.local:8000/telemetry")
        self.wifi = WiFiManager("allen", "allen555")

    def run(self):
        self.wifi.connect()

        while True:
            start = time.time()
            dht_data = self.dht.read()
            power_data = self.power.read()

            # Safely read vibration data or fallback to 0.0
            vibration_data = 0.0
            if self.vibration is not None:
                try:
                    vibration_data = self.vibration.read()
                except Exception as e:
                    print("Error reading vibration sensor:", e)
                    vibration_data = 0.0

            payload = {
                "dust_sensor": self.dust.read(),
                "dht_temp": dht_data["temperature"],
                "dht_humidity": dht_data["humidity"],
                "vibration": vibration_data,
                "ds18b20_temp1": self.temp1.read(),
                "ds18b20_temp2": self.temp2.read(),
                "pzem_voltage": power_data["voltage"],
                "pzem_current": power_data["current"],
                "pzem_power": power_data["power"],
                "pzem_energy": power_data["energy"],
                "pzem_frequency": power_data["frequency"],
                "pzem_power_factor": power_data["power_factor"]
            }

            print(payload)
            
            end = time.time()
            totalTime = end - start

            print("Execution time:", totalTime, "seconds")
            
            intervalTime = (10 - totalTime) + totalTime
            
            print("Actual Interval: ", intervalTime)
            
            self.api.send(payload)

            time.sleep(intervalTime)