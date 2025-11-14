# AI Email Agent - Quotation Processing System

An intelligent email agent that automatically processes quotation emails, generates AI-powered analysis, and sends temporary replies.

## Features

- **Email Connectivity**: IMAP/POP3 integration with Gmail
- **Intelligent Detection**: Identifies quotation emails by subject, content, and attachments
- **AI Analysis**: Generates summaries and recommendations for each quotation
- **Automated Replies**: Sends immediate temporary responses
- **Console Reporting**: Detailed analysis reports with actionable insights
- **Configurable**: Environment-based configuration

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   Copy `.env.example` to `.env` and fill in your email credentials:
   ```bash
   cp .env.example .env
   ```

3. **Run the Agent**:
   ```bash
   python main.py
   ```

## Configuration

The agent uses environment variables for secure configuration:

- `EMAIL_ADDRESS`: Your Gmail email address
- `EMAIL_PASSWORD`: Your email password (or app-specific password)
- `IMAP_SERVER`: IMAP server (usually imap.gmail.com)
- `IMAP_PORT`: IMAP port (usually 993)
- `POP3_SERVER`: POP3 server (if using POP3) - usually pop.gmail.com
- `POP3_PORT`: POP3 port (if using POP3)
- `CHECK_INTERVAL`: Email check frequency in minutes (default: 30)
- `SPECIFIC_SENDERS`: Comma-separated list of sender emails to process
- `COMPANY_NAME`: Your company name for replies
- `CONTACT_INFO`: Your contact information for replies

## Email Detection Criteria

The agent detects quotation emails by:
- Subject line containing: "quotation", "quote", "rfq", "price", "proposal"
- Email content with quotation-related keywords
- Attachments with quotation-related filenames
- Specific sender email addresses (if configured)

## AI Analysis Features

- **Email Summary**: Concise overview of the quotation request
- **Key Requirements**: Extracted requirements and specifications
- **Action Items**: Recommended next steps
- **Priority Assessment**: Urgency and importance evaluation
- **Response Suggestions**: Draft reply content recommendations

## Temporary Reply Template

The agent sends automated replies with:
- Professional acknowledgment
- Reference to quotation processing
- Expected response timeline
- Company branding

## Report Format

Console reports include:
- Email metadata (sender, subject, time)
- AI-generated summary
- Extracted requirements
- Actionable recommendations
- Priority level assessment
- Suggested response strategy

## Security Notes

- Use app-specific passwords for email access
- Store credentials securely in environment variables
- Consider using OAuth2 for production deployments
- Enable IMAP/POP3 in your email account settings

## Monitoring

The agent runs continuously and:
- Checks for new emails every 30 minutes (configurable)
- Processes only unread quotation emails
- Marks processed emails to avoid duplicates
- Logs all activities to console
- Handles connection errors gracefully

## Customization

Modify these files for customization:
- `config.py`: Configuration settings
- `templates/reply_template.txt`: Reply message template
- `analyzers/quotation_analyzer.py`: AI analysis logic
- `detectors/email_detector.py`: Email detection rules

## Dependencies

- `imaplib`: IMAP email connectivity
- `poplib`: POP3 email connectivity
- `email`: Email parsing and formatting
- `re`: Regular expressions for text processing
- `datetime`: Date/time handling
- `os`, `dotenv`: Environment configuration
- `json`: Data serialization
- `logging`: Activity logging