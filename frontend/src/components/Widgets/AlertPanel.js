/**
 * Alert Panel Component
 * Displays recent alerts and notifications
 */

import React, { useState, useEffect } from 'react';
import { FiAlertTriangle, FiAlertCircle, FiCheck } from 'react-icons/fi';

function AlertPanel() {
  const [alerts, setAlerts] = useState([
    {
      id: 1,
      device: 'MOTOR_01',
      message: 'Vibration threshold exceeded',
      severity: 'HIGH',
      timestamp: new Date(Date.now() - 300000),
    },
    {
      id: 2,
      device: 'REACTOR_01',
      message: 'Temperature rising',
      severity: 'MEDIUM',
      timestamp: new Date(Date.now() - 900000),
    },
  ]);

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'CRITICAL':
        return 'bg-red-100 text-red-700 border-red-300';
      case 'HIGH':
        return 'bg-orange-100 text-orange-700 border-orange-300';
      case 'MEDIUM':
        return 'bg-yellow-100 text-yellow-700 border-yellow-300';
      case 'LOW':
        return 'bg-blue-100 text-blue-700 border-blue-300';
      default:
        return 'bg-gray-100 text-gray-700 border-gray-300';
    }
  };

  const getSeverityIcon = (severity) => {
    if (severity === 'CRITICAL' || severity === 'HIGH') {
      return <FiAlertTriangle className="text-lg" />;
    }
    return <FiAlertCircle className="text-lg" />;
  };

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h3 className="text-lg font-semibold mb-4">Recent Alerts</h3>

      {alerts.length === 0 ? (
        <div className="text-center py-8 text-gray-500">
          <FiCheck className="mx-auto text-3xl mb-2 text-green-500" />
          <p>No active alerts</p>
        </div>
      ) : (
        <div className="space-y-3">
          {alerts.map((alert) => (
            <div
              key={alert.id}
              className={`p-3 rounded-lg border-l-4 border-current ${getSeverityColor(alert.severity)}`}
            >
              <div className="flex items-start gap-3">
                {getSeverityIcon(alert.severity)}
                <div className="flex-1 min-w-0">
                  <p className="font-semibold text-sm">{alert.device}</p>
                  <p className="text-xs mt-0.5 opacity-90">{alert.message}</p>
                  <p className="text-xs mt-1 opacity-75">
                    {Math.round((Date.now() - alert.timestamp) / 60000)} min ago
                  </p>
                </div>
                <span className="text-xs font-bold uppercase whitespace-nowrap">{alert.severity}</span>
              </div>
            </div>
          ))}
        </div>
      )}

      <button className="w-full mt-4 px-4 py-2 text-sm text-blue-600 hover:bg-blue-50 rounded-lg transition font-medium">
        View All Alerts
      </button>
    </div>
  );
}

export default AlertPanel;
