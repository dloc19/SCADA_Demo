/**
 * Main App Component
 * Root component for the SCADA Dashboard
 */

import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './index.css';
import Layout from './components/Layout/Layout';
import Dashboard from './pages/Dashboard';
import History from './pages/History';
import Settings from './pages/Settings';

function App() {
  const [isConnected, setIsConnected] = useState(false);

  useEffect(() => {
    // Check if backend is available
    const checkConnection = async () => {
      try {
        const response = await fetch(`${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/health`);
        setIsConnected(response.ok);
      } catch (error) {
        console.error('Backend connection failed:', error);
        setIsConnected(false);
      }
    };

    checkConnection();
    const interval = setInterval(checkConnection, 10000); // Check every 10 seconds

    return () => clearInterval(interval);
  }, []);

  return (
    <Router>
      <div className="App">
        {!isConnected && (
          <div className="fixed top-0 left-0 right-0 bg-red-500 text-white p-2 z-50">
            ⚠️ Backend connection failed. Please check if the server is running.
          </div>
        )}
        <Layout isConnected={isConnected}>
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/history" element={<History />} />
            <Route path="/settings" element={<Settings />} />
          </Routes>
        </Layout>
      </div>
    </Router>
  );
}

export default App;
