/**
 * Sidebar Component
 * Navigation sidebar
 */

import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { FiActivity, FiBarChart2, FiSettings, FiX } from 'react-icons/fi';

function Sidebar({ isOpen, onClose }) {
  const location = useLocation();

  const navItems = [
    { path: '/', label: 'Dashboard', icon: FiActivity },
    { path: '/history', label: 'History', icon: FiBarChart2 },
    { path: '/settings', label: 'Settings', icon: FiSettings },
  ];

  return (
    <>
      {/* Overlay */}
      {isOpen && (
        <div
          className="fixed inset-0 bg-black bg-opacity-50 z-40 md:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <div
        className={`fixed md:relative w-64 h-full bg-gray-900 text-white transition-transform z-50 ${
          isOpen ? 'translate-x-0' : '-translate-x-full md:translate-x-0'
        }`}
      >
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b border-gray-700">
          <h1 className="text-xl font-bold">SCADA System</h1>
          <button
            onClick={onClose}
            className="md:hidden text-gray-400 hover:text-white"
          >
            <FiX size={24} />
          </button>
        </div>

        {/* Navigation */}
        <nav className="mt-8">
          {navItems.map(({ path, label, icon: Icon }) => (
            <Link
              key={path}
              to={path}
              className={`flex items-center gap-3 px-6 py-3 transition ${
                location.pathname === path
                  ? 'bg-blue-600 text-white border-l-4 border-blue-400'
                  : 'text-gray-300 hover:bg-gray-800'
              }`}
              onClick={onClose}
            >
              <Icon size={20} />
              <span>{label}</span>
            </Link>
          ))}
        </nav>

        {/* Footer */}
        <div className="absolute bottom-0 left-0 right-0 p-6 border-t border-gray-700">
          <p className="text-xs text-gray-400">
            Industrial IoT SCADA System v1.0.0
          </p>
          <p className="text-xs text-gray-500 mt-2">
            © 2024 All Rights Reserved
          </p>
        </div>
      </div>
    </>
  );
}

export default Sidebar;
