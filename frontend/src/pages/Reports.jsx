import React, { useState } from 'react'
import { 
  FileText, 
  Download, 
  Calendar, 
  Filter,
  BarChart3,
  PieChart,
  TrendingUp,
  Mail,
  CheckCircle,
  AlertCircle,
  Clock,
  RefreshCw
} from 'lucide-react'
import { useEmail } from '../context/EmailContext'
import { Line, Bar, Doughnut } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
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
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
)

export default function Reports() {
  const { processedEmails, statistics, logs } = useEmail()
  const [dateRange, setDateRange] = useState('7days')
  const [reportType, setReportType] = useState('overview')

  // Sample data for charts
  const emailProcessingData = {
    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    datasets: [
      {
        label: 'Emails Processed',
        data: [12, 19, 3, 5, 2, 3, 7],
        backgroundColor: 'rgba(59, 130, 246, 0.8)',
      },
      {
        label: 'Quotations Detected',
        data: [2, 3, 1, 1, 0, 1, 2],
        backgroundColor: 'rgba(34, 197, 94, 0.8)',
      },
    ],
  }

  const successRateData = {
    labels: ['Successful', 'Failed', 'Pending'],
    datasets: [
      {
        data: [85, 5, 10],
        backgroundColor: [
          'rgba(34, 197, 94, 0.8)',
          'rgba(239, 68, 68, 0.8)',
          'rgba(245, 158, 11, 0.8)',
        ],
        borderWidth: 2,
      },
    ],
  }

  const confidenceDistribution = {
    labels: ['90-100%', '80-90%', '70-80%', '60-70%', '50-60%', '<50%'],
    datasets: [
      {
        label: 'Distribution',
        data: [45, 25, 15, 10, 3, 2],
        borderColor: 'rgb(59, 130, 246)',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
        tension: 0.4,
      },
    ],
  }

  const reportTypes = [
    { id: 'overview', name: 'Overview Report', icon: BarChart3 },
    { id: 'performance', name: 'Performance Report', icon: TrendingUp },
    { id: 'analysis', name: 'Analysis Report', icon: PieChart },
    { id: 'detailed', name: 'Detailed Report', icon: FileText },
  ]

  const handleExport = (format) => {
    // In a real app, this would generate and download the report
    console.log(`Exporting ${reportType} report as ${format}`)
  }

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top',
      },
    },
  }

  const doughnutOptions = {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
      },
    },
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between space-y-4 sm:space-y-0">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Reports & Analytics</h2>
          <p className="text-sm text-gray-600 mt-1">
            Comprehensive analysis of email processing performance
          </p>
        </div>
        
        <div className="flex items-center space-x-3">
          <select 
            value={dateRange}
            onChange={(e) => setDateRange(e.target.value)}
            className="input-field"
          >
            <option value="7days">Last 7 days</option>
            <option value="30days">Last 30 days</option>
            <option value="90days">Last 90 days</option>
            <option value="1year">Last year</option>
          </select>
          
          <div className="flex items-center space-x-2">
            <button 
              onClick={() => handleExport('pdf')}
              className="btn-secondary flex items-center space-x-2"
            >
              <Download className="h-4 w-4" />
              <span>PDF</span>
            </button>
            <button 
              onClick={() => handleExport('csv')}
              className="btn-secondary flex items-center space-x-2"
            >
              <Download className="h-4 w-4" />
              <span>CSV</span>
            </button>
          </div>
        </div>
      </div>

      {/* Report Type Selector */}
      <div className="card">
        <div className="card-body">
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {reportTypes.map((type) => {
              const Icon = type.icon
              return (
                <button
                  key={type.id}
                  onClick={() => setReportType(type.id)}
                  className={`flex items-center space-x-3 p-4 rounded-lg border-2 transition-colors ${
                    reportType === type.id
                      ? 'border-primary-500 bg-primary-50'
                      : 'border-gray-200 hover:border-gray-300'
                  }`}
                >
                  <Icon className={`h-6 w-6 ${
                    reportType === type.id ? 'text-primary-600' : 'text-gray-400'
                  }`} />
                  <span className={`text-sm font-medium ${
                    reportType === type.id ? 'text-primary-700' : 'text-gray-600'
                  }`}>
                    {type.name}
                  </span>
                </button>
              )
            })}
          </div>
        </div>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        <div className="card">
          <div className="card-body">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Mail className="h-8 w-8 text-primary-600" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Total Emails
                  </dt>
                  <dd className="text-2xl font-semibold text-gray-900">
                    {statistics.totalEmails.toLocaleString()}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-body">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <CheckCircle className="h-8 w-8 text-success-600" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Quotations Found
                  </dt>
                  <dd className="text-2xl font-semibold text-gray-900">
                    {statistics.quotationsDetected.toLocaleString()}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-body">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <TrendingUp className="h-8 w-8 text-warning-600" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Success Rate
                  </dt>
                  <dd className="text-2xl font-semibold text-gray-900">
                    {processedEmails.length > 0 
                      ? Math.round((statistics.quotationsDetected / statistics.totalEmails) * 100)
                      : 0
                    }%
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-body">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <AlertCircle className="h-8 w-8 text-danger-600" />
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Errors
                  </dt>
                  <dd className="text-2xl font-semibold text-gray-900">
                    {statistics.errors.toLocaleString()}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Email Processing Trends */}
        <div className="card">
          <div className="card-header">
            <h3 className="text-lg font-medium text-gray-900">
              Email Processing Trends
            </h3>
            <p className="text-sm text-gray-500">
              Daily email processing and quotation detection
            </p>
          </div>
          <div className="card-body">
            <div className="h-64">
              <Bar data={emailProcessingData} options={chartOptions} />
            </div>
          </div>
        </div>

        {/* Success Rate Distribution */}
        <div className="card">
          <div className="card-header">
            <h3 className="text-lg font-medium text-gray-900">
              Processing Status Distribution
            </h3>
            <p className="text-sm text-gray-500">
              Breakdown of email processing outcomes
            </p>
          </div>
          <div className="card-body">
            <div className="h-64">
              <Doughnut data={successRateData} options={doughnutOptions} />
            </div>
          </div>
        </div>

        {/* Confidence Distribution */}
        <div className="card">
          <div className="card-header">
            <h3 className="text-lg font-medium text-gray-900">
              Confidence Score Distribution
            </h3>
            <p className="text-sm text-gray-500">
              AI detection confidence level analysis
            </p>
          </div>
          <div className="card-body">
            <div className="h-64">
              <Line data={confidenceDistribution} options={chartOptions} />
            </div>
          </div>
        </div>

        {/* Recent Logs */}
        <div className="card">
          <div className="card-header">
            <h3 className="text-lg font-medium text-gray-900">
              Recent Activity Log
            </h3>
            <p className="text-sm text-gray-500">
              Latest system activities and events
            </p>
          </div>
          <div className="card-body">
            <div className="space-y-3 max-h-64 overflow-y-auto">
              {logs.slice(0, 10).map((log) => (
                <div key={log.id} className="flex items-start space-x-3">
                  <div className={`flex-shrink-0 w-2 h-2 rounded-full mt-2 ${
                    log.type === 'success' ? 'bg-success-500' :
                    log.type === 'error' ? 'bg-danger-500' :
                    log.type === 'warning' ? 'bg-warning-500' :
                    'bg-primary-500'
                  }`} />
                  <div className="flex-1 min-w-0">
                    <p className="text-sm text-gray-900">{log.message}</p>
                    <p className="text-xs text-gray-500">
                      {new Date(log.timestamp).toLocaleString()}
                    </p>
                  </div>
                </div>
              ))}
              {logs.length === 0 && (
                <div className="text-center py-4">
                  <Clock className="h-8 w-8 text-gray-400 mx-auto mb-2" />
                  <p className="text-sm text-gray-500">No recent activity</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Report Summary */}
      <div className="card">
        <div className="card-header">
          <h3 className="text-lg font-medium text-gray-900">Report Summary</h3>
          <p className="text-sm text-gray-500">
            Key insights and recommendations for the selected period
          </p>
        </div>
        <div className="card-body">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h4 className="text-sm font-medium text-gray-900 mb-3">Performance Insights</h4>
              <ul className="space-y-2 text-sm text-gray-600">
                <li className="flex items-start space-x-2">
                  <CheckCircle className="h-4 w-4 text-success-500 mt-0.5" />
                  <span>High detection accuracy with 85% confidence average</span>
                </li>
                <li className="flex items-start space-x-2">
                  <CheckCircle className="h-4 w-4 text-success-500 mt-0.5" />
                  <span>Consistent processing rate throughout the week</span>
                </li>
                <li className="flex items-start space-x-2">
                  <AlertCircle className="h-4 w-4 text-warning-500 mt-0.5" />
                  <span>Peak activity on weekdays with lower weekend volume</span>
                </li>
                <li className="flex items-start space-x-2">
                  <CheckCircle className="h-4 w-4 text-success-500 mt-0.5" />
                  <span>Minimal error rate indicates stable system performance</span>
                </li>
              </ul>
            </div>
            
            <div>
              <h4 className="text-sm font-medium text-gray-900 mb-3">Recommendations</h4>
              <ul className="space-y-2 text-sm text-gray-600">
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-primary-500 mt-0.5" />
                  <span>Consider increasing check frequency during peak business hours</span>
                </li>
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-primary-500 mt-0.5" />
                  <span>Optimize response templates based on detected patterns</span>
                </li>
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-primary-500 mt-0.5" />
                  <span>Implement custom filters for high-value quotation sources</span>
                </li>
                <li className="flex items-start space-x-2">
                  <TrendingUp className="h-4 w-4 text-primary-500 mt-0.5" />
                  <span>Monitor and adjust confidence thresholds for better precision</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}