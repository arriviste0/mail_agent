"""
Configuration management for AI Email Agent
Handles environment variables and default settings
"""
import os
import logging
from dotenv import load_dotenv
from typing import List, Optional

# Load environment variables
load_dotenv()

class Config:
    """Central configuration class for the AI Email Agent"""
    
    # Email Settings
    EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS', '')
    EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', '')
    
    # IMAP Settings
    IMAP_SERVER = os.getenv('IMAP_SERVER', 'imap.gmail.com')
    IMAP_PORT = int(os.getenv('IMAP_PORT', '993'))
    USE_IMAP = os.getenv('USE_IMAP', 'True').lower() == 'true'
    
    # POP3 Settings (Alternative)
    POP3_SERVER = os.getenv('POP3_SERVER', 'pop.gmail.com')
    POP3_PORT = int(os.getenv('POP3_PORT', '995'))
    USE_POP3 = os.getenv('USE_POP3', 'False').lower() == 'true'
    
    # Agent Settings
    CHECK_INTERVAL = int(os.getenv('CHECK_INTERVAL', '30'))  # minutes
    COMPANY_NAME = os.getenv('COMPANY_NAME', 'Your Company')
    CONTACT_INFO = os.getenv('CONTACT_INFO', 'contact@company.com | +1-XXX-XXX-XXXX')
    
    # Email Processing
    SPECIFIC_SENDERS = [sender.strip() for sender in os.getenv('SPECIFIC_SENDERS', '').split(',') if sender.strip()]
    MAX_EMAIL_SIZE = int(os.getenv('MAX_EMAIL_SIZE', '10485760'))  # 10MB
    SUPPORTED_ATTACHMENTS = [ext.strip() for ext in os.getenv('SUPPORTED_ATTACHMENTS', 'pdf,docx,xlsx').split(',')]
    
    # AI Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
    
    # Gemini Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
    GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')
    
    # AI Provider Selection
    AI_PROVIDER = os.getenv('AI_PROVIDER', 'gemini').lower()  # 'gemini' or 'openai'
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/email_agent.log')
    
    # Security
    ENABLE_SSL = os.getenv('ENABLE_SSL', 'True').lower() == 'true'
    ENABLE_START_TLS = os.getenv('ENABLE_START_TLS', 'True').lower() == 'true'
    
    # Reply Settings
    AUTO_REPLY_ENABLED = os.getenv('AUTO_REPLY_ENABLED', 'True').lower() == 'true'
    REPLY_SUBJECT_PREFIX = os.getenv('REPLY_SUBJECT_PREFIX', '[AI Agent]')
    AUTO_REPLY_SIGNATURE = os.getenv('AUTO_REPLY_SIGNATURE', 'This is an automated reply from our AI system.')
    
    # Quotation Keywords for Detection
    QUOTATION_KEYWORDS = [
        'quotation', 'quote', 'rfq', 'rfp', 'proposal', 'price', 'pricing',
        'estimate', 'bid', 'tender', 'offer', 'cost', 'budget', 'quote request',
        'request for quotation', 'request for proposal', 'price quote', 'cost estimate'
    ]
    
    @classmethod
    def validate_config(cls) -> List[str]:
        """Validate configuration and return list of errors"""
        errors = []
        
        if not cls.EMAIL_ADDRESS:
            errors.append("EMAIL_ADDRESS is required")
        
        if not cls.EMAIL_PASSWORD:
            errors.append("EMAIL_PASSWORD is required")
        
        if not cls.USE_IMAP and not cls.USE_POP3:
            errors.append("Either IMAP or POP3 must be enabled")
        
        if cls.USE_IMAP and cls.USE_POP3:
            errors.append("Only one protocol (IMAP or POP3) should be enabled")
        
        if cls.CHECK_INTERVAL < 1:
            errors.append("CHECK_INTERVAL must be at least 1 minute")
        
        return errors
    
    @classmethod
    def get_log_level(cls) -> int:
        """Convert string log level to logging constant"""
        level_map = {
            'DEBUG': logging.DEBUG,
            'INFO': logging.INFO,
            'WARNING': logging.WARNING,
            'ERROR': logging.ERROR,
            'CRITICAL': logging.CRITICAL
        }
        return level_map.get(cls.LOG_LEVEL.upper(), logging.INFO)
    
    @classmethod
    def should_process_sender(cls, sender_email: str) -> bool:
        """Check if sender should be processed"""
        if not cls.SPECIFIC_SENDERS:
            return True  # Process all senders if no specific list
        
        return sender_email.lower() in [s.lower() for s in cls.SPECIFIC_SENDERS]
    
    @classmethod
    def is_quotation_email(cls, subject: str, content: str) -> bool:
        """Check if email is likely a quotation request"""
        text_to_check = f"{subject} {content}".lower()
        return any(keyword in text_to_check for keyword in cls.QUOTATION_KEYWORDS)
    
    @classmethod
    def is_supported_attachment(cls, filename: str) -> bool:
        """Check if attachment type is supported"""
        if not filename or '.' not in filename:
            return False
        
        extension = filename.split('.')[-1].lower()
        return extension in [ext.lower() for ext in cls.SUPPORTED_ATTACHMENTS]