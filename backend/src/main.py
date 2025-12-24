"""
FastAPI Application Entry Point
Main application server for Industrial IoT SCADA System
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from src.config import settings
from src.core.mqtt_client import MQTTClient
from src.core.influx_client import InfluxDBClient
from src.api.v1.endpoints import router as v1_router
from src.api.v1.websocket import websocket_manager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize clients
mqtt_client = MQTTClient(settings)
influx_client = InfluxDBClient(settings)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events
    """
    # Startup
    logger.info("🚀 Starting SCADA Backend Server...")
    
    try:
        # Connect to InfluxDB
        if await influx_client.connect():
            logger.info("✓ Connected to InfluxDB")
        else:
            logger.error("✗ Failed to connect to InfluxDB")
        
        # Connect to MQTT Broker
        if mqtt_client.connect():
            logger.info("✓ Connected to MQTT Broker")
            mqtt_client.subscribe_to_sensor_data()
        else:
            logger.error("✗ Failed to connect to MQTT Broker")
        
    except Exception as e:
        logger.error(f"Startup error: {e}")
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down SCADA Backend Server...")
    try:
        mqtt_client.disconnect()
        await influx_client.disconnect()
        logger.info("✓ All connections closed")
    except Exception as e:
        logger.error(f"Shutdown error: {e}")


# Create FastAPI app
app = FastAPI(
    title="Industrial IoT SCADA System API",
    description="Real-time data collection and analysis API",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(v1_router, prefix="/api/v1", tags=["v1"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Industrial IoT SCADA System API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "mqtt": mqtt_client.is_connected,
        "influxdb": await influx_client.is_connected()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_env == "development"
    )
