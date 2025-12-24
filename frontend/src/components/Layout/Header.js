/**
 * Header Component
 * Top navigation header
 */

import React from 'react';
import { FiMenu, FiBell, FiUser, FiWifi, FiWifiOff } from 'react-icons/fi';

function Header({ onMenuClick, isConnected }) {
  const [notificationOpen, setNotificationOpen] = React.useState(false);

  return (
    <header className="bg-white border-b border-gray-200 shadow-sm">
      <div className="flex items-center justify-between px-6 py-4">
        {/* Left side */}
        <div className="flex items-center gap-4">
          <button
            onClick={onMenuClick}
            className="md:hidden text-gray-700 hover:text-gray-900"
          >
            <FiMenu size={24} />
          </button>
          <h2 className="text-xl font-semibold text-gray-800">Industrial IoT SCADA</h2>
        </div>

        {/* Right side */}
        <div className="flex items-center gap-6">
          {/* Connection Status */}
          <div className="flex items-center gap-2">
            {isConnected ? (
              <>
                <FiWifi className="text-green-500" size={20} />
                <span className="text-sm text-green-600 font-medium">Connected</span>
              </>
            ) : (
              <>
                <FiWifiOff className="text-red-500" size={20} />
                <span className="text-sm text-red-600 font-medium">Offline</span>
              </>
            )}
          </div>

          {/* Notifications */}
          <div className="relative">
            <button
              onClick={() => setNotificationOpen(!notificationOpen)}
              className="relative text-gray-700 hover:text-gray-900"
            >
              <FiBell size={24} />
              <span className="absolute top-0 right-0 w-2 h-2 bg-red-500 rounded-full"></span>
            </button>

            {notificationOpen && (
              <div className="absolute right-0 mt-2 w-80 bg-white rounded-lg shadow-lg z-10">
                <div className="p-4 border-b">
                  <h3 className="font-semibold">Notifications</h3>
                </div>
                <div className="max-h-80 overflow-y-auto">
                  <div className="p-4 border-b hover:bg-gray-50 cursor-pointer">
                    <p className="text-sm font-medium">Alert: High Temperature</p>
                    <p className="text-xs text-gray-500">REACTOR_01 • 2 minutes ago</p>
                  </div>
                  <div className="p-4 border-b hover:bg-gray-50 cursor-pointer">
                    <p className="text-sm font-medium">Device Online: MOTOR_01</p>
                    <p className="text-xs text-gray-500">Hall_B • 15 minutes ago</p>
                  </div>
                  <div className="p-4">
                    <button className="text-sm text-blue-600 hover:text-blue-700 w-full text-center">
                      View All Notifications
                    </button>
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* User Menu */}
          <div className="flex items-center gap-2 px-3 py-2 rounded-lg bg-gray-100 hover:bg-gray-200 cursor-pointer">
            <FiUser size={20} className="text-gray-700" />
            <span className="text-sm text-gray-700 hidden sm:inline">Admin</span>
          </div>
        </div>
      </div>
    </header>
  );
}

export default Header;
