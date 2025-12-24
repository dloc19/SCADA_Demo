"""
Data Processor Service
Validates, processes, and detects anomalies in sensor data
"""

import logging
from datetime import datetime
from typing import Dict, List, Tuple

logger = logging.getLogger(__name__)


class DataProcessor:
    """Processes and validates sensor data"""
    
    def __init__(self, config):
        self.config = config
        self.outlier_threshold = 3.0  # Standard deviations
        self.data_history: Dict[str, List[float]] = {}
    
    def process_sensor_data(self, data: dict) -> Tuple[bool, dict]:
        """
        Process incoming sensor data
        
        Args:
            data: Raw sensor data
        
        Returns:
            Tuple of (is_valid, processed_data)
        """
        try:
            # Validate data structure
            required_fields = ["device_id", "measurement", "value"]
            if not all(field in data for field in required_fields):
                logger.warning(f"Missing required fields in sensor data")
                return False, {}
            
            # Validate value
            try:
                value = float(data["value"])
            except (ValueError, TypeError):
                logger.warning(f"Invalid sensor value: {data['value']}")
                return False, {}
            
            # Add timestamp if missing
            if "timestamp" not in data:
                data["timestamp"] = datetime.utcnow().isoformat()
            
            return True, data
            
        except Exception as e:
            logger.error(f"Error processing sensor data: {e}")
            return False, {}
    
    def detect_anomalies(self, device_id: str, measurement: str, value: float) -> Dict:
        """
        Detect anomalies in sensor data
        
        Args:
            device_id: Device identifier
            measurement: Type of measurement
            value: Sensor value
        
        Returns:
            Anomaly detection results
        """
        key = f"{device_id}_{measurement}"
        
        anomalies = {
            "is_anomaly": False,
            "anomaly_type": None,
            "details": {}
        }
        
        # Track data history
        if key not in self.data_history:
            self.data_history[key] = []
        
        self.data_history[key].append(value)
        
        # Keep only last 100 values
        if len(self.data_history[key]) > 100:
            self.data_history[key].pop(0)
        
        # Need at least 5 values for statistics
        if len(self.data_history[key]) < 5:
            return anomalies
        
        # Calculate statistics
        history = self.data_history[key]
        mean = sum(history) / len(history)
        variance = sum((x - mean) ** 2 for x in history) / len(history)
        stddev = variance ** 0.5
        
        # Detect outliers (Z-score > threshold)
        if stddev > 0:
            z_score = abs((value - mean) / stddev)
            if z_score > self.outlier_threshold:
                anomalies["is_anomaly"] = True
                anomalies["anomaly_type"] = "outlier"
                anomalies["details"] = {
                    "z_score": round(z_score, 2),
                    "mean": round(mean, 2),
                    "stddev": round(stddev, 2),
                    "value": value
                }
        
        return anomalies
    
    def check_thresholds(self, measurement: str, value: float) -> Dict:
        """
        Check if value exceeds configured thresholds
        
        Args:
            measurement: Type of measurement
            value: Sensor value
        
        Returns:
            Threshold check results
        """
        threshold_config = {
            "temperature": self.config.alert_temperature_threshold,
            "pressure": self.config.alert_pressure_threshold,
            "vibration": self.config.alert_vibration_threshold,
        }
        
        result = {
            "threshold_exceeded": False,
            "measurement": measurement,
            "value": value,
            "threshold": None
        }
        
        if measurement in threshold_config:
            threshold = threshold_config[measurement]
            if value > threshold:
                result["threshold_exceeded"] = True
                result["threshold"] = threshold
        
        return result
    
    def aggregate_data(self, data_list: List[dict], aggregation: str = "mean") -> float:
        """
        Aggregate multiple data points
        
        Args:
            data_list: List of data points
            aggregation: Type of aggregation (mean, sum, min, max)
        
        Returns:
            Aggregated value
        """
        if not data_list:
            return 0
        
        values = [d.get("value", 0) for d in data_list if isinstance(d.get("value"), (int, float))]
        
        if not values:
            return 0
        
        if aggregation == "mean":
            return sum(values) / len(values)
        elif aggregation == "sum":
            return sum(values)
        elif aggregation == "min":
            return min(values)
        elif aggregation == "max":
            return max(values)
        else:
            return sum(values) / len(values)


# Global data processor instance
data_processor = None


def get_data_processor():
    """Get or create data processor instance"""
    global data_processor
    if data_processor is None:
        from src.config import settings
        data_processor = DataProcessor(settings)
    return data_processor
