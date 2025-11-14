import React, { createContext, useContext, useReducer, useEffect } from 'react'
import toast from 'react-hot-toast'

// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Initial state
const initialState = {
  emails: [],
  processedEmails: [],
  isConnected: false,
  isProcessing: false,
  dashboardStats: {},
  configuration: {
    emailAddress: '',
    checkInterval: 30,
    autoReplyEnabled: true,
    aiProvider: 'gemini',
    geminiApiKey: '',
    openaiApiKey: '',
  },
  statistics: {
    totalEmails: 0,
    quotationsDetected: 0,
    repliesSent: 0,
    errors: 0,
    lastCheckTime: null,
  },
  logs: [],
  isAgentRunning: false,
}

// Action types
const ACTIONS = {
  SET_CONNECTION_STATUS: 'SET_CONNECTION_STATUS',
  SET_PROCESSING_STATUS: 'SET_PROCESSING_STATUS',
  SET_EMAILS: 'SET_EMAILS',
  ADD_EMAIL: 'ADD_EMAIL',
  ADD_PROCESSED_EMAIL: 'ADD_PROCESSED_EMAIL',
  SET_DASHBOARD_STATS: 'SET_DASHBOARD_STATS',
  UPDATE_CONFIGURATION: 'UPDATE_CONFIGURATION',
  UPDATE_STATISTICS: 'UPDATE_STATISTICS',
  ADD_LOG: 'ADD_LOG',
  SET_AGENT_RUNNING: 'SET_AGENT_RUNNING',
  CLEAR_LOGS: 'CLEAR_LOGS',
}

// Reducer
function emailReducer(state, action) {
  switch (action.type) {
    case ACTIONS.SET_CONNECTION_STATUS:
      return { ...state, isConnected: action.payload }
    
    case ACTIONS.SET_PROCESSING_STATUS:
      return { ...state, isProcessing: action.payload }
    
    case ACTIONS.SET_EMAILS:
      return { ...state, emails: action.payload, processedEmails: action.payload }
    
    case ACTIONS.ADD_EMAIL:
      return { ...state, emails: [...state.emails, action.payload] }
    
    case ACTIONS.ADD_PROCESSED_EMAIL:
      return { ...state, processedEmails: [...state.processedEmails, ...action.payload] }
    
    case ACTIONS.SET_DASHBOARD_STATS:
      return { ...state, dashboardStats: action.payload }
    
    case ACTIONS.UPDATE_CONFIGURATION:
      return { ...state, configuration: { ...state.configuration, ...action.payload } }
    
    case ACTIONS.UPDATE_STATISTICS:
      return { ...state, statistics: { ...state.statistics, ...action.payload } }
    
    case ACTIONS.ADD_LOG:
      return { ...state, logs: [...state.logs, action.payload] }
    
    case ACTIONS.SET_AGENT_RUNNING:
      return { ...state, isAgentRunning: action.payload }
    
    case ACTIONS.CLEAR_LOGS:
      return { ...state, logs: [] }
    
    default:
      return state
  }
}

// Context
const EmailContext = createContext()

