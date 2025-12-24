"""
Data Generator - Generates realistic sensor data
"""

import math
import random
import numpy as np


class DataGenerator:
    """Generates realistic time-series data for various sensor types"""
    
    def __init__(self):
        self.base_values = {
            "temperature": 25.0,
            "pressure": 1.0,
            "vibration": 0.5,
            "humidity": 50.0,
            "power": 100.0
        }
        
        self.ranges = {
            "temperature": (15, 35),
            "pressure": (0.8, 1.5),
            "vibration": (0.1, 2.0),
            "humidity": (30, 80),
            "power": (50, 200)
        }
        
        self.noise_levels = {
            "temperature": 0.5,
            "pressure": 0.05,
            "vibration": 0.1,
            "humidity": 2.0,
            "power": 5.0
        }
    
    def generate(self, measurement_type, device_type=None):
        """
        Generate a realistic sensor value
        
        Args:
            measurement_type: Type of measurement (temperature, pressure, etc.)
            device_type: Type of device (pump, motor, reactor, cooler)
        
        Returns:
            Generated sensor value
        """
        if measurement_type not in self.base_values:
            raise ValueError(f"Unknown measurement type: {measurement_type}")
        
        # Get base value with sine wave (simulates periodic behavior)
        base = self.base_values[measurement_type]
        time_component = math.sin(random.random() * math.pi) * (self.ranges[measurement_type][1] - self.ranges[measurement_type][0]) * 0.1
        
        # Add device-specific adjustments
        device_factor = self._get_device_factor(device_type, measurement_type)
        
        # Add random noise
        noise = random.gauss(0, self.noise_levels[measurement_type])
        
        # Combine all components
        value = base + time_component + (base * device_factor) + noise
        
        # Clamp to valid range
        min_val, max_val = self.ranges[measurement_type]
        value = max(min_val, min(max_val, value))
        
        return value
    
    def _get_device_factor(self, device_type, measurement_type):
        """Get device-specific adjustment factor"""
        
        factors = {
            "pump": {
                "temperature": 0.1,
                "pressure": 0.15,
                "vibration": 0.2,
                "humidity": 0.0,
                "power": 0.3
            },
            "motor": {
                "temperature": 0.15,
                "pressure": 0.0,
                "vibration": 0.25,
                "humidity": -0.1,
                "power": 0.4
            },
            "reactor": {
                "temperature": 0.3,
                "pressure": 0.2,
                "vibration": 0.05,
                "humidity": 0.15,
                "power": 0.25
            },
            "cooler": {
                "temperature": -0.2,
                "pressure": 0.1,
                "vibration": 0.1,
                "humidity": 0.2,
                "power": 0.15
            }
        }
        
        if device_type and device_type in factors:
            return factors[device_type].get(measurement_type, 0.0)
        
        return 0.0
    
    def generate_trend(self, measurement_type, points=100, trend_type="sine"):
        """
        Generate a trend of values
        
        Args:
            measurement_type: Type of measurement
            points: Number of data points to generate
            trend_type: Type of trend ("sine", "linear", "random")
        
        Returns:
            List of generated values
        """
        values = []
        base = self.base_values[measurement_type]
        min_val, max_val = self.ranges[measurement_type]
        
        for i in range(points):
            if trend_type == "sine":
                value = base + (max_val - min_val) * 0.2 * math.sin(i / points * 2 * math.pi)
            elif trend_type == "linear":
                value = base + (max_val - base) * i / points
            else:  # random
                value = random.uniform(min_val, max_val)
            
            value += random.gauss(0, self.noise_levels[measurement_type])
            value = max(min_val, min(max_val, value))
            values.append(round(value, 2))
        
        return values
