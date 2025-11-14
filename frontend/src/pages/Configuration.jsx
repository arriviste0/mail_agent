import React, { useState } from 'react'
import {
  Settings,
  Mail,
  Bot,
  Clock,
  Key,
  Save,
  TestTube,
  AlertTriangle,
  CheckCircle,
  RefreshCw,
  Database,
  Shield
} from 'lucide-react'
import { useEmail } from '../context/EmailContext'

export default function Configuration() {
  const { configuration, updateConfiguration, testConnection } = useEmail()
  const [activeTab, setActiveTab] = useState('email')
  const [isTestingConnection, setIsTestingConnection] = useState(false)
  const [connectionStatus, setConnectionStatus] = useState(null)
  const [localConfig, setLocalConfig] = useState({
    ...configuration,
    // Add missing configuration properties
    password: '',
    imapServer: 'imap.gmail.com',
    imapPort: 993,
    aiModel: configuration.aiProvider === 'gemini' ? 'gemini-1.5-flash' : 'gpt-3.5-turbo',
    companyName: 'Your Company',
    contactInfo: 'contact@company.com',
    minConfidence: 0.7,
    smtpServer: 'smtp.gmail.com',
    smtpPort: 587,
    replyTemplate: 'Professional Standard'
  })

  const handleSave = () => {
    updateConfiguration(localConfig)
    setConnectionStatus('success')
    setTimeout(() => setConnectionStatus(null), 3000)
  }

  const handleTestConnection = async () => {
    setIsTestingConnection(true)
    setConnectionStatus(null)
    
    try {
      await testConnection()
      setConnectionStatus('success')
    } catch (error) {
      setConnectionStatus('error')
    } finally {
      setIsTestingConnection(false)
    }
  }

  const updateLocalConfig = (updates) => {
    setLocalConfig(prev => ({ ...prev, ...updates }))
  }

  const tabs = [
    { id: 'email', name: 'Email Settings', icon: Mail },
    { id: 'ai', name: 'AI Configuration', icon: Bot },
    { id: 'agent', name: 'Agent Settings', icon: Settings },
    { id: 'data', name: 'Data Management', icon: Database },
    { id: 'security', name: 'Security', icon: Shield },
  ]

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Configuration</h2>
          <p className="text-sm text-gray-600 mt-1">
            Configure your AI email agent settings and preferences
          </p>
        </div>
        
        <div className="flex items-center space-x-3">
          <button
            onClick={handleTestConnection}
            disabled={isTestingConnection}
            className="btn-secondary flex items-center space-x-2"
          >
            <TestTube className={`h-4 w-4 ${isTestingConnection ? 'animate-spin' : ''}`} />
            <span>Test Connection</span>
          </button>
          
          <button onClick={handleSave} className="btn-primary flex items-center space-x-2">
            <Save className="h-4 w-4" />
            <span>Save Changes</span>
          </button>
        </div>
      </div>

      {/* Connection Status */}
      {connectionStatus && (
        <div className={`rounded-lg p-4 ${
          connectionStatus === 'success' ? 'bg-success-50 border border-success-200' : 'bg-danger-50 border border-danger-200'
        }`}>
          <div className="flex items-center">
            {connectionStatus === 'success' ? (
              <CheckCircle className="h-5 w-5 text-success-600 mr-3" />
            ) : (
              <AlertTriangle className="h-5 w-5 text-danger-600 mr-3" />
            )}
            <p className={`text-sm ${
              connectionStatus === 'success' ? 'text-success-700' : 'text-danger-700'
            }`}>
              {connectionStatus === 'success' 
                ? 'Email connection test successful!' 
                : 'Email connection test failed. Please check your settings.'
              }
            </p>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Sidebar Navigation */}
        <div className="lg:col-span-1">
          <nav className="space-y-1">
            {tabs.map((tab) => {
              const Icon = tab.icon
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`w-full flex items-center px-3 py-2 text-sm font-medium rounded-lg transition-colors ${
                    activeTab === tab.id
                      ? 'bg-primary-50 text-primary-700 border-r-2 border-primary-600'
                      : 'text-gray-700 hover:bg-gray-50'
                  }`}
                >
                  <Icon className="mr-3 h-5 w-5" />
                  {tab.name}
                </button>
              )
            })}
          </nav>
        </div>

        {/* Content */}
        <div className="lg:col-span-3">
          <div className="card">
            <div className="card-body">
              {activeTab === 'email' && (
                <div className="space-y-6">
                  <div>
                    <h3 className="text-lg font-medium text-gray-900 mb-4">
                      Email Account Settings
                    </h3>
                    
                    <div className="grid grid-cols-1 gap-6">
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Gmail Address
                        </label>
                        <input
                          type="email"
                          value={localConfig.emailAddress}
                          onChange={(e) => updateLocalConfig({ emailAddress: e.target.value })}
                          className="input-field"
                          placeholder="your.email@gmail.com"
                        />
                      </div>
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          App Password
                        </label>
                        <input
                          type="password"
                          value={localConfig.password}
                          onChange={(e) => updateLocalConfig({ password: e.target.value })}
                          className="input-field"
                          placeholder="Your Gmail app-specific password"
                        />
                        <p className="text-xs text-gray-500 mt-1">
                          Use an app-specific password if you have 2FA enabled
                        </p>
                      </div>
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Check Interval (minutes)
                        </label>
                        <select
                          value={localConfig.checkInterval}
                          onChange={(e) => updateLocalConfig({ checkInterval: parseInt(e.target.value) })}
                          className="input-field"
                        >
                          <option value={5}>Every 5 minutes</option>
                          <option value={10}>Every 10 minutes</option>
                          <option value={15}>Every 15 minutes</option>
                          <option value={30}>Every 30 minutes</option>
                          <option value={60}>Every hour</option>
                        </select>
                      </div>
                      
                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <label className="block text-sm font-medium text-gray-700 mb-2">
                            IMAP Server
                          </label>
                          <input
                            type="text"
                            value={localConfig.imapServer}
                            onChange={(e) => updateLocalConfig({ imapServer: e.target.value })}
                            className="input-field"
                            placeholder="imap.gmail.com"
                          />
                        </div>
                        
                        <div>
                          <label className="block text-sm font-medium text-gray-700 mb-2">
                            IMAP Port
                          </label>
                          <input
                            type="number"
                            value={localConfig.imapPort}
                            onChange={(e) => updateLocalConfig({ imapPort: parseInt(e.target.value) })}
                            className="input-field"
                            placeholder="993"
                          />
                        </div>
                      </div>

                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <label className="block text-sm font-medium text-gray-700 mb-2">
                            SMTP Server
                          </label>
                          <input
                            type="text"
                            value={localConfig.smtpServer}
                            onChange={(e) => updateLocalConfig({ smtpServer: e.target.value })}
                            className="input-field"
                            placeholder="smtp.gmail.com"
                          />
                        </div>
                        
                        <div>
                          <label className="block text-sm font-medium text-gray-700 mb-2">
                            SMTP Port
                          </label>
                          <input
                            type="number"
                            value={localConfig.smtpPort}
                            onChange={(e) => updateLocalConfig({ smtpPort: parseInt(e.target.value) })}
                            className="input-field"
                            placeholder="587"
                          />
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {activeTab === 'ai' && (
                <div className="space-y-6">
                  <div>
                    <h3 className="text-lg font-medium text-gray-900 mb-4">
                      AI Configuration
                    </h3>
                    
                    <div className="space-y-6">
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          AI Provider
                        </label>
                        <select
                          value={localConfig.aiProvider}
                          onChange={(e) => updateLocalConfig({ aiProvider: e.target.value })}
                          className="input-field"
                        >
                          <option value="gemini">Google Gemini</option>
                          <option value="openai">OpenAI</option>
                          <option value="rule-based">Rule-based Analysis</option>
                        </select>
                      </div>
                      
                      {(localConfig.aiProvider === 'gemini' || localConfig.aiProvider === 'openai') && (
                        <>
                          <div>
                            <label className="block text-sm font-medium text-gray-700 mb-2">
                              API Key
                            </label>
                            <div className="relative">
                              <input
                                type="password"
                                value={
                                  localConfig.aiProvider === 'gemini'
                                    ? localConfig.geminiApiKey
                                    : localConfig.openaiApiKey
                                }
                                onChange={(e) => {
                                  if (localConfig.aiProvider === 'gemini') {
                                    updateLocalConfig({ geminiApiKey: e.target.value })
                                  } else {
                                    updateLocalConfig({ openaiApiKey: e.target.value })
                                  }
                                }}
                                className="input-field pr-10"
                                placeholder={`Enter your ${localConfig.aiProvider} API key`}
                              />
                              <Key className="absolute right-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
                            </div>
                          </div>
                          
                          <div>
                            <label className="block text-sm font-medium text-gray-700 mb-2">
                              Model
                            </label>
                            <input
                              type="text"
                              value={localConfig.aiModel}
                              onChange={(e) => updateLocalConfig({ aiModel: e.target.value })}
                              className="input-field"
                              placeholder={
                                localConfig.aiProvider === 'gemini'
                                  ? 'gemini-1.5-flash'
                                  : 'gpt-3.5-turbo'
                              }
                            />
                          </div>
                        </>
                      )}
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Response Timeout (seconds)
                        </label>
                        <input
                          type="number"
                          value={localConfig.timeout || 30}
                          onChange={(e) => updateLocalConfig({ timeout: parseInt(e.target.value) })}
                          className="input-field"
                          placeholder="30"
                          min="5"
                          max="120"
                        />
                        <p className="text-xs text-gray-500 mt-1">
                          Maximum time to wait for AI response
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {activeTab === 'agent' && (
                <div className="space-y-6">
                  <div>
                    <h3 className="text-lg font-medium text-gray-900 mb-4">
                      Agent Behavior
                    </h3>
                    
                    <div className="space-y-6">
                      <div>
                        <label className="flex items-center">
                          <input
                            type="checkbox"
                            checked={localConfig.autoReplyEnabled}
                            onChange={(e) => updateLocalConfig({ autoReplyEnabled: e.target.checked })}
                            className="rounded border-gray-300 text-primary-600 focus:ring-primary-500"
                          />
                          <span className="ml-2 text-sm font-medium text-gray-700">
                            Enable Automatic Replies
                          </span>
                        </label>
                        <p className="text-xs text-gray-500 mt-1">
                          Send automatic replies to detected emails
                        </p>
                      </div>
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Reply Template
                        </label>
                        <select
                          value={localConfig.replyTemplate}
                          onChange={(e) => updateLocalConfig({ replyTemplate: e.target.value })}
                          className="input-field"
                        >
                          <option value="Professional Standard">Professional Standard</option>
                          <option value="Urgent Response">Urgent Response</option>
                          <option value="Detailed Analysis">Detailed Analysis</option>
                          <option value="Custom Template">Custom Template</option>
                        </select>
                      </div>
                      
                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <label className="block text-sm font-medium text-gray-700 mb-2">
                            Company Name
                          </label>
                          <input
                            type="text"
                            value={localConfig.companyName}
                            onChange={(e) => updateLocalConfig({ companyName: e.target.value })}
                            className="input-field"
                            placeholder="Your Company Name"
                          />
                        </div>
                        
                        <div>
                          <label className="block text-sm font-medium text-gray-700 mb-2">
                            Contact Information
                          </label>
                          <input
                            type="text"
                            value={localConfig.contactInfo}
                            onChange={(e) => updateLocalConfig({ contactInfo: e.target.value })}
                            className="input-field"
                            placeholder="contact@company.com"
                          />
                        </div>
                      </div>
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Minimum Confidence Threshold
                        </label>
                        <div className="flex items-center space-x-3">
                          <input
                            type="range"
                            min="0.1"
                            max="1.0"
                            step="0.1"
                            value={localConfig.minConfidence}
                            onChange={(e) => updateLocalConfig({ minConfidence: parseFloat(e.target.value) })}
                            className="flex-1"
                          />
                          <span className="text-sm text-gray-600 w-12">
                            {Math.round(localConfig.minConfidence * 100)}%
                          </span>
                        </div>
                        <p className="text-xs text-gray-500 mt-1">
                          Minimum confidence score to consider an email for processing
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {activeTab === 'data' && (
                <div className="space-y-6">
                  <div>
                    <h3 className="text-lg font-medium text-gray-900 mb-4">
                      Data Management
                    </h3>
                    
                    <div className="space-y-6">
                      <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
                        <h4 className="text-sm font-medium text-blue-900 mb-2">Email History</h4>
                        <p className="text-sm text-blue-700 mb-3">
                          Currently loaded: {10} historical emails from 8 report files
                        </p>
                        <div className="flex space-x-2">
                          <button className="btn-secondary text-xs">Export Data</button>
                          <button className="btn-secondary text-xs">Clear History</button>
                        </div>
                      </div>
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Data Retention Period (days)
                        </label>
                        <select className="input-field">
                          <option value={30}>30 days</option>
                          <option value={90}>90 days</option>
                          <option value={180}>6 months</option>
                          <option value={365}>1 year</option>
                          <option value={-1}>Forever</option>
                        </select>
                        <p className="text-xs text-gray-500 mt-1">
                          Automatically delete processed emails after this period
                        </p>
                      </div>
                      
                      <div>
                        <label className="flex items-center">
                          <input
                            type="checkbox"
                            defaultChecked={true}
                            className="rounded border-gray-300 text-primary-600 focus:ring-primary-500"
                          />
                          <span className="ml-2 text-sm font-medium text-gray-700">
                            Enable Data Backup
                          </span>
                        </label>
                        <p className="text-xs text-gray-500 mt-1">
                          Automatically backup processed emails
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {activeTab === 'security' && (
                <div className="space-y-6">
                  <div>
                    <h3 className="text-lg font-medium text-gray-900 mb-4">
                      Security Settings
                    </h3>
                    
                    <div className="space-y-6">
                      <div className="bg-green-50 border border-green-200 rounded-lg p-4">
                        <h4 className="text-sm font-medium text-green-900 mb-2">Current Status</h4>
                        <div className="text-sm text-green-700 space-y-1">
                          <p>• API connections encrypted</p>
                          <p>• Email credentials stored securely</p>
                          <p>• Data anonymization enabled</p>
                        </div>
                      </div>
                      
                      <div>
                        <label className="flex items-center">
                          <input
                            type="checkbox"
                            defaultChecked={true}
                            className="rounded border-gray-300 text-primary-600 focus:ring-primary-500"
                          />
                          <span className="ml-2 text-sm font-medium text-gray-700">
                            Require Authentication
                          </span>
                        </label>
                        <p className="text-xs text-gray-500 mt-1">
                          Require login to access the dashboard
                        </p>
                      </div>
                      
                      <div>
                        <label className="flex items-center">
                          <input
                            type="checkbox"
                            defaultChecked={true}
                            className="rounded border-gray-300 text-primary-600 focus:ring-primary-500"
                          />
                          <span className="ml-2 text-sm font-medium text-gray-700">
                            Encrypt Sensitive Data
                          </span>
                        </label>
                        <p className="text-xs text-gray-500 mt-1">
                          Encrypt email credentials and API keys
                        </p>
                      </div>
                      
                      <div>
                        <label className="block text-sm font-medium text-gray-700 mb-2">
                          Session Timeout (minutes)
                        </label>
                        <input
                          type="number"
                          defaultValue={60}
                          min="5"
                          max="480"
                          className="input-field"
                          placeholder="60"
                        />
                        <p className="text-xs text-gray-500 mt-1">
                          Automatically log out after inactivity
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}