"""
WebSocket Management
Handles real-time data push to connected clients
"""

import logging
import asyncio
import json
from typing import Set, Dict
from fastapi import WebSocket, WebSocketDisconnect

logger = logging.getLogger(__name__)


class WebSocketManager:
    """Manages WebSocket connections and broadcasting"""
    
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
        self.client_subscriptions: Dict[WebSocket, Set[str]] = {}
    
    async def connect(self, websocket: WebSocket):
        """Accept and register a WebSocket connection"""
        await websocket.accept()
        self.active_connections.add(websocket)
        self.client_subscriptions[websocket] = set()
        logger.info(f"WebSocket client connected. Total: {len(self.active_connections)}")
    
    async def disconnect(self, websocket: WebSocket):
        """Remove a WebSocket connection"""
        self.active_connections.discard(websocket)
        self.client_subscriptions.pop(websocket, None)
        logger.info(f"WebSocket client disconnected. Total: {len(self.active_connections)}")
    
    async def subscribe(self, websocket: WebSocket, measurement: str):
        """Subscribe a client to a measurement"""
        if websocket not in self.client_subscriptions:
            self.client_subscriptions[websocket] = set()
        
        self.client_subscriptions[websocket].add(measurement)
        logger.debug(f"Client subscribed to {measurement}")
        
        await websocket.send_json({
            "type": "subscription",
            "measurement": measurement,
            "status": "subscribed"
        })
    
    async def unsubscribe(self, websocket: WebSocket, measurement: str):
        """Unsubscribe a client from a measurement"""
        if websocket in self.client_subscriptions:
            self.client_subscriptions[websocket].discard(measurement)
    
    async def broadcast_to_subscribers(self, measurement: str, data: dict):
        """Broadcast data to clients subscribed to this measurement"""
        message = {
            "type": "sensor_data",
            "measurement": measurement,
            "data": data
        }
        
        disconnected = []
        
        for websocket, subscriptions in self.client_subscriptions.items():
            if measurement in subscriptions:
                try:
                    await websocket.send_json(message)
                except Exception as e:
                    logger.error(f"Error sending WebSocket message: {e}")
                    disconnected.append(websocket)
        
        # Clean up disconnected clients
        for websocket in disconnected:
            await self.disconnect(websocket)
    
    async def broadcast_to_all(self, data: dict):
        """Broadcast data to all connected clients"""
        disconnected = []
        
        for websocket in self.active_connections:
            try:
                await websocket.send_json(data)
            except Exception as e:
                logger.error(f"Error sending WebSocket message: {e}")
                disconnected.append(websocket)
        
        # Clean up disconnected clients
        for websocket in disconnected:
            await self.disconnect(websocket)
    
    async def send_alert(self, alert_data: dict):
        """Broadcast an alert to all clients"""
        message = {
            "type": "alert",
            "data": alert_data
        }
        await self.broadcast_to_all(message)
    
    async def handle_client_message(self, websocket: WebSocket, message: dict):
        """Handle incoming client messages"""
        msg_type = message.get("type")
        
        if msg_type == "subscribe":
            measurement = message.get("measurement")
            if measurement:
                await self.subscribe(websocket, measurement)
        
        elif msg_type == "unsubscribe":
            measurement = message.get("measurement")
            if measurement:
                await self.unsubscribe(websocket, measurement)
        
        elif msg_type == "ping":
            await websocket.send_json({"type": "pong"})


# Global WebSocket manager instance
websocket_manager = WebSocketManager()
