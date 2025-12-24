/**
 * Dashboard Page
 * Main monitoring dashboard with real-time sensor data
 */

import React, { useState, useEffect } from 'react';
import { FiRefreshCw, FiAlertTriangle } from 'react-icons/fi';
import SensorCard from '../components/Widgets/SensorCard';
import GaugeWidget from '../components/Widgets/GaugeWidget';
import LineChart from '../components/Charts/LineChart';
import AlertPanel from '../components/Widgets/AlertPanel';
import { useRealtimeData } from '../services/api';

function Dashboard() {
  const [measurements, setMeasurements] = useState([]);
  const [loading, setLoading] = useState(true);
  const { data: realtimeData } = useRealtimeData();

  useEffect(() => {
    // Initialize with sample measurements
    setMeasurements([
      { id: 1, name: 'Temperature', device: 'PUMP_01', value: 25.5, unit: '°C', location: 'Hall_A' },
      { id: 2, name: 'Pressure', device: 'PUMP_01', value: 1.2, unit: 'bar', location: 'Hall_A' },
      { id: 3, name: 'Vibration', device: 'MOTOR_01', value: 0.8, unit: 'mm/s', location: 'Hall_B' },
      { id: 4, name: 'Humidity', device: 'REACTOR_01', value: 65, unit: '%', location: 'Lab_01' },
      { id: 5, name: 'Power', device: 'COOLER_01', value: 150, unit: 'kW', location: 'Hall_C' },
    ]);
    setLoading(false);
  }, []);

  const handleRefresh = () => {
    setLoading(true);
    // Refresh data from API
    setTimeout(() => setLoading(false), 500);
  };

  return (
    <div className="p-6 bg-gray-50 min-h-screen">
      {/* Header */}
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-gray-800">SCADA Dashboard</h1>
          <p className="text-gray-600 mt-1">Real-time Industrial IoT Monitoring</p>
        </div>
        <button
          onClick={handleRefresh}
          disabled={loading}
          className="flex items-center gap-2 bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded-lg transition"
        >
          <FiRefreshCw className={loading ? 'animate-spin' : ''} />
          Refresh
        </button>
      </div>

      {/* Alert Summary */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div className="bg-white p-4 rounded-lg shadow border-l-4 border-red-500">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-600 text-sm">Critical Alerts</p>
              <p className="text-2xl font-bold text-red-500">2</p>
            </div>
            <FiAlertTriangle className="text-red-500 text-2xl" />
          </div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow border-l-4 border-orange-500">
          <div>
            <p className="text-gray-600 text-sm">Warnings</p>
            <p className="text-2xl font-bold text-orange-500">5</p>
          </div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow border-l-4 border-green-500">
          <div>
            <p className="text-gray-600 text-sm">Online Devices</p>
            <p className="text-2xl font-bold text-green-500">4</p>
          </div>
        </div>
        <div className="bg-white p-4 rounded-lg shadow border-l-4 border-blue-500">
          <div>
            <p className="text-gray-600 text-sm">Data Points (24h)</p>
            <p className="text-2xl font-bold text-blue-500">2.3K</p>
          </div>
        </div>
      </div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Column - Sensor Readings */}
        <div className="lg:col-span-1 space-y-4">
          <h2 className="text-xl font-bold text-gray-800">Current Readings</h2>
          {measurements.map((measurement) => (
            <SensorCard key={measurement.id} measurement={measurement} />
          ))}
        </div>

        {/* Middle Column - Charts */}
        <div className="lg:col-span-1 space-y-6">
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold mb-4">Temperature Trend</h3>
            <LineChart
              data={[
                { time: '00:00', value: 24 },
                { time: '04:00', value: 23 },
                { time: '08:00', value: 25 },
                { time: '12:00', value: 28 },
                { time: '16:00', value: 26 },
                { time: '20:00', value: 25 },
              ]}
              height={300}
            />
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold mb-4">Pressure Trend</h3>
            <LineChart
              data={[
                { time: '00:00', value: 1.0 },
                { time: '04:00', value: 1.1 },
                { time: '08:00', value: 1.2 },
                { time: '12:00', value: 1.3 },
                { time: '16:00', value: 1.2 },
                { time: '20:00', value: 1.1 },
              ]}
              height={300}
            />
          </div>
        </div>

        {/* Right Column - Gauges & Alerts */}
        <div className="lg:col-span-1 space-y-6">
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold mb-4">Temperature Gauge</h3>
            <GaugeWidget value={25.5} min={0} max={50} unit="°C" color="bg-blue-500" />
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold mb-4">Power Level</h3>
            <GaugeWidget value={75} min={0} max={100} unit="%" color="bg-green-500" />
          </div>

          <AlertPanel />
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
