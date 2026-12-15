"""Stream live temperature, humidity and pressure from the Sense HAT."""
import time

from sense_hat import SenseHat

sense = SenseHat()

while True:
    temp = sense.get_temperature()
    humidity = sense.get_humidity()
    pressure = sense.get_pressure()
    print(f"Temp: {temp:.1f} C  Humidity: {humidity:.1f}%  Pressure: {pressure:.1f} hPa")
    time.sleep(2)
