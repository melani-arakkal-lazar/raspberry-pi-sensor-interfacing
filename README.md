# Sensor Interfacing with Raspberry Pi 5 and Sense HAT

Reading environmental sensors and driving the LED matrix of a Sense HAT on a headless Raspberry Pi 5, with Python.

## Goal
Set up a Raspberry Pi 5 without monitor or keyboard, then display output on the LED matrix and stream live sensor data to the terminal.

## Methods
- Headless Raspberry Pi 5 setup over Wi-Fi with SSH access
- Python script that scrolls a message across the 8×8 LED matrix
- Python script that reads temperature, humidity and pressure every 2 seconds

## Tools
Raspberry Pi 5 · Sense HAT · Python · `sense-hat` library · SSH · Linux

## Usage
```bash
sudo apt install sense-hat
python3 src/led_message.py       # scrolls "Hello, Embedded AI!"
python3 src/sensor_readings.py   # prints live readings every 2 s
```

## Results
- LED matrix displays the custom message
- Terminal shows live temperature, humidity and pressure readings
- Identified a temperature bias: readings run high because the sensor sits close to the CPU

## Documents
[Lab report](docs/lab-report.pdf)

*Embedded Systems, M.Sc. Intelligent Robotics, Deggendorf Institute of Technology, 2025*
