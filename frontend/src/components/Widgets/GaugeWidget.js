/**
 * Gauge Widget Component
 * Displays a gauge visualization for sensor values
 */

import React from 'react';

function GaugeWidget({ value, min, max, unit, color }) {
  const percentage = ((value - min) / (max - min)) * 100;

  return (
    <div className="flex flex-col items-center">
      <div className="relative w-32 h-32">
        {/* Background circle */}
        <svg className="w-full h-full" viewBox="0 0 100 100">
          <circle cx="50" cy="50" r="45" fill="none" stroke="#e5e7eb" strokeWidth="8" />
          {/* Progress circle */}
          <circle
            cx="50"
            cy="50"
            r="45"
            fill="none"
            stroke={color}
            strokeWidth="8"
            strokeDasharray={`${(percentage / 100) * 282.7} 282.7`}
            strokeLinecap="round"
            transform="rotate(-90 50 50)"
            className="transition-all duration-500"
          />
        </svg>

        {/* Center value */}
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <p className="text-2xl font-bold text-gray-800">{value}</p>
          <p className="text-xs text-gray-500">{unit}</p>
        </div>
      </div>

      {/* Labels */}
      <div className="mt-4 text-center text-sm">
        <p className="text-gray-600">
          <span className="text-xs">Min: {min}</span> • <span className="text-xs">Max: {max}</span>
        </p>
        <p className="text-gray-700 font-semibold mt-1">{percentage.toFixed(0)}%</p>
      </div>
    </div>
  );
}

export default GaugeWidget;
