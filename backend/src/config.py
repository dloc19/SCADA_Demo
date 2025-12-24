"""
Configuration Management
Loads settings from environment variables
"""

from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # API Configuration
    api_host: str = os.getenv("API_HOST", "0.0.0.0")
    api_port: int = int(os.getenv("API_PORT", "8000"))
    api_env: str = os.getenv("API_ENV", "development")
    
    # InfluxDB Configuration
    influxdb_url: str = os.getenv("INFLUXDB_URL", "http://influxdb:8086")
    influxdb_org: str = os.getenv("INFLUXDB_ORG", "scada_org")
    influxdb_bucket: str = os.getenv("INFLUXDB_BUCKET", "scada_data")
    influxdb_token: str = os.getenv("INFLUXDB_TOKEN", "scada_admin_token")
    influxdb_username: str = os.getenv("INFLUXDB_USERNAME", "admin")
    influxdb_password: str = os.getenv("INFLUXDB_PASSWORD", "scada_password")
    
    # MQTT Configuration
    mqtt_broker_host: str = os.getenv("MQTT_BROKER_HOST", "mosquitto")
    mqtt_broker_port: int = int(os.getenv("MQTT_BROKER_PORT", "1883"))
    mqtt_username: str = os.getenv("MQTT_USERNAME", "")
    mqtt_password: str = os.getenv("MQTT_PASSWORD", "")
    mqtt_topic_prefix: str = os.getenv("SIMULATOR_MQTT_TOPIC_PREFIX", "scada/sensors")
    
    # Alert Configuration
    alert_temperature_threshold: float = 35.0
    alert_pressure_threshold: float = 1.5
    alert_vibration_threshold: float = 2.0
    
    class Config:
        case_sensitive = False


settings = Settings()
