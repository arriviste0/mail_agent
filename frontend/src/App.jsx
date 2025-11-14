import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './pages/Dashboard'
import EmailMonitoring from './pages/EmailMonitoring'
import Configuration from './pages/Configuration'
import Reports from './pages/Reports'
import { EmailProvider } from './context/EmailContext'

function App() {
  return (
    <EmailProvider>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/emails" element={<EmailMonitoring />} />
          <Route path="/configuration" element={<Configuration />} />
          <Route path="/reports" element={<Reports />} />
        </Routes>
      </Layout>
    </EmailProvider>
  )
}

export default App