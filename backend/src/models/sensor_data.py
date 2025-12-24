"""
Sensor Data Models
Pydantic models for data validation
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any


class SensorDataRequest(BaseModel):
    """Incoming sensor data request model"""
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    device_id: str = Field(..., description="Device identifier")
    location: str = Field(..., description="Device location")
    device_type: str = Field(..., description="Type of device")
    measurement: str = Field(..., description="Measurement type")
    value: float = Field(..., description="Sensor value")
    unit: Optional[str] = Field(None, description="Unit of measurement")
    
    class Config:
        json_schema_extra = {
            "example": {
                "timestamp": "2024-12-24T10:30:00Z",
                "device_id": "PUMP_01",
                "location": "Hall_A",
                "device_type": "pump",
                "measurement": "temperature",
                "value": 25.5,
                "unit": "°C"
            }
        }


class SensorDataResponse(BaseModel):
    """Sensor data response model"""
    device_id: str
    measurement: str
    value: float
    timestamp: datetime
    unit: Optional[str] = None


class HistoryQuery(BaseModel):
    """History query parameters"""
    measurement: str = Field(..., description="Measurement name")
    start: Optional[str] = Field(None, description="Start time (RFC3339)")
    stop: Optional[str] = Field(None, description="Stop time (RFC3339)")
    duration: Optional[str] = Field("24h", description="Duration (e.g., 1h, 24h)")


class AlertData(BaseModel):
    """Alert data model"""
    device_id: str
    alarm_type: str
    severity: str = Field(..., description="LOW, MEDIUM, HIGH, CRITICAL")
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    value: Optional[float] = None
    threshold: Optional[float] = None


class RealtimeData(BaseModel):
    """Real-time data message for WebSocket"""
    type: str = "sensor_data"
    data: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.utcnow)