// Provider component
export function EmailProvider({ children }) {
  const [state, dispatch] = useReducer(emailReducer, initialState)

// API functions
  const fetchEmails = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/emails`)
      if (response.ok) {
        const data = await response.json()
        return data.emails || []
      }
    } catch (error) {
      addLog(`Error fetching emails: ${error.message}`, 'error')
    }
    return []
  }

  const fetchDashboardStats = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/dashboard/stats`)
      if (response.ok) {
        const data = await response.json()
        return data
      }
    } catch (error) {
      addLog(`Error fetching dashboard stats: ${error.message}`, 'error')
    }
    return {}
  }

  const testBackendConnection = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/health`)
      if (response.ok) {
        dispatch({ type: ACTIONS.SET_CONNECTION_STATUS, payload: true })
        addLog('Backend connection successful', 'success')
        return true
      }
    } catch (error) {
      dispatch({ type: ACTIONS.SET_CONNECTION_STATUS, payload: false })
      addLog(`Backend connection failed: ${error.message}`, 'error')
      return false
    }
    return false
  }

  // Real email processing with backend
  useEffect(() => {
    // Initial connection test
    testBackendConnection()

    // Fetch emails and stats periodically
    const interval = setInterval(async () => {
      if (state.isAgentRunning) {
        dispatch({ type: ACTIONS.SET_PROCESSING_STATUS, payload: true })
        
        try {
          // Fetch emails
          const emails = await fetchEmails()
          if (emails.length > 0) {
            dispatch({ type: ACTIONS.ADD_PROCESSED_EMAIL, payload: emails })
            dispatch({ type: ACTIONS.SET_EMAILS, payload: emails })
          }

          // Fetch dashboard stats
          const stats = await fetchDashboardStats()
          if (stats) {
            dispatch({ type: ACTIONS.SET_DASHBOARD_STATS, payload: stats })
            dispatch({
              type: ACTIONS.UPDATE_STATISTICS,
              payload: {
                totalEmails: stats.total_emails || 0,
                repliesSent: stats.replies_sent || 0,
                lastCheckTime: new Date().toISOString(),
              }
            })
          }

          addLog('Data refreshed from backend', 'info')
        } catch (error) {
          addLog(`Error during periodic refresh: ${error.message}`, 'error')
        } finally {
          dispatch({ type: ACTIONS.SET_PROCESSING_STATUS, payload: false })
        }
      }
    }, state.configuration.checkInterval * 60 * 1000) // Convert minutes to milliseconds

    return () => clearInterval(interval)
  }, [state.isAgentRunning, state.configuration.checkInterval])

  // Add log entry
  const addLog = (message, type = 'info') => {
    const logEntry = {
      id: Date.now(),
      timestamp: new Date().toISOString(),
      message,
      type,
    }
    dispatch({ type: ACTIONS.ADD_LOG, payload: logEntry })
  }

  // Manual refresh function
  const refreshData = async () => {
    dispatch({ type: ACTIONS.SET_PROCESSING_STATUS, payload: true })
    addLog('Refreshing data from backend...', 'info')

    try {
      // Fetch emails
      const emails = await fetchEmails()
      if (emails.length > 0) {
        dispatch({ type: ACTIONS.SET_EMAILS, payload: emails })
        addLog(`Loaded ${emails.length} emails from backend`, 'success')
      }

      // Fetch dashboard stats
      const stats = await fetchDashboardStats()
      if (stats) {
        dispatch({ type: ACTIONS.SET_DASHBOARD_STATS, payload: stats })
        addLog('Dashboard statistics updated', 'success')
      }

      toast.success('Data refreshed successfully!')
    } catch (error) {
      addLog(`Error refreshing data: ${error.message}`, 'error')
      toast.error('Failed to refresh data')
    } finally {
      dispatch({ type: ACTIONS.SET_PROCESSING_STATUS, payload: false })
    }
  }

  // Start agent
  const startAgent = async () => {
    dispatch({ type: ACTIONS.SET_AGENT_RUNNING, payload: true })
    
    // Test connection first
    const isConnected = await testBackendConnection()
    
    if (isConnected) {
      // Load initial data
      await refreshData()
      addLog('AI Email Agent started and connected to backend', 'success')
      toast.success('AI Email Agent started and connected to backend!')
    } else {
      dispatch({ type: ACTIONS.SET_AGENT_RUNNING, payload: false })
      addLog('Failed to connect to backend', 'error')
      toast.error('Failed to connect to backend')
    }
  }

  // Stop agent
  const stopAgent = () => {
    dispatch({ type: ACTIONS.SET_AGENT_RUNNING, payload: false })
    // Keep connection status as is - user might want to restart
    addLog('AI Email Agent stopped', 'info')
    toast.info('AI Email Agent stopped')
  }

  // Update configuration
  const updateConfiguration = (newConfig) => {
    dispatch({ type: ACTIONS.UPDATE_CONFIGURATION, payload: newConfig })
    addLog('Configuration updated', 'info')
  }

  // Clear logs
  const clearLogs = () => {
    dispatch({ type: ACTIONS.CLEAR_LOGS })
    toast.info('Logs cleared')
  }

  // Test connection with backend
  const testConnection = async () => {
    addLog('Testing backend connection...', 'info')
    
    const isConnected = await testBackendConnection()
    
    if (isConnected) {
      addLog('Backend connection successful', 'success')
      toast.success('Backend connection successful!')
    } else {
      addLog('Backend connection failed', 'error')
      toast.error('Backend connection failed')
    }
  }

  const value = {
    ...state,
    startAgent,
    stopAgent,
    refreshData,
    updateConfiguration,
    addLog,
    clearLogs,
    testConnection,
  }

  return <EmailContext.Provider value={value}>{children}</EmailContext.Provider>
}

// Custom hook to use the context
export function useEmail() {
  const context = useContext(EmailContext)
  if (!context) {
    throw new Error('useEmail must be used within an EmailProvider')
  }
  return context
}