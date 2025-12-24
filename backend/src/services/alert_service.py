"""
Alert Service
Generates and manages system alerts and alarms
"""

import logging
from datetime import datetime
from enum import Enum
from typing import List, Dict, Optional

logger = logging.getLogger(__name__)


class AlertSeverity(str, Enum):
    """Alert severity levels"""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class AlertType(str, Enum):
    """Alert types"""
    THRESHOLD_EXCEEDED = "THRESHOLD_EXCEEDED"
    ANOMALY_DETECTED = "ANOMALY_DETECTED"
    DEVICE_OFFLINE = "DEVICE_OFFLINE"
    CONNECTION_LOST = "CONNECTION_LOST"
    INVALID_DATA = "INVALID_DATA"


class AlertService:
    """Service for managing alerts and notifications"""
    
    def __init__(self):
        self.alerts: List[Dict] = []
        self.max_alerts = 1000  # Keep only recent alerts
        self.alert_history: Dict[str, Dict] = {}  # Track alert states
    
    def create_alert(
        self,
        device_id: str,
        alert_type: AlertType,
        severity: AlertSeverity,
        message: str,
        value: Optional[float] = None,
        threshold: Optional[float] = None
    ) -> Dict:
        """
        Create a new alert
        
        Args:
            device_id: Device that triggered the alert
            alert_type: Type of alert
            severity: Severity level
            message: Alert message
            value: Current value that triggered alert
            threshold: Threshold value
        
        Returns:
            Alert dictionary
        """
        alert = {
            "id": len(self.alerts),
            "timestamp": datetime.utcnow().isoformat(),
            "device_id": device_id,
            "type": alert_type.value,
            "severity": severity.value,
            "message": message,
            "value": value,
            "threshold": threshold,
            "acknowledged": False
        }
        
        self.alerts.append(alert)
        
        # Keep only recent alerts
        if len(self.alerts) > self.max_alerts:
            self.alerts = self.alerts[-self.max_alerts:]
        
        # Track alert state
        alert_key = f"{device_id}_{alert_type.value}"
        self.alert_history[alert_key] = alert
        
        logger.warning(f"Alert created: {device_id} - {message} (Severity: {severity.value})")
        
        return alert
    
    def threshold_exceeded_alert(
        self,
        device_id: str,
        measurement: str,
        value: float,
        threshold: float
    ) -> Dict:
        """Create a threshold exceeded alert"""
        
        severity = self._get_severity_for_value(value, threshold)
        message = f"{measurement} exceeded threshold: {value:.2f} > {threshold:.2f}"
        
        return self.create_alert(
            device_id=device_id,
            alert_type=AlertType.THRESHOLD_EXCEEDED,
            severity=severity,
            message=message,
            value=value,
            threshold=threshold
        )
    
    def anomaly_detected_alert(
        self,
        device_id: str,
        measurement: str,
        z_score: float,
        value: float
    ) -> Dict:
        """Create an anomaly detection alert"""
        
        severity = AlertSeverity.MEDIUM if z_score < 5 else AlertSeverity.HIGH
        message = f"Anomaly detected in {measurement}: Z-score={z_score:.2f}, Value={value:.2f}"
        
        return self.create_alert(
            device_id=device_id,
            alert_type=AlertType.ANOMALY_DETECTED,
            severity=severity,
            message=message,
            value=value
        )
    
    def device_offline_alert(self, device_id: str) -> Dict:
        """Create a device offline alert"""
        message = f"Device {device_id} is offline"
        
        return self.create_alert(
            device_id=device_id,
            alert_type=AlertType.DEVICE_OFFLINE,
            severity=AlertSeverity.HIGH,
            message=message
        )
    
    def get_recent_alerts(self, limit: int = 100, severity: Optional[str] = None) -> List[Dict]:
        """
        Get recent alerts
        
        Args:
            limit: Maximum number of alerts to return
            severity: Filter by severity level
        
        Returns:
            List of recent alerts
        """
        alerts = self.alerts[-limit:]
        
        if severity:
            alerts = [a for a in alerts if a["severity"] == severity]
        
        return list(reversed(alerts))
    
    def get_device_alerts(self, device_id: str, limit: int = 50) -> List[Dict]:
        """Get alerts for a specific device"""
        alerts = [a for a in self.alerts if a["device_id"] == device_id]
        return list(reversed(alerts[-limit:]))
    
    def acknowledge_alert(self, alert_id: int):
        """Mark an alert as acknowledged"""
        if alert_id < len(self.alerts):
            self.alerts[alert_id]["acknowledged"] = True
            logger.info(f"Alert {alert_id} acknowledged")
    
    def clear_old_alerts(self, max_age_hours: int = 24):
        """Remove alerts older than specified hours"""
        from datetime import timedelta
        cutoff = datetime.utcnow() - timedelta(hours=max_age_hours)
        
        initial_count = len(self.alerts)
        self.alerts = [
            a for a in self.alerts
            if datetime.fromisoformat(a["timestamp"].replace("Z", "+00:00")) > cutoff
        ]
        
        removed = initial_count - len(self.alerts)
        if removed > 0:
            logger.info(f"Cleared {removed} old alerts")
    
    def _get_severity_for_value(self, value: float, threshold: float) -> AlertSeverity:
        """Determine alert severity based on how much value exceeds threshold"""
        
        excess_percentage = ((value - threshold) / threshold) * 100
        
        if excess_percentage > 50:
            return AlertSeverity.CRITICAL
        elif excess_percentage > 30:
            return AlertSeverity.HIGH
        elif excess_percentage > 10:
            return AlertSeverity.MEDIUM
        else:
            return AlertSeverity.LOW
    
    def get_active_alerts(self) -> Dict:
        """Get summary of active (unacknowledged) alerts"""
        active = [a for a in self.alerts if not a["acknowledged"]]
        
        by_severity = {}
        for alert in active:
            severity = alert["severity"]
            by_severity[severity] = by_severity.get(severity, 0) + 1
        
        return {
            "total": len(active),
            "by_severity": by_severity,
            "alerts": active[-20:]  # Return 20 most recent
        }


# Global alert service instance
alert_service = AlertService()
