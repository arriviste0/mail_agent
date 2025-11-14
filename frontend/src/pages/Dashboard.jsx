import React, { useState, useEffect } from 'react'
import {
  Mail,
  CheckCircle,
  Clock,
  AlertTriangle,
  TrendingUp,
  Activity,
  Eye,
  Send,
  Calendar,
  MessageSquare,
  Phone,
  ShoppingCart,
  Headphones,
  XCircle,
  RefreshCw,
  Users,
  ArrowRight
} from 'lucide-react'
import { Line } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js'

// Register Chart.js components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
)

const stats = [
  {
    name: 'Total Emails Processed',
    value: '1,247',
    change: '+12%',
    changeType: 'increase',
    icon: Mail,
  },
  {
    name: 'Quotations Detected',
    value: '89',
    change: '+8%',
    changeType: 'increase',
    icon: Eye,
  },
  {
    name: 'Auto Replies Sent',
    value: '87',
    change: '+15%',
    changeType: 'increase',
    icon: Send,
  },
  {
    name: 'Success Rate',
    value: '98.8%',
    change: '+2%',
    changeType: 'increase',
    icon: CheckCircle,
  },
]

export default function Dashboard() {
  const [dashboardData, setDashboardData] = useState({
    emails: [],
    stats: {
      total_emails: 0,
      email_types: {},
      confidence_levels: {},
      replies_sent: 0,
      success_rate: 0
    }
  })
  const [loading, setLoading] = useState(true)
  const [selectedEmailType, setSelectedEmailType] = useState(null)
  const [emailDetails, setEmailDetails] = useState(null)

  // Fetch dashboard data
  const fetchDashboardData = async () => {
    try {
      setLoading(true)
      const [emailsResponse, statsResponse] = await Promise.all([
        fetch('http://localhost:5000/api/emails'),
        fetch('http://localhost:5000/api/dashboard/stats')
      ])
      
      const emailsData = await emailsResponse.json()
      const statsData = await statsResponse.json()
      
      setDashboardData({
        emails: emailsData.emails || [],
        stats: statsData
      })
    } catch (error) {
      console.error('Error fetching dashboard data:', error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchDashboardData()
    // Refresh every 30 seconds
    const interval = setInterval(fetchDashboardData, 30000)
    return () => clearInterval(interval)
  }, [])

  // Email type icons mapping
  const getEmailTypeIcon = (type) => {
    const iconMap = {
      enquiry: MessageSquare,
      meeting: Calendar,
      quotation: ShoppingCart,
      support: Headphones,
      complaint: AlertTriangle,
      unknown: XCircle
    }
    return iconMap[type] || Mail
  }

  // Email type colors
  const getEmailTypeColor = (type) => {
    const colorMap = {
      enquiry: 'text-blue-600 bg-blue-100',
      meeting: 'text-green-600 bg-green-100',
      quotation: 'text-purple-600 bg-purple-100',
      support: 'text-orange-600 bg-orange-100',
      complaint: 'text-red-600 bg-red-100',
      unknown: 'text-gray-600 bg-gray-100'
    }
    return colorMap[type] || 'text-gray-600 bg-gray-100'
  }

  // Get confidence level color
  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return 'text-green-600'
    if (confidence >= 0.6) return 'text-blue-600'
    if (confidence >= 0.4) return 'text-yellow-600'
    return 'text-red-600'
  }

  // Chart data for email types
  const pieChartData = {
    labels: Object.keys(dashboardData.stats.email_types).map(type =>
      type.charAt(0).toUpperCase() + type.slice(1)
    ),
    datasets: [{
      data: Object.values(dashboardData.stats.email_types),
      backgroundColor: [
        '#3B82F6', // blue for enquiry
        '#10B981', // green for meeting
        '#8B5CF6', // purple for quotation
        '#F59E0B', // orange for support
        '#EF4444', // red for complaint
        '#6B7280'  // gray for unknown
      ],
      borderWidth: 2,
      borderColor: '#ffffff'
    }]
  }

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
      },
      title: {
        display: true,
        text: 'Email Distribution by Type'
      }
    }
  }

  // Update stats with real data
  const stats = [
    {
      name: 'Total Emails Processed',
      value: dashboardData.stats.total_emails.toString(),
      change: '+12%',
      changeType: 'increase',
      icon: Mail,
    },
    {
      name: 'AI Replies Sent',
      value: dashboardData.stats.replies_sent.toString(),
      change: '+15%',
      changeType: 'increase',
      icon: Send,
    },
    {
      name: 'Success Rate',
      value: `${dashboardData.stats.success_rate}%`,
      change: '+2%',
      changeType: 'increase',
      icon: CheckCircle,
    },
    {
      name: 'Avg Confidence',
      value: `${Math.round((Object.values(dashboardData.stats.confidence_levels).reduce((a, b) => a + b, 0) / Object.values(dashboardData.stats.confidence_levels).length) * 100 / Object.values(dashboardData.stats.confidence_levels).length)}%`,
      change: '+3%',
      changeType: 'increase',
      icon: TrendingUp,
    },
  ]

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <RefreshCw className="h-8 w-8 animate-spin text-primary-600" />
        <span className="ml-2 text-gray-600">Loading dashboard...</span>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Welcome Section */}
      <div className="bg-gradient-to-r from-primary-600 to-primary-700 rounded-lg p-6 text-white">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-3xl font-bold mb-2">
              AI Email Agent Dashboard
            </h2>
            <p className="text-primary-100">
              Real-time email classification and intelligent response system
            </p>
          </div>
          <div className="text-right">
            <button
              onClick={fetchDashboardData}
              className="bg-white/20 hover:bg-white/30 text-white px-4 py-2 rounded-lg flex items-center space-x-2 transition-colors"
            >
              <RefreshCw className="h-4 w-4" />
              <span>Refresh</span>
            </button>
            <p className="text-primary-100 mt-2 text-sm">
              Last updated: {new Date().toLocaleTimeString()}
            </p>
          </div>
        </div>
      </div>

      {/* Statistics Cards */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => {
          const Icon = stat.icon
          return (
            <div key={stat.name} className="card">
              <div className="card-body">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <Icon className="h-6 w-6 text-primary-600" />
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 truncate">
                        {stat.name}
                      </dt>
                      <dd className="flex items-baseline">
                        <div className="text-2xl font-semibold text-gray-900">
                          {stat.value}
                        </div>
                        <div className={`ml-2 flex items-baseline text-sm font-semibold ${
                          stat.changeType === 'increase' ? 'text-success-600' : 'text-danger-600'
                        }`}>
                          <TrendingUp className="h-3 w-3 flex-shrink-0" />
                          <span className="sr-only">
                            {stat.changeType === 'increase' ? 'Increased' : 'Decreased'} by
                          </span>
                          {stat.change}
                        </div>
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>
          )
        })}
      </div>

      {/* Email Type Breakdown */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Email Type Summary */}
        <div className="lg:col-span-2 card">
          <div className="card-header">
            <h3 className="text-lg font-medium text-gray-900">Email Type Breakdown</h3>
            <p className="text-sm text-gray-500">Real-time email classification results</p>
          </div>
          <div className="card-body">
            <div className="grid grid-cols-2 gap-4">
              {Object.entries(dashboardData.stats.email_types).map(([type, count]) => {
                const Icon = getEmailTypeIcon(type)
                const percentage = Math.round((count / dashboardData.stats.total_emails) * 100)
                const colorClass = getEmailTypeColor(type)
                
                return (
                  <div
                    key={type}
                    className="border rounded-lg p-4 hover:bg-gray-50 cursor-pointer transition-colors"
                    onClick={() => setSelectedEmailType(type)}
                  >
                    <div className="flex items-center justify-between">
                      <div className="flex items-center space-x-3">
                        <div className={`p-2 rounded-lg ${colorClass}`}>
                          <Icon className="h-5 w-5" />
                        </div>
                        <div>
                          <h4 className="font-medium text-gray-900 capitalize">{type}</h4>
                          <p className="text-sm text-gray-500">{percentage}% of total</p>
                        </div>
                      </div>
                      <div className="text-right">
                        <div className="text-2xl font-bold text-gray-900">{count}</div>
                        <ArrowRight className="h-4 w-4 text-gray-400" />
                      </div>
                    </div>
                  </div>
                )
              })}
            </div>
          </div>
        </div>

        {/* Chart */}
        <div className="card">
          <div className="card-header">
            <h3 className="text-lg font-medium text-gray-900">Distribution Chart</h3>
            <p className="text-sm text-gray-500">Visual breakdown</p>
          </div>
          <div className="card-body">
            <div className="h-64">
              {Object.keys(dashboardData.stats.email_types).length > 0 ? (
                <Line data={pieChartData} options={chartOptions} />
              ) : (
                <div className="flex items-center justify-center h-full text-gray-500">
                  No data available
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Email Details Section */}
      {selectedEmailType && (
        <div className="card">
          <div className="card-header">
            <div className="flex items-center justify-between">
              <h3 className="text-lg font-medium text-gray-900 capitalize">
                {selectedEmailType} Emails
              </h3>
              <button
                onClick={() => setSelectedEmailType(null)}
                className="text-gray-400 hover:text-gray-600"
              >
                <XCircle className="h-5 w-5" />
              </button>
            </div>
            <p className="text-sm text-gray-500">Detailed breakdown and summaries</p>
          </div>
          <div className="card-body">
            <div className="space-y-4">
              {dashboardData.emails
                .filter(email => email.classification?.primary_classification === selectedEmailType)
                .map((email) => {
                  const classification = email.classification || {}
                  const summary = email.summary || {}
                  const confidence = classification.confidence || 0
                  
                  return (
                    <div key={email.id} className="border rounded-lg p-4 bg-gray-50">
                      <div className="flex items-start justify-between mb-3">
                        <div className="flex-1">
                          <h4 className="font-medium text-gray-900 mb-1">{email.subject}</h4>
                          <p className="text-sm text-gray-600">
                            From: {email.sender} • {new Date(email.timestamp).toLocaleDateString()}
                          </p>
                        </div>
                        <div className="text-right">
                          <span className={`text-sm font-medium ${getConfidenceColor(confidence)}`}>
                            {Math.round(confidence * 100)}% confidence
                          </span>
                          <div className="text-xs text-gray-500 mt-1">
                            Status: {email.reply_status?.replace('_', ' ').toUpperCase() || 'READY'}
                          </div>
                        </div>
                      </div>
                      
                      {/* Email-specific details based on type */}
                      {selectedEmailType === 'meeting' && (
                        <div className="grid grid-cols-2 gap-4 mt-3">
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Meeting Details</h5>
                            <p className="text-sm text-gray-600">
                              Purpose: {summary.meeting_purpose || 'General discussion'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Type: {summary.meeting_type || 'N/A'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Format: Virtual (recommended)
                            </p>
                          </div>
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Participants</h5>
                            <p className="text-sm text-gray-600">
                              Primary: {email.sender_email}
                            </p>
                            {summary.participants && summary.participants.length > 1 && (
                              <p className="text-sm text-gray-600">
                                Others: {summary.participants.length - 1} additional
                              </p>
                            )}
                          </div>
                        </div>
                      )}
                      
                      {selectedEmailType === 'quotation' && (
                        <div className="grid grid-cols-2 gap-4 mt-3">
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Project Details</h5>
                            {summary.requirements && summary.requirements.length > 0 && (
                              <p className="text-sm text-gray-600">
                                Requirements: {summary.requirements.length} items
                              </p>
                            )}
                            <p className="text-sm text-gray-600">
                              Priority: {summary.processing_priority || 'Normal'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Urgency: {summary.urgency_level || 'Medium'}
                            </p>
                          </div>
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Next Steps</h5>
                            {summary.suggested_actions && summary.suggested_actions.slice(0, 2).map((action, index) => (
                              <p key={index} className="text-sm text-gray-600">• {action}</p>
                            ))}
                          </div>
                        </div>
                      )}
                      
                      {selectedEmailType === 'support' && (
                        <div className="grid grid-cols-2 gap-4 mt-3">
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Issue Details</h5>
                            <p className="text-sm text-gray-600">
                              Category: {summary.category || 'Technical'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Priority: {summary.processing_priority || 'High'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Status: Under Review
                            </p>
                          </div>
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Resolution</h5>
                            <p className="text-sm text-gray-600">AI analysis completed</p>
                            <p className="text-sm text-gray-600">Support ticket generated</p>
                            <p className="text-sm text-gray-600">Expected response: 10 minutes</p>
                          </div>
                        </div>
                      )}

                      {selectedEmailType === 'complaint' && (
                        <div className="grid grid-cols-2 gap-4 mt-3">
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Complaint Details</h5>
                            <p className="text-sm text-gray-600">
                              Category: {summary.complaint_category || 'Service'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Severity: {summary.severity || 'High'}
                            </p>
                            <p className="text-sm text-gray-600">
                              Priority: {summary.processing_priority || 'High'}
                            </p>
                          </div>
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Actions Taken</h5>
                            <p className="text-sm text-gray-600">• Issue acknowledged</p>
                            <p className="text-sm text-gray-600">• Investigation initiated</p>
                            <p className="text-sm text-gray-600">• Escalation triggered</p>
                          </div>
                        </div>
                      )}

                      {selectedEmailType === 'enquiry' && (
                        <div className="grid grid-cols-2 gap-4 mt-3">
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Interest Level</h5>
                            <p className="text-sm text-gray-600">
                              Assessment: {summary.interest_level || 'High'}
                            </p>
                            {summary.topics && summary.topics.length > 0 && (
                              <p className="text-sm text-gray-600">
                                Topics: {summary.topics.slice(0, 2).join(', ')}
                              </p>
                            )}
                          </div>
                          <div>
                            <h5 className="text-sm font-medium text-gray-700 mb-1">Next Steps</h5>
                            {summary.questions && summary.questions.slice(0, 2).map((question, index) => (
                              <p key={index} className="text-sm text-gray-600">• {question}</p>
                            ))}
                          </div>
                        </div>
                      )}
                      
                      {/* AI Generated Questions */}
                      {summary.questions && summary.questions.length > 0 && (
                        <div className="mt-3 pt-3 border-t">
                          <h5 className="text-sm font-medium text-gray-700 mb-2">AI Generated Questions</h5>
                          <div className="space-y-1">
                            {summary.questions.map((question, index) => (
                              <p key={index} className="text-sm text-blue-600">• {question}</p>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  )
                })}
              
              {dashboardData.emails.filter(email =>
                email.classification?.primary_classification === selectedEmailType
              ).length === 0 && (
                <div className="text-center py-8 text-gray-500">
                  No emails found for this category
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Recent Emails List */}
      <div className="card">
        <div className="card-header">
          <h3 className="text-lg font-medium text-gray-900">Recent Emails</h3>
          <p className="text-sm text-gray-500">Latest processed emails with AI analysis</p>
        </div>
        <div className="card-body">
          <div className="space-y-4">
            {dashboardData.emails.slice(0, 5).map((email) => {
              const classification = email.classification || {}
              const confidence = classification.confidence || 0
              const Icon = getEmailTypeIcon(classification.primary_classification)
              
              return (
                <div key={email.id} className="flex items-center space-x-4 p-4 border rounded-lg hover:bg-gray-50">
                  <div className={`p-2 rounded-lg ${getEmailTypeColor(classification.primary_classification)}`}>
                    <Icon className="h-5 w-5" />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-gray-900 truncate">
                      {email.subject}
                    </p>
                    <p className="text-sm text-gray-500">
                      {email.sender} • {new Date(email.timestamp).toLocaleDateString()}
                    </p>
                  </div>
                  <div className="text-right">
                    <span className={`text-sm font-medium ${getConfidenceColor(confidence)}`}>
                      {Math.round(confidence * 100)}%
                    </span>
                    <div className="text-xs text-gray-500 capitalize">
                      {classification.primary_classification}
                    </div>
                  </div>
                </div>
              )
            })}
          </div>
        </div>
      </div>
    </div>
  )
}