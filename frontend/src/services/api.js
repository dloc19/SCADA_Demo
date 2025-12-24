/**
 * API Service
 * Handles all API communication with the backend
 */

import React from 'react';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

export const useRealtimeData = () => {
  // This would normally use React Query for state management
  const [data, setData] = React.useState(null);

  React.useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch(`${API_URL}/realtime/temperature`);
        const result = await response.json();
        setData(result);
      } catch (error) {
        console.error('Failed to fetch realtime data:', error);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  return { data };
};

export const getHistoryData = async (measurement, duration = '24h') => {
  try {
    const response = await fetch(`${API_URL}/history?measurement=${measurement}&duration=${duration}`);
    return await response.json();
  } catch (error) {
    console.error('Failed to fetch history:', error);
    return null;
  }
};

export const getStatistics = async (measurement, duration = '24h') => {
  try {
    const response = await fetch(`${API_URL}/statistics/${measurement}?duration=${duration}`);
    return await response.json();
  } catch (error) {
    console.error('Failed to fetch statistics:', error);
    return null;
  }
};

export const getDevices = async () => {
  try {
    const response = await fetch(`${API_URL}/devices`);
    return await response.json();
  } catch (error) {
    console.error('Failed to fetch devices:', error);
    return null;
  }
};

export const getAlerts = async (duration = '1h') => {
  try {
    const response = await fetch(`${API_URL}/alerts?duration=${duration}`);
    return await response.json();
  } catch (error) {
    console.error('Failed to fetch alerts:', error);
    return null;
  }
};

export const postSensorData = async (data) => {
  try {
    const response = await fetch(`${API_URL}/sensor-data`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
    return await response.json();
  } catch (error) {
    console.error('Failed to post sensor data:', error);
    return null;
  }
};
