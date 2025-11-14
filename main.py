"""
AI Email Agent - Main Orchestrator
Coordinates all components for automated quotation processing
"""
import logging
import time
import sys
import signal
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import traceback

# Import our modules
from config import Config
from email_connector import EmailConnector
from quotation_detector import EmailClassifier
from ai_analyzer import AIAnalyzer
from reply_generator import ReplyGenerator
from console_reporter import ConsoleReporter

class AIEmailAgent:
    """Main orchestrator for AI Email Agent"""
    
    def __init__(self):
        self.setup_logging()
        self.logger = logging.getLogger(__name__)
        
        # Initialize components
        self.email_connector = EmailConnector()
        self.email_classifier = EmailClassifier()  # Updated to use EmailClassifier
        self.ai_analyzer = AIAnalyzer()
        self.reply_generator = ReplyGenerator()
        self.console_reporter = ConsoleReporter()
        
        # Runtime state
        self.running = False
        self.processed_emails = []
        self.session_start = datetime.now()
        self.email_type_stats = {
            'quotation': 0,
            'enquiry': 0,
            'meeting': 0,
            'support': 0,
            'complaint': 0,
            'unknown': 0
        }
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
        self.logger.info("AI Email Agent initialized")
    
    def setup_logging(self) -> None:
        """Setup logging configuration"""
        try:
            # Create logs directory
            import os
            os.makedirs('logs', exist_ok=True)
            
            # Configure logging
            log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            logging.basicConfig(
                level=Config.get_log_level(),
                format=log_format,
                handlers=[
                    logging.FileHandler(Config.LOG_FILE),
                    logging.StreamHandler(sys.stdout)
                ]
            )
            
        except Exception as e:
            print(f"Failed to setup logging: {e}")
            # Fallback to basic logging
            logging.basicConfig(level=logging.INFO)
    
    def _signal_handler(self, signum, frame) -> None:
        """Handle shutdown signals gracefully"""
        self.logger.info(f"Received signal {signum}, shutting down gracefully...")
        self.running = False
    
    def start(self) -> None:
        """Start the email agent"""
        try:
            self.logger.info("Starting AI Email Agent...")
            
            # Validate configuration
            config_errors = Config.validate_config()
            if config_errors:
                self.logger.error("Configuration errors found:")
                for error in config_errors:
                    self.logger.error(f"  - {error}")
                print("❌ Configuration errors found. Please check your .env file.")
                return
            
            # Print system status
            print("🤖 AI EMAIL AGENT - QUOTATION PROCESSING SYSTEM")
            print("=" * 60)
            self.console_reporter.print_system_status()
            
            # Connect to email server
            print("\n📧 Connecting to email server...")
            if not self.email_connector.connect():
                print("❌ Failed to connect to email server")
                self.logger.error("Failed to connect to email server")
                return
            
            print("✅ Connected to email server successfully")
            
            # Start main loop
            self.running = True
            self.main_loop()
            
        except KeyboardInterrupt:
            self.logger.info("Interrupted by user")
        except Exception as e:
            self.logger.error(f"Unexpected error in start(): {e}")
            self.logger.error(traceback.format_exc())
            print(f"❌ Unexpected error: {e}")
        finally:
            self.cleanup()
    
    def main_loop(self) -> None:
        """Main processing loop"""
        self.logger.info("Starting main processing loop")
        
        while self.running:
            try:
                cycle_start = datetime.now()
                print(f"\n🔄 Email check cycle started at {cycle_start.strftime('%H:%M:%S')}")
                
                # Process emails
                cycle_results = self.process_email_cycle()
                
                if cycle_results:
                    self.processed_emails.extend(cycle_results)
                    self._update_session_stats(cycle_results)
                    
                    # Generate session report
                    self.console_reporter.generate_session_report(cycle_results)
                    
                    # Export report if requested
                    if cycle_results:
                        self.console_reporter.export_report(cycle_results)
                else:
                    print("📭 No new emails to process")
                
                # Calculate sleep time
                cycle_duration = datetime.now() - cycle_start
                sleep_time = max(60, (Config.CHECK_INTERVAL * 60) - cycle_duration.total_seconds())
                
                print(f"⏰ Next check in {sleep_time//60:.0f} minutes and {sleep_time%60:.0f} seconds")
                
                # Sleep until next cycle
                for i in range(int(sleep_time)):
                    if not self.running:
                        break
                    time.sleep(1)
                
            except Exception as e:
                self.logger.error(f"Error in main loop: {e}")
                self.logger.error(traceback.format_exc())
                self.console_reporter.log_error(str(e), "Main loop")
                
                # Wait before retrying
                time.sleep(300)  # 5 minutes
    
    def process_email_cycle(self) -> List[Dict]:
        """Process a single email check cycle"""
        cycle_results = []
        
        try:
            # Retrieve unread emails
            print("📥 Retrieving unread emails...")
            emails = self.email_connector.get_unread_emails(limit=50)
            
            if not emails:
                return []
            
            print(f"📬 Found {len(emails)} unread emails")
            
            # Process each email
            for i, email_data in enumerate(emails, 1):
                try:
                    self.console_reporter.print_progress(i, len(emails), "Processing")
                    email_result = self.process_single_email(email_data)
                    
                    if email_result:
                        cycle_results.append(email_result)
                        print(f"  ✅ Processed: {email_data.get('subject', 'No subject')[:50]}...")
                
                except Exception as e:
                    self.logger.error(f"Error processing email {i}: {e}")
                    self.console_reporter.log_error(str(e), f"Email processing {i}")
                    continue
            
            return cycle_results
            
        except Exception as e:
            self.logger.error(f"Error in email cycle: {e}")
            self.console_reporter.log_error(str(e), "Email cycle")
            return []
    
    def process_single_email(self, email_data: Dict) -> Optional[Dict]:
        """Process a single email through the complete pipeline"""
        try:
            # Step 1: Email Classification
            print(f"    🔍 Classifying email...")
            classification = self.email_classifier.classify_email(email_data)
            email_type = classification['primary_classification']
            confidence = classification['confidence']
            is_processable = classification['is_processable']
            
            email_result = {
                'email_data': email_data,
                'classification': classification
            }
            
            # Update statistics
            self.email_type_stats[email_type] = self.email_type_stats.get(email_type, 0) + 1
            
            print(f"    📧 Email classified as: {email_type.upper()} (confidence: {confidence:.2f})")
            
            # If email is not processable, return basic result
            if not is_processable:
                return email_result
            
            # Step 2: Extract detailed information based on email type
            print(f"    📋 Extracting details for {email_type}...")
            details = self.email_classifier.extract_email_details(email_data, classification)
            email_result['details'] = details
            
            # Step 3: AI Analysis (for complex email types)
            if email_type in ['quotation', 'enquiry', 'meeting']:
                print(f"    🤖 Performing AI analysis...")
                analysis = self.ai_analyzer.analyze_email(email_data, details)
                email_result['analysis'] = analysis
            
            # Step 4: Generate automated reply for applicable types
            if Config.AUTO_REPLY_ENABLED and email_type in ['quotation', 'enquiry', 'meeting', 'support']:
                print(f"    📝 Generating automated reply...")
                reply = self._generate_type_specific_reply(email_data, details, email_type)
                
                # Validate reply
                reply_errors = self.reply_generator.validate_reply(reply)
                if not reply_errors:
                    # Send reply
                    print(f"    📤 Sending reply...")
                    success = self.email_connector.send_email(
                        reply['to_email'],
                        reply['subject'],
                        reply['body']
                    )
                    
                    if success:
                        reply['status'] = 'sent'
                        email_result['reply'] = reply
                        print(f"    ✅ Reply sent successfully")
                    else:
                        reply['status'] = 'failed'
                        email_result['reply'] = reply
                        print(f"    ❌ Failed to send reply")
                else:
                    reply['status'] = 'validation_failed'
                    reply['validation_errors'] = reply_errors
                    email_result['reply'] = reply
                    print(f"    ⚠️  Reply validation failed: {reply_errors}")
            
            return email_result
            
        except Exception as e:
            self.logger.error(f"Error processing single email: {e}")
            self.console_reporter.log_error(str(e), "Single email processing")
            return None
    
    def _generate_type_specific_reply(self, email_data: Dict, details: Dict, email_type: str) -> Dict:
        """Generate reply based on email type"""
        try:
            # For now, use the existing reply generator for quotations
            # and create simple auto-responses for other types
            if email_type == 'quotation':
                return self.reply_generator.generate_reply(email_data, details.get('analysis', {}), details)
            elif email_type == 'enquiry':
                return self._generate_enquiry_reply(email_data, details)
            elif email_type == 'meeting':
                return self._generate_meeting_reply(email_data, details)
            elif email_type == 'support':
                return self._generate_support_reply(email_data, details)
            elif email_type == 'complaint':
                return self._generate_complaint_reply(email_data, details)
            else:
                return {
                    'to_email': email_data.get('sender_email', ''),
                    'subject': f"Re: {email_data.get('subject', 'Your message')}",
                    'body': "Thank you for your message. We will get back to you soon.",
                    'template_used': 'default'
                }
        except Exception as e:
            self.logger.error(f"Error generating type-specific reply: {e}")
            return self._generate_default_reply(email_data)
    
    def _generate_enquiry_reply(self, email_data: Dict, details: Dict) -> Dict:
        """Generate reply for enquiry emails"""
        return {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"Re: {email_data.get('subject', 'Your enquiry')}",
            'body': f"""Thank you for your enquiry. We appreciate your interest in our AI agent services.

We have received your inquiry regarding: {details.get('topics', ['your question'])[0] if details.get('topics') else 'our services'}

Our team will review your request and get back to you with detailed information shortly.

Best regards,
AI Agent Team""",
            'template_used': 'enquiry'
        }
    
    def _generate_meeting_reply(self, email_data: Dict, details: Dict) -> Dict:
        """Generate reply for meeting requests"""
        return {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"Re: {email_data.get('subject', 'Meeting request')}",
            'body': f"""Thank you for your meeting request. We have noted your interest in discussing: {details.get('meeting_purpose', 'potential collaboration')}

We will review your proposed times and get back to you with our availability.

Best regards,
AI Agent Team""",
            'template_used': 'meeting'
        }
    
    def _generate_support_reply(self, email_data: Dict, details: Dict) -> Dict:
        """Generate reply for support requests"""
        return {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"Re: {email_data.get('subject', 'Support request')}",
            'body': f"""Thank you for contacting our support team. We have received your request regarding: {details.get('issue_description', 'technical support')}

Your issue has been logged and assigned priority: {details.get('urgency_level', 'normal')}

Our technical team will investigate and respond as soon as possible.

Ticket ID: {datetime.now().strftime('%Y%m%d%H%M%S')}

Best regards,
Support Team""",
            'template_used': 'support'
        }
    
    def _generate_complaint_reply(self, email_data: Dict, details: Dict) -> Dict:
        """Generate reply for complaints"""
        return {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"Re: {email_data.get('subject', 'Your concern')}",
            'body': f"""We are sorry to hear about your experience. We take all feedback seriously and appreciate you bringing this to our attention.

Your complaint regarding: {details.get('complaint_category', 'our service')} has been noted.

We are investigating the matter and will provide a detailed response within 24 hours.

Your satisfaction is important to us.

Best regards,
Customer Service Team""",
            'template_used': 'complaint'
        }
    
    def _generate_default_reply(self, email_data: Dict) -> Dict:
        """Generate a default reply"""
        return {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"Re: {email_data.get('subject', 'Your message')}",
            'body': "Thank you for your message. We will review it and get back to you soon.",
            'template_used': 'default'
        }
    
    def _update_session_stats(self, cycle_results: List[Dict]) -> None:
        """Update session statistics"""
        self.console_reporter.session_stats['emails_processed'] += len(cycle_results)
        
        # Update based on new email classification
        quotations = sum(1 for result in cycle_results if result.get('classification', {}).get('primary_classification') == 'quotation')
        enquiries = sum(1 for result in cycle_results if result.get('classification', {}).get('primary_classification') == 'enquiry')
        meetings = sum(1 for result in cycle_results if result.get('classification', {}).get('primary_classification') == 'meeting')
        support = sum(1 for result in cycle_results if result.get('classification', {}).get('primary_classification') == 'support')
        complaints = sum(1 for result in cycle_results if result.get('classification', {}).get('primary_classification') == 'complaint')
        
        self.console_reporter.session_stats['quotations_detected'] += quotations
        
        # Store additional type statistics
        if not hasattr(self.console_reporter.session_stats, 'email_types'):
            self.console_reporter.session_stats['email_types'] = {
                'enquiry': 0, 'meeting': 0, 'support': 0, 'complaint': 0
            }
        
        self.console_reporter.session_stats['email_types']['enquiry'] += enquiries
        self.console_reporter.session_stats['email_types']['meeting'] += meetings
        self.console_reporter.session_stats['email_types']['support'] += support
        self.console_reporter.session_stats['email_types']['complaint'] += complaints
        
        replies_sent = sum(1 for result in cycle_results if result.get('reply', {}).get('status') == 'sent')
        self.console_reporter.session_stats['replies_sent'] += replies_sent
    
    def cleanup(self) -> None:
        """Cleanup resources"""
        try:
            self.logger.info("Cleaning up resources...")
            
            # Disconnect email
            if self.email_connector.connected:
                self.email_connector.disconnect()
            
            # Generate final report
            if self.processed_emails:
                print("\n" + "="*60)
                print("📊 FINAL SESSION REPORT")
                print("="*60)
                self.console_reporter.generate_session_report(self.processed_emails)
            
            print("\n👋 AI Email Agent shutdown complete")
            self.logger.info("AI Email Agent shutdown complete")
            
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}")
    
    def stop(self) -> None:
        """Stop the agent"""
        self.logger.info("Stopping AI Email Agent...")
        self.running = False
    
    def get_status(self) -> Dict:
        """Get current agent status"""
        return {
            'running': self.running,
            'session_start': self.session_start.isoformat(),
            'emails_processed': len(self.processed_emails),
            'email_connected': self.email_connector.connected,
            'components_ready': {
                'email_connector': self.email_connector is not None,
                'quotation_detector': self.quotation_detector is not None,
                'ai_analyzer': self.ai_analyzer is not None,
                'reply_generator': self.reply_generator is not None,
                'console_reporter': self.console_reporter is not None
            }
        }


def main():
    """Main entry point"""
    try:
        # Create and start the agent
        agent = AIEmailAgent()
        agent.start()
        
    except KeyboardInterrupt:
        print("\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        logging.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()