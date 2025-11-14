"""
Email Connectivity Module
Handles IMAP and POP3 connections to retrieve and send emails
"""
import imaplib
import poplib
import email
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from typing import List, Dict, Optional, Tuple
import logging
from datetime import datetime, timedelta
import re
from config import Config

class EmailConnector:
    """Handles email connectivity via IMAP and POP3"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.connection = None
        self.connected = False
        
    def connect(self) -> bool:
        """Establish connection to email server"""
        try:
            if Config.USE_IMAP:
                return self._connect_imap()
            elif Config.USE_POP3:
                return self._connect_pop3()
            else:
                self.logger.error("No email protocol enabled")
                return False
        except Exception as e:
            self.logger.error(f"Failed to connect to email server: {e}")
            return False
    
    def _connect_imap(self) -> bool:
        """Connect via IMAP"""
        try:
            self.logger.info(f"Connecting to IMAP server: {Config.IMAP_SERVER}:{Config.IMAP_PORT}")
            
            if Config.ENABLE_SSL:
                self.connection = imaplib.IMAP4_SSL(Config.IMAP_SERVER, Config.IMAP_PORT)
            else:
                self.connection = imaplib.IMAP4(Config.IMAP_SERVER, Config.IMAP_PORT)
            
            if Config.ENABLE_START_TLS and not Config.ENABLE_SSL:
                self.connection.starttls()
            
            self.connection.login(Config.EMAIL_ADDRESS, Config.EMAIL_PASSWORD)
            self.connected = True
            self.logger.info("IMAP connection established successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"IMAP connection failed: {e}")
            return False
    
    def _connect_pop3(self) -> bool:
        """Connect via POP3"""
        try:
            self.logger.info(f"Connecting to POP3 server: {Config.POP3_SERVER}:{Config.POP3_PORT}")
            
            if Config.ENABLE_SSL:
                self.connection = poplib.POP3_SSL(Config.POP3_SERVER, Config.POP3_PORT)
            else:
                self.connection = poplib.POP3(Config.POP3_SERVER, Config.POP3_PORT)
            
            if Config.ENABLE_START_TLS and not Config.ENABLE_SSL:
                # For POP3 STARTTLS, we'd need to handle it differently
                pass
            
            self.connection.user(Config.EMAIL_ADDRESS)
            self.connection.pass_(Config.EMAIL_PASSWORD)
            self.connected = True
            self.logger.info("POP3 connection established successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"POP3 connection failed: {e}")
            return False
    
    def disconnect(self):
        """Close email connection"""
        try:
            if self.connection:
                if Config.USE_IMAP:
                    self.connection.logout()
                elif Config.USE_POP3:
                    self.connection.quit()
                
                self.connected = False
                self.logger.info("Email connection closed")
        except Exception as e:
            self.logger.error(f"Error disconnecting: {e}")
    
    def get_unread_emails(self, limit: int = 50) -> List[Dict]:
        """Retrieve unread emails"""
        if not self.connected:
            self.logger.error("Not connected to email server")
            return []
        
        try:
            if Config.USE_IMAP:
                return self._get_imap_unread_emails(limit)
            elif Config.USE_POP3:
                return self._get_pop3_unread_emails(limit)
            return []
        except Exception as e:
            self.logger.error(f"Error retrieving emails: {e}")
            return []
    
    def _get_imap_unread_emails(self, limit: int) -> List[Dict]:
        """Get unread emails via IMAP"""
        emails = []
        
        try:
            # Select inbox
            self.connection.select('INBOX')
            
            # Search for unread emails
            date_since = (datetime.now() - timedelta(days=7)).strftime("%d-%b-%Y")
            search_criteria = f'(UNSEEN SINCE {date_since})'
            
            typ, msg_nums = self.connection.search(None, search_criteria)
            
            if typ != 'OK':
                self.logger.error(f"IMAP search failed: {typ}")
                return emails
            
            msg_nums = msg_nums[0].split()
            msg_nums = msg_nums[:limit]  # Limit number of emails
            
            for msg_num in msg_nums:
                try:
                    typ, msg_data = self.connection.fetch(msg_num, '(RFC822)')
                    if typ == 'OK':
                        email_body = msg_data[0][1]
                        email_message = email.message_from_bytes(email_body)
                        
                        email_dict = self._parse_email_message(email_message)
                        if email_dict:
                            emails.append(email_dict)
                            
                            # Mark as read
                            self.connection.store(msg_num, '+FLAGS', '\\Seen')
                
                except Exception as e:
                    self.logger.error(f"Error processing IMAP message {msg_num}: {e}")
                    continue
            
            self.logger.info(f"Retrieved {len(emails)} unread emails via IMAP")
            return emails
            
        except Exception as e:
            self.logger.error(f"IMAP email retrieval failed: {e}")
            return []
    
    def _get_pop3_unread_emails(self, limit: int) -> List[Dict]:
        """Get unread emails via POP3"""
        emails = []
        
        try:
            # Get message count
            num_messages = len(self.connection.list()[1])
            if num_messages == 0:
                return emails
            
            # Process last N messages (most recent first)
            start_msg = max(1, num_messages - limit + 1)
            
            for i in range(num_messages, start_msg - 1, -1):
                try:
                    # Retrieve message (this marks it as read in POP3)
                    response = self.connection.retr(i)
                    msg_lines = response[1]
                    msg_string = b'\n'.join(msg_lines).decode('utf-8', errors='ignore')
                    
                    email_message = email.message_from_string(msg_string)
                    email_dict = self._parse_email_message(email_message)
                    
                    if email_dict:
                        emails.append(email_dict)
                        
                except Exception as e:
                    self.logger.error(f"Error processing POP3 message {i}: {e}")
                    continue
            
            self.logger.info(f"Retrieved {len(emails)} emails via POP3")
            return emails
            
        except Exception as e:
            self.logger.error(f"POP3 email retrieval failed: {e}")
            return []
    
    def _parse_email_message(self, email_message) -> Optional[Dict]:
        """Parse email message into structured dictionary"""
        try:
            # Extract basic headers
            subject = email_message.get('Subject', '')
            sender = email_message.get('From', '')
            date = email_message.get('Date', '')
            
            # Clean up sender email
            sender_email = self._extract_email_address(sender)
            
            # Extract body content
            body_content = self._extract_email_body(email_message)
            
            # Extract attachments
            attachments = self._extract_attachments(email_message)
            
            return {
                'subject': subject,
                'sender': sender,
                'sender_email': sender_email,
                'date': date,
                'body': body_content,
                'attachments': attachments,
                'message_id': email_message.get('Message-ID', ''),
                'raw_message': email_message
            }
            
        except Exception as e:
            self.logger.error(f"Error parsing email message: {e}")
            return None
    
    def _extract_email_address(self, from_header: str) -> str:
        """Extract email address from From header"""
        try:
            # Pattern to match email addresses
            email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
            matches = re.findall(email_pattern, from_header)
            return matches[0] if matches else from_header
        except Exception:
            return from_header
    
    def _extract_email_body(self, email_message) -> str:
        """Extract text body from email message"""
        try:
            body_parts = []
            
            if email_message.is_multipart():
                for part in email_message.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition", ""))
                    
                    # Skip attachments
                    if "attachment" not in content_disposition:
                        if content_type == "text/plain":
                            body_parts.append(part.get_payload(decode=True).decode('utf-8', errors='ignore'))
                        elif content_type == "text/html":
                            # Could add HTML to text conversion here
                            body_parts.append(part.get_payload(decode=True).decode('utf-8', errors='ignore'))
            else:
                body_parts.append(email_message.get_payload(decode=True).decode('utf-8', errors='ignore'))
            
            return '\n'.join(body_parts)
            
        except Exception as e:
            self.logger.error(f"Error extracting email body: {e}")
            return ""
    
    def _extract_attachments(self, email_message) -> List[Dict]:
        """Extract attachment information from email"""
        attachments = []
        
        try:
            if email_message.is_multipart():
                for part in email_message.walk():
                    content_disposition = str(part.get("Content-Disposition", ""))
                    
                    if "attachment" in content_disposition:
                        filename = part.get_filename()
                        content_type = part.get_content_type()
                        
                        if filename:
                            attachments.append({
                                'filename': filename,
                                'content_type': content_type,
                                'size': len(part.get_payload())
                            })
            
            return attachments
            
        except Exception as e:
            self.logger.error(f"Error extracting attachments: {e}")
            return []
    
    def send_email(self, to_email: str, subject: str, body: str, attachments: List[str] = None) -> bool:
        """Send email via SMTP"""
        try:
            self.logger.info(f"Sending email to: {to_email}")
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = Config.EMAIL_ADDRESS
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add body
            msg.attach(MIMEText(body, 'plain'))
            
            # Add attachments
            if attachments:
                for file_path in attachments:
                    try:
                        with open(file_path, "rb") as attachment:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(attachment.read())
                            
                        encoders.encode_base64(part)
                        part.add_header(
                            'Content-Disposition',
                            f'attachment; filename= {file_path.split("/")[-1]}'
                        )
                        msg.attach(part)
                    except Exception as e:
                        self.logger.error(f"Error attaching file {file_path}: {e}")
            
            # Send email via SMTP
            # Use Gmail SMTP server for Gmail accounts
            if 'gmail.com' in Config.EMAIL_ADDRESS.lower():
                smtp_server = 'smtp.gmail.com'
                smtp_port = 587
            else:
                smtp_server = Config.IMAP_SERVER
                smtp_port = 587
            
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(Config.EMAIL_ADDRESS, Config.EMAIL_PASSWORD)
            
            text = msg.as_string()
            server.sendmail(Config.EMAIL_ADDRESS, to_email, text)
            server.quit()
            
            self.logger.info("Email sent successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Error sending email: {e}")
            return False