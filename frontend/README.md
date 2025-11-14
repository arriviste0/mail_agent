# AI Email Agent Frontend

A modern React dashboard for monitoring and managing the AI email agent system. Built with React, Vite, and Tailwind CSS.

## Features

- **Real-time Dashboard** - Monitor agent status and performance metrics
- **Email Monitoring** - View and manage processed email quotations
- **Configuration Management** - Easy setup and configuration of agent settings
- **Analytics & Reports** - Comprehensive reporting with charts and insights
- **Responsive Design** - Works seamlessly on desktop and mobile devices

## Tech Stack

- **React 18** - Modern React with hooks and context
- **Vite** - Fast build tool and development server
- **Tailwind CSS** - Utility-first CSS framework
- **React Router** - Client-side routing
- **Chart.js** - Data visualization and charts
- **Lucide React** - Modern icon library
- **React Hot Toast** - Beautiful toast notifications

## Getting Started

### Prerequisites

- Node.js (version 16 or higher)
- npm or yarn
- The AI Email Agent backend running

### Installation

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```

4. **Open your browser and visit:**
   ```
   http://localhost:3000
   ```

### Build for Production

```bash
npm run build
```

The built files will be in the `dist` directory.

## Project Structure

```
frontend/
├── public/                 # Static assets
├── src/
│   ├── components/        # Reusable components
│   │   └── Layout.jsx    # Main layout wrapper
│   ├── context/          # React context providers
│   │   └── EmailContext.jsx # Email agent state management
│   ├── pages/            # Page components
│   │   ├── Dashboard.jsx     # Main dashboard
│   │   ├── EmailMonitoring.jsx # Email list and details
│   │   ├── Configuration.jsx   # Settings and configuration
│   │   └── Reports.jsx        # Analytics and reports
│   ├── App.jsx          # Main app component
│   ├── main.jsx         # App entry point
│   └── index.css        # Global styles
├── package.json
├── vite.config.js
├── tailwind.config.js
└── README.md
```

## Features Overview

### Dashboard
- Agent status monitoring
- Real-time statistics
- Performance charts
- Recent activity feed
- Quick action buttons

### Email Monitoring
- List of processed emails
- Email details view
- Search and filter capabilities
- Quotation detection indicators
- Manual reply options

### Configuration
- Email account settings (Gmail)
- AI provider configuration (Gemini/OpenAI)
- Agent behavior settings
- Connection testing
- Company information setup

### Reports & Analytics
- Processing statistics
- Performance charts
- Confidence score analysis
- Export capabilities (PDF/CSV)
- Activity logs

## Configuration

The frontend includes a configuration interface that allows you to set up:

### Email Settings
- Gmail address and app password
- IMAP server configuration
- Check interval settings
- Connection testing

### AI Configuration
- AI provider selection (Gemini/OpenAI)
- API key management
- Model selection
- Confidence thresholds

### Agent Settings
- Auto-reply enable/disable
- Reply template selection
- Company branding
- Processing behavior

## Integration with Backend

The frontend communicates with the AI Email Agent backend through:

1. **Context API** - Manages application state
2. **API Simulation** - Currently uses mock data for demonstration
3. **Real-time Updates** - Simulated periodic email processing
4. **Configuration Management** - Settings persistence simulation

To connect with the actual Python backend, you would need to:

1. Create API endpoints in the Python backend
2. Replace the mock data with actual API calls
3. Implement WebSocket connections for real-time updates
4. Add proper error handling and authentication

## Customization

### Styling
- Modify `tailwind.config.js` for theme customization
- Update `src/index.css` for global styles
- Customize component styles in individual files

### Components
- Add new pages by creating files in `src/pages/`
- Reusable components go in `src/components/`
- State management in `src/context/`

### Data Flow
- All application state is managed in `EmailContext.jsx`
- Add new actions and state properties as needed
- The context provides all data and methods to components

## Development Guidelines

### Code Style
- Use functional components with hooks
- Follow React best practices
- Use Tailwind CSS for styling
- Maintain consistent file structure

### State Management
- Use React Context for global state
- Keep components focused and reusable
- Handle loading and error states
- Implement proper form validation

### Performance
- Optimize re-renders with useMemo/useCallback
- Lazy load components when needed
- Minimize bundle size
- Use efficient data structures

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
1. Check the main AI Email Agent documentation
2. Review the configuration settings
3. Verify the backend connection
4. Check the browser console for errors

## Future Enhancements

- Real-time WebSocket integration
- Advanced filtering and search
- Email template editor
- Custom dashboard widgets
- Mobile app companion
- Advanced reporting features