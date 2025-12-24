"""
Edge Simulator - Simulates IoT sensors and sends data via MQTT
"""

import os
import json
import time
import random
import logging
from datetime import datetime
import paho.mqtt.client as mqtt
from dotenv import load_dotenv
from utils.generator import DataGenerator

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
MQTT_BROKER = os.getenv("MQTT_BROKER_HOST", "mosquitto")
MQTT_PORT = int(os.getenv("MQTT_BROKER_PORT", 1883))
MQTT_USERNAME = os.getenv("MQTT_USERNAME", "")
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "")
SIMULATOR_INTERVAL = int(os.getenv("SIMULATOR_INTERVAL", 5))
MQTT_TOPIC_PREFIX = os.getenv("SIMULATOR_MQTT_TOPIC_PREFIX", "scada/sensors")

# Device definitions
DEVICES = [
    {"id": "PUMP_01", "location": "Hall_A", "type": "pump"},
    {"id": "MOTOR_01", "location": "Hall_B", "type": "motor"},
    {"id": "REACTOR_01", "location": "Lab_01", "type": "reactor"},
    {"id": "COOLER_01", "location": "Hall_C", "type": "cooler"},
]

# Measurement types
MEASUREMENTS = ["temperature", "pressure", "vibration", "humidity", "power"]


class EdgeSimulator:
    def __init__(self):
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_disconnect = self.on_disconnect
        self.client.on_publish = self.on_publish
        
        self.data_generator = DataGenerator()
        self.is_connected = False
    
    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            self.is_connected = True
            logger.info("✓ Connected to MQTT broker")
        else:
            logger.error(f"✗ Failed to connect, return code {rc}")
    
    def on_disconnect(self, client, userdata, rc):
        self.is_connected = False
        if rc != 0:
            logger.warning(f"Unexpected MQTT disconnection. Code: {rc}")
    
    def on_publish(self, client, userdata, mid):
        pass  # Publish confirmation
    
    def connect(self):
        """Connect to MQTT broker"""
        try:
            logger.info(f"Connecting to MQTT broker at {MQTT_BROKER}:{MQTT_PORT}...")
            
            if MQTT_USERNAME and MQTT_PASSWORD:
                self.client.username_pw_set(MQTT_USERNAME, MQTT_PASSWORD)
            
            self.client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
            self.client.loop_start()
            
            # Wait for connection
            timeout = 10
            for _ in range(timeout):
                if self.is_connected:
                    return True
                time.sleep(1)
            
            logger.error("✗ Failed to connect within timeout")
            return False
            
        except Exception as e:
            logger.error(f"✗ Connection error: {e}")
            return False
    
    def publish_sensor_data(self, device, measurement, value):
        """Publish sensor data to MQTT"""
        topic = f"{MQTT_TOPIC_PREFIX}/{device['id']}/{measurement}"
        
        payload = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "device_id": device["id"],
            "location": device["location"],
            "device_type": device["type"],
            "measurement": measurement,
            "value": round(value, 2),
            "unit": self._get_unit(measurement)
        }
        
        try:
            self.client.publish(topic, json.dumps(payload), qos=1)
            logger.debug(f"Published {measurement} for {device['id']}: {value}")
        except Exception as e:
            logger.error(f"Failed to publish: {e}")
    
    def _get_unit(self, measurement):
        """Get unit of measurement"""
        units = {
            "temperature": "°C",
            "pressure": "bar",
            "vibration": "mm/s",
            "humidity": "%",
            "power": "kW"
        }
        return units.get(measurement, "")
    
    def simulate(self):
        """Main simulation loop"""
        if not self.connect():
            logger.error("Cannot start simulation without MQTT connection")
            return
        
        logger.info("✓ Edge simulator started")
        logger.info(f"Publishing data every {SIMULATOR_INTERVAL} seconds...")
        
        try:
            while True:
                for device in DEVICES:
                    for measurement in MEASUREMENTS:
                        # Generate realistic sensor data
                        value = self.data_generator.generate(measurement, device["type"])
                        self.publish_sensor_data(device, measurement, value)
                
                time.sleep(SIMULATOR_INTERVAL)
                
        except KeyboardInterrupt:
            logger.info("\n✓ Simulator stopped by user")
        except Exception as e:
            logger.error(f"✗ Simulator error: {e}")
        finally:
            self.client.loop_stop()
            self.client.disconnect()
            logger.info("✓ Disconnected from MQTT broker")


if __name__ == "__main__":
    simulator = EdgeSimulator()
    simulator.simulate()
