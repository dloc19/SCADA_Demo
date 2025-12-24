/**
 * Settings Page
 * System configuration and settings
 */

import React, { useState } from 'react';
import { FiSave, FiCheck, FiX } from 'react-icons/fi';

function Settings() {
  const [settings, setSettings] = useState({
    apiUrl: 'http://localhost:8000',
    wsUrl: 'ws://localhost:8000/ws',
    updateInterval: 5,
    theme: 'light',
    alertThreshold: {
      temperature: 35,
      pressure: 1.5,
      vibration: 2.0,
    },
    notifications: {
      email: true,
      sms: false,
      inApp: true,
    },
  });

  const [saved, setSaved] = useState(false);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setSettings((prev) => ({
      ...prev,
      [name]: name === 'updateInterval' ? parseInt(value) : value,
    }));
  };

  const handleThresholdChange = (key, value) => {
    setSettings((prev) => ({
      ...prev,
      alertThreshold: {
        ...prev.alertThreshold,
        [key]: parseFloat(value),
      },
    }));
  };

  const handleNotificationChange = (key) => {
    setSettings((prev) => ({
      ...prev,
      notifications: {
        ...prev.notifications,
        [key]: !prev.notifications[key],
      },
    }));
  };

  const handleSave = async () => {
    setSaved(true);
    setTimeout(() => setSaved(false), 3000);
  };

  return (
    <div className="p-6 bg-gray-50 min-h-screen">
      <h1 className="text-3xl font-bold text-gray-800 mb-6">System Settings</h1>

      {saved && (
        <div className="mb-6 p-4 bg-green-100 text-green-700 rounded-lg flex items-center gap-2">
          <FiCheck /> Settings saved successfully!
        </div>
      )}

      <div className="space-y-6">
        {/* Connection Settings */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold mb-4 text-gray-800">Connection Settings</h2>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">API URL</label>
              <input
                type="text"
                name="apiUrl"
                value={settings.apiUrl}
                onChange={handleInputChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">WebSocket URL</label>
              <input
                type="text"
                name="wsUrl"
                value={settings.wsUrl}
                onChange={handleInputChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Update Interval (seconds)</label>
              <input
                type="number"
                name="updateInterval"
                value={settings.updateInterval}
                onChange={handleInputChange}
                min="1"
                max="60"
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>
        </div>

        {/* Alert Thresholds */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold mb-4 text-gray-800">Alert Thresholds</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Temperature (°C)</label>
              <input
                type="number"
                value={settings.alertThreshold.temperature}
                onChange={(e) => handleThresholdChange('temperature', e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Pressure (bar)</label>
              <input
                type="number"
                value={settings.alertThreshold.pressure}
                step="0.1"
                onChange={(e) => handleThresholdChange('pressure', e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Vibration (mm/s)</label>
              <input
                type="number"
                value={settings.alertThreshold.vibration}
                step="0.1"
                onChange={(e) => handleThresholdChange('vibration', e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>
        </div>

        {/* Notifications */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold mb-4 text-gray-800">Notification Preferences</h2>
          <div className="space-y-3">
            {Object.entries(settings.notifications).map(([key, value]) => (
              <div key={key} className="flex items-center">
                <input
                  type="checkbox"
                  id={key}
                  checked={value}
                  onChange={() => handleNotificationChange(key)}
                  className="w-4 h-4 text-blue-500 border-gray-300 rounded focus:ring-2 focus:ring-blue-500"
                />
                <label htmlFor={key} className="ml-3 text-gray-700 capitalize">
                  {key} Notifications
                </label>
              </div>
            ))}
          </div>
        </div>

        {/* Theme */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold mb-4 text-gray-800">Appearance</h2>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Theme</label>
            <select
              name="theme"
              value={settings.theme}
              onChange={handleInputChange}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="light">Light</option>
              <option value="dark">Dark</option>
              <option value="auto">Auto</option>
            </select>
          </div>
        </div>

        {/* Save Button */}
        <div className="flex gap-2">
          <button
            onClick={handleSave}
            className="flex items-center gap-2 bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 rounded-lg transition"
          >
            <FiSave /> Save Settings
          </button>
          <button className="flex items-center gap-2 bg-gray-300 hover:bg-gray-400 text-gray-700 px-6 py-2 rounded-lg transition">
            <FiX /> Cancel
          </button>
        </div>
      </div>
    </div>
  );
}

export default Settings;
