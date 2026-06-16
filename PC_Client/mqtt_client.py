import serial
import paho.mqtt.client as mqtt

# Arduino serial port
SERIAL_PORT = "COM3"

# MQTT Broker information
BROKER_IP = "157.173.101.159"
BROKER_PORT = 1883     # Use port 8244 first
USERNAME = "user244"
PASSWORD = "R@Z9!7Qk"

# MQTT Topic
MQTT_TOPIC = "temperature/data"

# Open Serial connection
ser = serial.Serial(SERIAL_PORT, 9600)

# Create MQTT client
client = mqtt.Client()

# Login credentials
client.username_pw_set(USERNAME, PASSWORD)

# Connect to broker
client.connect(BROKER_IP, BROKER_PORT, 60)

print("Monitoring temperature...\n")

while True:
    value = ser.readline().decode().strip()

    if value:
        print("Temperature =", value, "°C")
        latest_temperature = value

        # Publish to MQTT broker
        client.publish(MQTT_TOPIC, value)