/**
 * Sensor Card Component
 * Displays individual sensor readings
 */

import React from 'react';

function SensorCard({ measurement }) {
  const getStatusColor = (value, name) => {
    if (name === 'Temperature' && value > 30) return 'text-red-500';
    if (name === 'Pressure' && value > 1.2) return 'text-orange-500';
    if (name === 'Vibration' && value > 1.5) return 'text-red-500';
    return 'text-green-500';
  };

  return (
    <div className="bg-white p-4 rounded-lg shadow border-l-4 border-blue-500 hover:shadow-lg transition">
      <div className="flex justify-between items-start">
        <div>
          <p className="text-gray-600 text-sm">{measurement.name}</p>
          <div className="flex items-baseline gap-1 mt-1">
            <p className={`text-2xl font-bold ${getStatusColor(measurement.value, measurement.name)}`}>
              {measurement.value}
            </p>
            <p className="text-gray-500 text-sm">{measurement.unit}</p>
          </div>
          <p className="text-xs text-gray-500 mt-2">{measurement.device} • {measurement.location}</p>
        </div>
        <div className="text-right">
          <div className="inline-block px-2 py-1 bg-green-100 text-green-700 text-xs rounded font-semibold">
            Online
          </div>
        </div>
      </div>
    </div>
  );
}

export default SensorCard;
