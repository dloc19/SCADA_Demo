"""
MQTT Client Module
Handles MQTT connection and message subscription
"""

import json
import logging
import paho.mqtt.client as mqtt
from typing import Callable, Optional

logger = logging.getLogger(__name__)


class MQTTClient:
    """MQTT Client for subscribing to sensor data"""
    
    def __init__(self, settings):
        self.settings = settings
        self.client = mqtt.Client()
        self.is_connected = False
        self.message_callback: Optional[Callable] = None
        
        # Set up callbacks
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
    
    def _on_connect(self, client, userdata, flags, rc):
        """MQTT connection callback"""
        if rc == 0:
            self.is_connected = True
            logger.info("✓ MQTT Client connected")
        else:
            logger.error(f"✗ MQTT Connection failed with code {rc}")
    
    def _on_disconnect(self, client, userdata, rc):
        """MQTT disconnection callback"""
        self.is_connected = False
        if rc != 0:
            logger.warning(f"Unexpected MQTT disconnection. Code: {rc}")
    
    def _on_message(self, client, userdata, msg):
        """MQTT message callback"""
        try:
            payload = json.loads(msg.payload.decode())
            
            # Call registered callback if exists
            if self.message_callback:
                self.message_callback(msg.topic, payload)
                
        except json.JSONDecodeError:
            logger.error(f"Failed to parse MQTT message: {msg.payload}")
        except Exception as e:
            logger.error(f"Error processing MQTT message: {e}")
    
    def connect(self) -> bool:
        """Connect to MQTT broker"""
        try:
            logger.info(f"Connecting to MQTT at {self.settings.mqtt_broker_host}:{self.settings.mqtt_broker_port}")
            
            # Set credentials if provided
            if self.settings.mqtt_username and self.settings.mqtt_password:
                self.client.username_pw_set(
                    self.settings.mqtt_username,
                    self.settings.mqtt_password
                )
            
            self.client.connect(
                self.settings.mqtt_broker_host,
                self.settings.mqtt_broker_port,
                keepalive=60
            )
            
            self.client.loop_start()
            return True
            
        except Exception as e:
            logger.error(f"✗ MQTT Connection error: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from MQTT broker"""
        try:
            self.client.loop_stop()
            self.client.disconnect()
            logger.info("✓ MQTT Client disconnected")
        except Exception as e:
            logger.error(f"Error disconnecting from MQTT: {e}")
    
    def subscribe_to_sensor_data(self, callback: Optional[Callable] = None):
        """Subscribe to sensor data topics"""
        self.message_callback = callback
        topic = f"{self.settings.mqtt_topic_prefix}/#"
        self.client.subscribe(topic)
        logger.info(f"✓ Subscribed to {topic}")
    
    def publish(self, topic: str, payload: dict):
        """Publish a message to MQTT"""
        try:
            self.client.publish(topic, json.dumps(payload), qos=1)
        except Exception as e:
            logger.error(f"Failed to publish message: {e}")
