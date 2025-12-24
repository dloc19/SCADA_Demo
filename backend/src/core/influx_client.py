"""
InfluxDB Client Module
Handles connection and data operations with InfluxDB
"""

import logging
from influxdb_client import InfluxDBClient as InfluxClient
from influxdb_client.client.write_api import SYNCHRONOUS
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class InfluxDBClient:
    """InfluxDB Client for time-series data operations"""
    
    def __init__(self, settings):
        self.settings = settings
        self.client = None
        self.write_api = None
        self.query_api = None
        self._is_connected = False
    
    async def connect(self) -> bool:
        """Connect to InfluxDB"""
        try:
            logger.info(f"Connecting to InfluxDB at {self.settings.influxdb_url}")
            
            self.client = InfluxClient(
                url=self.settings.influxdb_url,
                token=self.settings.influxdb_token,
                org=self.settings.influxdb_org
            )
            
            # Get API clients
            self.write_api = self.client.write_api(write_options=SYNCHRONOUS)
            self.query_api = self.client.query_api()
            
            # Test connection
            if self._test_connection():
                self._is_connected = True
                logger.info("✓ Connected to InfluxDB")
                return True
            else:
                logger.error("✗ Failed to verify InfluxDB connection")
                return False
                
        except Exception as e:
            logger.error(f"✗ InfluxDB Connection error: {e}")
            return False
    
    def _test_connection(self) -> bool:
        """Test InfluxDB connection"""
        try:
            # Use health endpoint instead of ping
            health = self.client.health()
            logger.info(f"InfluxDB health: {health.status}")
            return health.status == "pass"
        except Exception as e:
            logger.error(f"InfluxDB health check failed: {e}")
            return False
    
    async def disconnect(self):
        """Disconnect from InfluxDB"""
        try:
            if self.client:
                self.client.close()
                self._is_connected = False
                logger.info("✓ Disconnected from InfluxDB")
        except Exception as e:
            logger.error(f"Error disconnecting from InfluxDB: {e}")
    
    async def is_connected(self) -> bool:
        """Check if connected to InfluxDB"""
        return self._is_connected
    
    async def write_sensor_data(self, measurement: str, tags: dict, fields: dict, timestamp: datetime = None):
        """
        Write sensor data to InfluxDB
        
        Args:
            measurement: Measurement name
            tags: Tag dictionary
            fields: Field dictionary with values
            timestamp: Timestamp (defaults to now)
        """
        try:
            if not timestamp:
                timestamp = datetime.utcnow()
            
            # Create line protocol
            tag_str = ",".join([f"{k}={v}" for k, v in tags.items()])
            field_str = ",".join([f"{k}={v}" for k, v in fields.items()])
            
            line = f"{measurement},{tag_str} {field_str} {int(timestamp.timestamp() * 1e9)}"
            
            self.write_api.write(
                bucket=self.settings.influxdb_bucket,
                org=self.settings.influxdb_org,
                write_precision="ns",
                record=line
            )
            
        except Exception as e:
            logger.error(f"Error writing to InfluxDB: {e}")
    
    async def query_latest_data(self, measurement: str, duration: str = "1h") -> list:
        """
        Query latest sensor data
        
        Args:
            measurement: Measurement name
            duration: Duration to query (e.g., "1h", "24h")
        
        Returns:
            List of records
        """
        try:
            query = f'''
            from(bucket: "{self.settings.influxdb_bucket}")
            |> range(start: -{duration})
            |> filter(fn: (r) => r._measurement == "{measurement}")
            |> last()
            '''
            
            result = self.query_api.query(query)
            return result
            
        except Exception as e:
            logger.error(f"Error querying InfluxDB: {e}")
            return []
    
    async def query_time_range(self, measurement: str, start: str, stop: str) -> list:
        """
        Query data within a time range
        
        Args:
            measurement: Measurement name
            start: Start time (RFC3339 format)
            stop: Stop time (RFC3339 format)
        
        Returns:
            List of records
        """
        try:
            query = f'''
            from(bucket: "{self.settings.influxdb_bucket}")
            |> range(start: {start}, stop: {stop})
            |> filter(fn: (r) => r._measurement == "{measurement}")
            '''
            
            result = self.query_api.query(query)
            return result
            
        except Exception as e:
            logger.error(f"Error querying InfluxDB time range: {e}")
            return []
    
    async def get_statistics(self, measurement: str, duration: str = "24h") -> dict:
        """Get statistics for a measurement"""
        try:
            query = f'''
            from(bucket: "{self.settings.influxdb_bucket}")
            |> range(start: -{duration})
            |> filter(fn: (r) => r._measurement == "{measurement}")
            |> stats()
            '''
            
            result = self.query_api.query(query)
            return {"data": result}
            
        except Exception as e:
            logger.error(f"Error getting statistics: {e}")
            return {}
