import React from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import { 
  Mail, 
  BarChart3, 
  Settings, 
  FileText, 
  Bot,
  Play,
  Pause,
  Wifi,
  WifiOff
} from 'lucide-react'
import { useEmail } from '../context/EmailContext'

const navigation = [
  { name: 'Dashboard', href: '/', icon: BarChart3 },
  { name: 'Email Monitoring', href: '/emails', icon: Mail },
  { name: 'Configuration', href: '/configuration', icon: Settings },
  { name: 'Reports', href: '/reports', icon: FileText },
]

export default function Layout({ children }) {
  const { 
    isAgentRunning, 
    isConnected, 
    startAgent, 
    stopAgent, 
    isProcessing 
  } = useEmail()
  const location = useLocation()

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Sidebar */}
      <div className="fixed inset-y-0 left-0 z-50 w-64 bg-white shadow-lg">
        <div className="flex h-16 items-center justify-center border-b border-gray-200">
          <div className="flex items-center space-x-2">
            <Bot className="h-8 w-8 text-primary-600" />
            <span className="text-xl font-bold text-gray-900">AI Email Agent</span>
          </div>
        </div>

        {/* Agent Control */}
        <div className="p-4 border-b border-gray-200">
          <div className="flex items-center justify-between mb-3">
            <span className="text-sm font-medium text-gray-700">Agent Status</span>
            <div className="flex items-center space-x-2">
              {isConnected ? (
                <Wifi className="h-4 w-4 text-success-600" />
              ) : (
                <WifiOff className="h-4 w-4 text-danger-600" />
              )}
              <span className={`status-badge ${isConnected ? 'status-online' : 'status-offline'}`}>
                {isConnected ? 'Connected' : 'Disconnected'}
              </span>
            </div>
          </div>
          
          <button
            onClick={isAgentRunning ? stopAgent : startAgent}
            disabled={isProcessing}
            className={`w-full flex items-center justify-center space-x-2 py-2 px-4 rounded-lg text-sm font-medium transition-colors ${
              isAgentRunning
                ? 'bg-danger-600 hover:bg-danger-700 text-white'
                : 'bg-success-600 hover:bg-success-700 text-white'
            } ${isProcessing ? 'opacity-50 cursor-not-allowed' : ''}`}
          >
            {isProcessing ? (
              <div className="animate-spin-slow h-4 w-4 border-2 border-white border-t-transparent rounded-full" />
            ) : isAgentRunning ? (
              <Pause className="h-4 w-4" />
            ) : (
              <Play className="h-4 w-4" />
            )}
            <span>{isProcessing ? 'Processing...' : isAgentRunning ? 'Stop Agent' : 'Start Agent'}</span>
          </button>
        </div>

        {/* Navigation */}
        <nav className="mt-4">
          <div className="px-4 mb-2">
            <h3 className="text-xs font-semibold text-gray-500 uppercase tracking-wide">
              Navigation
            </h3>
          </div>
          {navigation.map((item) => {
            const Icon = item.icon
            return (
              <NavLink
                key={item.name}
                to={item.href}
                className={({ isActive }) =>
                  `flex items-center px-4 py-2 text-sm font-medium transition-colors ${
                    isActive
                      ? 'bg-primary-50 text-primary-700 border-r-2 border-primary-600'
                      : 'text-gray-700 hover:bg-gray-50'
                  }`
                }
              >
                <Icon className="mr-3 h-5 w-5" />
                {item.name}
              </NavLink>
            )
          })}
        </nav>
      </div>

      {/* Main content */}
      <div className="pl-64">
        {/* Top bar */}
        <div className="bg-white shadow-sm border-b border-gray-200">
          <div className="px-6 py-4">
            <div className="flex items-center justify-between">
              <div>
                <h1 className="text-2xl font-bold text-gray-900">
                  {navigation.find(item => item.href === location.pathname)?.name || 'Dashboard'}
                </h1>
                <p className="text-sm text-gray-600 mt-1">
                  AI-powered email quotation processing system
                </p>
              </div>
              
              <div className="flex items-center space-x-4">
                <div className="flex items-center space-x-2">
                  <div className={`w-2 h-2 rounded-full ${isAgentRunning ? 'bg-success-500 animate-pulse-slow' : 'bg-gray-400'}`} />
                  <span className="text-sm text-gray-600">
                    {isAgentRunning ? 'Active' : 'Inactive'}
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Page content */}
        <main className="p-6">
          {children}
        </main>
      </div>
    </div>
  )
}