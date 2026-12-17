<p align="center"><img src="assets/banner.svg" alt="Raspberry Pi 5 with Sense HAT" width="100%"></p>

> Reading environmental sensors and driving the LED matrix of a Sense HAT on a headless Raspberry Pi 5, with Python.

<table><tr><td><img src="assets/raspberry-pi.jpg" alt="Raspberry Pi 5 with Sense HAT LED matrix" width="100%"></td><td><img src="assets/pi-terminal.jpg" alt="Live sensor readings in the terminal" width="100%"></td></tr><tr><td align="center"><sub>Sense HAT LED matrix on the Pi 5</sub></td><td align="center"><sub>Live readings over SSH, every 2 s</sub></td></tr></table>

## 🔌 Goal
Set up a Raspberry Pi 5 without monitor or keyboard, then display output on the LED matrix and stream live sensor data to the terminal.

## 🛠️ What I set up
- Headless Raspberry Pi 5 setup over Wi-Fi with SSH access
- Python script that scrolls a message across the 8×8 LED matrix
- Python script that reads temperature, humidity and pressure every 2 seconds

## 🧰 Hardware & software
Raspberry Pi 5 · Sense HAT · Python · `sense-hat` library · SSH · Linux

## ▶️ Try it
```bash
sudo apt install sense-hat
python3 src/led_message.py       # scrolls "Hello, Embedded AI!"
python3 src/sensor_readings.py   # prints live readings every 2 s
```

## 🔍 Findings
- LED matrix displays the custom message
- Terminal shows live temperature, humidity and pressure readings
- Identified a temperature bias: readings run high because the sensor sits close to the CPU

## 📄 Documents
[Lab report](docs/lab-report.pdf)

*Embedded Systems, M.Sc. Intelligent Robotics, Deggendorf Institute of Technology, 2025*
