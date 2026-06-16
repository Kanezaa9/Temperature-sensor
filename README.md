# Temperature Display and MQTT Monitoring

## Candidate Name

**KANEZA KESI JEAN CLAUDE**

---

# Project Description

This project implements a temperature monitoring system using an Arduino Uno and a DHT11 sensor.

The Arduino reads temperature data from the DHT11 sensor and displays it on a 16×2 LCD. The candidate's name is shown on the first row and automatically scrolls if it exceeds 16 characters.

The temperature value is transmitted from the Arduino to a PC through USB serial communication. A Python program running on the PC reads the temperature values and publishes them to an MQTT broker hosted on a VPS.

A Flask dashboard hosted on the VPS subscribes to the MQTT topic and displays the temperature values in real time.

---

# System Architecture

```
               +----------------+
               |  DHT11 Sensor  |
               +--------+-------+
                        |
                        v
               +----------------+
               |  Arduino Uno   |
               +----------------+
                 |            |
                 |            |
                 v            v
        +----------------+  +----------------+
        | 16×2 LCD I2C   |  | USB Serial Port|
        +----------------+  +----------------+
                                  |
                                  v
                         +----------------+
                         |  Python Client |
                         +----------------+
                                  |
                                  v
                         +----------------+
                         | MQTT Broker VPS|
                         +----------------+
                                  |
                                  v
                         +----------------+
                         | Flask Dashboard|
                         +----------------+
```

---

# Components Used

* Arduino Uno
* DHT11 Temperature Sensor
* 16×2 I2C LCD
* USB Cable
* Computer (PC)
* VPS MQTT Broker

---

# Arduino Connections

## DHT11 Sensor

| DHT11    | Arduino Uno   |
| -------- | ------------- |
| VCC (+)  | 5V            |
| GND (-)  | GND           |
| DATA (S) | Digital Pin 2 |

## I2C LCD

| LCD Pin | Arduino Uno |
| ------- | ----------- |
| VCC     | 5V          |
| GND     | GND         |
| SDA     | A4          |
| SCL     | A5          |

---

# Serial Communication

* Port: COM3
* Baud Rate: 9600 bps

---

# MQTT Information

* Broker IP Address: 157.173.101.159
* Port: 1883
* Topic:

```
temperature/data
```

---

# Features Implemented

### Part 1: Arduino Side

* Temperature reading from DHT11 sensor.
* Display candidate name on LCD.
* Horizontal scrolling for long names.
* Display temperature on LCD.
* Send temperature values through Serial communication.

### Part 2: PC Side

* Read temperature values from COM3.
* Publish temperature values to MQTT broker.
* Display incoming values in real time.

### Dashboard

* Subscribe to MQTT topic.
* Display current temperature values on a web page.
* Hosted on VPS.

---

# Files Included

## Arduino Folder

```
temperature_display.ino
```

Contains:

* DHT11 reading
* LCD display
* Name scrolling
* Serial transmission

---

## PC_Client Folder

### mqtt_client.py

Responsible for:

* Reading serial data from Arduino
* Publishing temperature to MQTT broker

### dashboardexam.py

Responsible for:

* Subscribing to MQTT topic
* Displaying data through Flask dashboard

---

# Execution Flow

1. DHT11 sensor measures temperature.
2. Arduino Uno reads the temperature.
3. Temperature is displayed on LCD.
4. Arduino sends temperature to PC via Serial.
5. Python client reads Serial data.
6. Python client publishes data to MQTT broker.
7. Dashboard subscribes to MQTT topic.
8. Temperature is displayed in real time.

---

# Screenshots Included

* LCD displaying temperature.
* Arduino Serial Monitor.
* Python MQTT client output.
* VPS terminal output.
* Dashboard page.

---

# Technologies Used

* Arduino IDE
* C++
* Python
* Flask
* Paho MQTT
* Serial Communication
* MQTT Protocol

---

# Author

**KANEZA KESI JEAN CLAUDE**
