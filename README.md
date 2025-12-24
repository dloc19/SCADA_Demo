# SCADA IoT

Industrial real-time SCADA system with FastAPI backend, React frontend, MQTT broker, and InfluxDB.

## Quick Start

```bash
# Clone & run
cd c:\Users\dloc\Desktop\SCADA_Project
docker-compose up -d

# Check services
docker-compose ps
```

## Access

| Service | URL |
|---------|-----|
| Dashboard | http://localhost:3000 |
| API Docs | http://localhost:8000/docs |
| InfluxDB | http://localhost:8086 (admin/scada_password) |

## Requirements

- Docker Desktop v20.10+
- 4GB RAM, 10GB disk

## Architecture

- **Frontend**: React.js + Recharts + Tailwind CSS
- **Backend**: FastAPI + Uvicorn + Pydantic
- **Database**: InfluxDB (time-series)
- **Message Broker**: Mosquitto MQTT
- **Container**: Docker + Docker Compose

## API Endpoints

```
GET  /api/v1/realtime/{measurement}     # Real-time data
GET  /api/v1/history                    # Historical data
GET  /api/v1/statistics/{measurement}   # Statistics
GET  /api/v1/devices                    # Device list
GET  /api/v1/alerts                     # Alerts
WS   /api/v1/ws                         # WebSocket
```

## Testing

```bash
# Health check
curl http://localhost:8000/health

# Get data
curl http://localhost:8000/api/v1/realtime/temperature

# View history
curl "http://localhost:8000/api/v1/history?measurement=temperature&duration=24h"
```

## Project Structure

```
.
├── infrastructure/      # MQTT & InfluxDB configs
├── backend/            # FastAPI server
├── frontend/           # React dashboard
├── edge_simulator/     # Data generator
├── docker-compose.yml  # Orchestration
└── .env               # Configuration
```

## Useful Commands

```bash
# View logs
docker-compose logs -f backend

# Restart service
docker-compose restart backend

# Stop all
docker-compose down

# Rebuild
docker-compose up -d --build
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Docker not running | Restart Docker Desktop |
| Port in use | `netstat -ano \| findstr :8000` |
| Backend crash | `docker-compose logs backend` |
| InfluxDB error | `docker-compose restart influxdb` |

## Configuration

Edit `.env`:

```env
INFLUXDB_URL=http://influxdb:8086
MQTT_BROKER_HOST=mosquitto
API_PORT=8000
REACT_APP_API_URL=http://localhost:8000
```