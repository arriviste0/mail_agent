import React, { useState, useEffect } from 'react'
import {
  Mail,
  Search,
  Filter,
  Eye,
  Send,
  Clock,
  CheckCircle,
  AlertCircle,
  Download,
  RefreshCw,
  MessageSquare,
  Calendar,
  ShoppingCart,
  Headphones,
  XCircle,
  ChevronLeft,
  ChevronRight
} from 'lucide-react'
import { format } from 'date-fns'

export default function EmailMonitoring() {
  const [emails, setEmails] = useState([])
  const [filteredEmails, setFilteredEmails] = useState([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [selectedEmailType, setSelectedEmailType] = useState('all')
  const [selectedEmail, setSelectedEmail] = useState(null)
  const [pagination, setPagination] = useState({
    current_page: 1,
    per_page: 10,
    total_emails: 0,
    total_pages: 0
  })

  // Email type icons mapping
  const getEmailTypeIcon = (type) => {
    const iconMap = {
      enquiry: MessageSquare,
      meeting: Calendar,
      quotation: ShoppingCart,
      support: Headphones,
      complaint: AlertCircle,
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

  // Fetch emails from backend
  const fetchEmails = async (page = 1) => {
    try {
      setLoading(true)
      const response = await fetch(`http://localhost:5000/api/emails/paginated?page=${page}&per_page=${pagination.per_page}`)
      const data = await response.json()
      
      setEmails(data.emails || [])
      setPagination(data.pagination || pagination)
      
      // Apply current filters
      applyFilters(data.emails || [], searchTerm, selectedEmailType)
    } catch (error) {
      console.error('Error fetching emails:', error)
    } finally {
      setLoading(false)
    }
  }

  // Search emails via API
  const searchEmails = async (query) => {
    try {
      setLoading(true)
      const response = await fetch(`http://localhost:5000/api/emails/search?q=${encodeURIComponent(query)}`)
      const data = await response.json()
      
      setEmails(data.emails || [])
      applyFilters(data.emails || [], query, selectedEmailType)
    } catch (error) {
      console.error('Error searching emails:', error)
    } finally {
      setLoading(false)
    }
  }

  // Apply local filters
  const applyFilters = (emailList, search, type) => {
    let filtered = emailList

    // Filter by search term
    if (search) {
      filtered = filtered.filter(email =>
        email.subject.toLowerCase().includes(search.toLowerCase()) ||
        email.sender.toLowerCase().includes(search.toLowerCase()) ||
        email.body.toLowerCase().includes(search.toLowerCase())
      )
    }

    // Filter by email type
    if (type && type !== 'all') {
      filtered = filtered.filter(email =>
        email.classification?.primary_classification === type
      )
    }

    setFilteredEmails(filtered)
  }

  useEffect(() => {
    fetchEmails()
  }, [])

  useEffect(() => {
    applyFilters(emails, searchTerm, selectedEmailType)
  }, [searchTerm, selectedEmailType, emails])

  const handleRefresh = () => {
    fetchEmails(pagination.current_page)
  }

  const handleSearch = (query) => {
    setSearchTerm(query)
    if (query.trim()) {
      searchEmails(query)
    } else {
      fetchEmails(pagination.current_page)
    }
  }

  const handleEmailTypeFilter = (type) => {
    setSelectedEmailType(type)
  }

  const handlePageChange = (newPage) => {
    fetchEmails(newPage)
  }

  return (
    <div className="space-y-6">
      {/* Header Actions */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between space-y-4 sm:space-y-0">
        <div>
          <h2 className="text-2xl font-bold text-gray-900">Email Monitoring</h2>
          <p className="text-sm text-gray-600 mt-1">
            Monitor and manage all processed emails ({filteredEmails.length} emails)
          </p>
        </div>
        
        <div className="flex items-center space-x-3">
          <button
            onClick={handleRefresh}
            disabled={loading}
            className="btn-secondary flex items-center space-x-2"
          >
            <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
            <span>Refresh</span>
          </button>
          
          <button className="btn-primary flex items-center space-x-2">
            <Download className="h-4 w-4" />
            <span>Export</span>
          </button>
        </div>
      </div>

      {/* Search and Filters */}
      <div className="card">
        <div className="card-body">
          <div className="flex flex-col lg:flex-row space-y-4 lg:space-y-0 lg:space-x-4">
            {/* Search */}
            <div className="flex-1">
              <div className="relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
                <input
                  type="text"
                  placeholder="Search emails by subject, sender, or content..."
                  value={searchTerm}
                  onChange={(e) => handleSearch(e.target.value)}
                  className="input-field pl-10"
                />
              </div>
            </div>
            
            {/* Email Type Filter */}
            <div className="flex items-center space-x-2">
              <Filter className="h-4 w-4 text-gray-400" />
              <select
                value={selectedEmailType}
                onChange={(e) => handleEmailTypeFilter(e.target.value)}
                className="input-field"
              >
                <option value="all">All Types</option>
                <option value="enquiry">Enquiry</option>
                <option value="meeting">Meeting</option>
                <option value="quotation">Quotation</option>
                <option value="support">Support</option>
                <option value="complaint">Complaint</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      {/* Email List */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Email List */}
        <div className="lg:col-span-2">
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-medium text-gray-900">
                Processed Emails ({filteredEmails.length})
              </h3>
            </div>
            <div className="card-body p-0">
              {loading ? (
                <div className="flex items-center justify-center p-8">
                  <RefreshCw className="h-8 w-8 animate-spin text-primary-600" />
                  <span className="ml-2 text-gray-600">Loading emails...</span>
                </div>
              ) : (
                <div className="divide-y divide-gray-200">
                  {filteredEmails.length === 0 ? (
                    <div className="p-6 text-center">
                      <Mail className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                      <p className="text-gray-500">No emails found</p>
                      <p className="text-sm text-gray-400 mt-1">
                        Try adjusting your search or filter criteria
                      </p>
                    </div>
                  ) : (
                    filteredEmails.map((email) => {
                      const classification = email.classification || {}
                      const Icon = getEmailTypeIcon(classification.primary_classification)
                      
                      return (
                        <div
                          key={email.id}
                          className={`p-4 hover:bg-gray-50 cursor-pointer transition-colors ${
                            selectedEmail?.id === email.id ? 'bg-primary-50 border-r-2 border-primary-500' : ''
                          }`}
                          onClick={() => setSelectedEmail(email)}
                        >
                          <div className="flex items-start space-x-3">
                            <div className={`p-2 rounded-lg ${getEmailTypeColor(classification.primary_classification)}`}>
                              <Icon className="h-5 w-5" />
                            </div>
                            
                            <div className="flex-1 min-w-0">
                              <div className="flex items-center justify-between">
                                <p className="text-sm font-medium text-gray-900 truncate">
                                  {email.subject}
                                </p>
                                <div className="flex items-center space-x-2">
                                  <span className={`text-xs font-medium ${getConfidenceColor(classification.confidence || 0)}`}>
                                    {Math.round((classification.confidence || 0) * 100)}%
                                  </span>
                                  <span className="status-badge bg-gray-100 text-gray-800 capitalize">
                                    {classification.primary_classification || 'unknown'}
                                  </span>
                                </div>
                              </div>
                              
                              <p className="text-sm text-gray-500 truncate mt-1">
                                From: {email.sender}
                              </p>
                              
                              <div className="flex items-center justify-between mt-2">
                                <p className="text-xs text-gray-400">
                                  {format(new Date(email.timestamp), 'MMM d, yyyy h:mm a')}
                                </p>
                                
                                <div className="flex items-center space-x-2">
                                  <button className="text-primary-600 hover:text-primary-500">
                                    <Eye className="h-4 w-4" />
                                  </button>
                                  {email.ai_reply_generated && (
                                    <button className="text-green-600 hover:text-green-500">
                                      <Send className="h-4 w-4" />
                                    </button>
                                  )}
                                </div>
                              </div>
                            </div>
                          </div>
                        </div>
                      )
                    })
                  )}
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Email Details */}
        <div className="lg:col-span-1">
          <div className="card">
            <div className="card-header">
              <h3 className="text-lg font-medium text-gray-900">
                Email Details
              </h3>
            </div>
            <div className="card-body">
              {selectedEmail ? (
                <div className="space-y-4">
                  <div>
                    <label className="text-sm font-medium text-gray-500">Subject</label>
                    <p className="text-sm text-gray-900 mt-1 font-medium">{selectedEmail.subject}</p>
                  </div>
                  
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <label className="text-sm font-medium text-gray-500">From</label>
                      <p className="text-sm text-gray-900 mt-1">{selectedEmail.sender}</p>
                    </div>
                    <div>
                      <label className="text-sm font-medium text-gray-500">Date</label>
                      <p className="text-sm text-gray-900 mt-1">
                        {format(new Date(selectedEmail.timestamp), 'PPpp')}
                      </p>
                    </div>
                  </div>
                  
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <label className="text-sm font-medium text-gray-500">Type</label>
                      <div className="mt-1">
                        <span className={`status-badge ${getEmailTypeColor(selectedEmail.classification?.primary_classification)}`}>
                          {selectedEmail.classification?.primary_classification || 'Unknown'}
                        </span>
                      </div>
                    </div>
                    <div>
                      <label className="text-sm font-medium text-gray-500">Status</label>
                      <div className="mt-1">
                        <span className={`status-badge ${selectedEmail.ai_reply_generated ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'}`}>
                          {selectedEmail.ai_reply_generated ? 'AI Reply Generated' : 'Pending'}
                        </span>
                      </div>
                    </div>
                  </div>
                  
                  {selectedEmail.classification?.confidence && (
                    <div>
                      <label className="text-sm font-medium text-gray-500">AI Confidence</label>
                      <div className="mt-1">
                        <div className="flex items-center space-x-2">
                          <div className="flex-1 bg-gray-200 rounded-full h-2">
                            <div
                              className="bg-primary-600 h-2 rounded-full"
                              style={{ width: `${selectedEmail.classification.confidence * 100}%` }}
                            />
                          </div>
                          <span className={`text-sm font-medium ${getConfidenceColor(selectedEmail.classification.confidence)}`}>
                            {Math.round(selectedEmail.classification.confidence * 100)}%
                          </span>
                        </div>
                      </div>
                    </div>
                  )}
                  
                  {selectedEmail.summary?.urgency_level && (
                    <div>
                      <label className="text-sm font-medium text-gray-500">Urgency</label>
                      <div className="mt-1">
                        <span className={`status-badge ${
                          selectedEmail.summary.urgency_level === 'high' ? 'bg-red-100 text-red-800' :
                          selectedEmail.summary.urgency_level === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                          'bg-green-100 text-green-800'
                        }`}>
                          {selectedEmail.summary.urgency_level.charAt(0).toUpperCase() + selectedEmail.summary.urgency_level.slice(1)}
                        </span>
                      </div>
                    </div>
                  )}
                  
                  {selectedEmail.summary?.suggested_actions && selectedEmail.summary.suggested_actions.length > 0 && (
                    <div>
                      <label className="text-sm font-medium text-gray-500">Suggested Actions</label>
                      <div className="mt-1 space-y-1">
                        {selectedEmail.summary.suggested_actions.slice(0, 3).map((action, index) => (
                          <p key={index} className="text-sm text-gray-700">• {action}</p>
                        ))}
                      </div>
                    </div>
                  )}
                  
                  <div>
                    <label className="text-sm font-medium text-gray-500">Email Body</label>
                    <div className="mt-1 p-3 bg-gray-50 rounded-lg max-h-40 overflow-y-auto">
                      <p className="text-sm text-gray-700 whitespace-pre-wrap">
                        {selectedEmail.body}
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex space-x-2 pt-4">
                    <button className="btn-primary flex-1 flex items-center justify-center space-x-2">
                      <Send className="h-4 w-4" />
                      <span>Send Reply</span>
                    </button>
                    <button className="btn-secondary">
                      <Download className="h-4 w-4" />
                    </button>
                  </div>
                </div>
              ) : (
                <div className="text-center py-8">
                  <Mail className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                  <p className="text-gray-500">Select an email to view details</p>
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Pagination */}
      {pagination.total_pages > 1 && (
        <div className="card">
          <div className="card-body">
            <div className="flex items-center justify-between">
              <div className="text-sm text-gray-500">
                Showing {((pagination.current_page - 1) * pagination.per_page) + 1} to {Math.min(pagination.current_page * pagination.per_page, pagination.total_emails)} of {pagination.total_emails} emails
              </div>
              <div className="flex items-center space-x-2">
                <button
                  onClick={() => handlePageChange(pagination.current_page - 1)}
                  disabled={!pagination.has_prev}
                  className="btn-secondary disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  <ChevronLeft className="h-4 w-4" />
                  Previous
                </button>
                <span className="text-sm text-gray-600">
                  Page {pagination.current_page} of {pagination.total_pages}
                </span>
                <button
                  onClick={() => handlePageChange(pagination.current_page + 1)}
                  disabled={!pagination.has_next}
                  className="btn-secondary disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  Next
                  <ChevronRight className="h-4 w-4" />
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}