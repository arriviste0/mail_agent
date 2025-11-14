"""
Console Report System
Generates detailed console reports for email processing and analysis
"""
import logging
from typing import Dict, List, Optional
from datetime import datetime
import json
import os

# Try to import colorama, fall back if not available
try:
    from colorama import Fore, Style, Back
    COLORAMA_AVAILABLE = True
except ImportError:
    # Fallback color codes for systems without colorama
    class Fore:
        RED = '\033[91m'
        GREEN = '\033[92m'
        YELLOW = '\033[93m'
        BLUE = '\033[94m'
        MAGENTA = '\033[95m'
        CYAN = '\033[96m'
        WHITE = '\033[97m'
        RESET = '\033[0m'
    
    class Style:
        RESET_ALL = '\033[0m'
    
    COLORAMA_AVAILABLE = False

class ConsoleReporter:
    """Handles console reporting and visualization"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.session_stats = {
            'emails_processed': 0,
            'quotations_detected': 0,
            'replies_sent': 0,
            'errors': 0,
            'start_time': datetime.now()
        }
    
    def generate_session_report(self, processed_emails: List[Dict]) -> None:
        """Generate comprehensive session report"""
        self._print_header("AI EMAIL AGENT - SESSION REPORT")
        
        # Session statistics
        self._print_session_stats()
        
        # Process each email
        for email_result in processed_emails:
            self._print_email_report(email_result)
        
        # Final summary
        self._print_final_summary(processed_emails)
    
    def _print_header(self, title: str) -> None:
        """Print formatted header"""
        width = 80
        print(f"\n{Fore.CYAN}{'=' * width}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{title.center(width)}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'=' * width}{Style.RESET_ALL}\n")
    
    def _print_session_stats(self) -> None:
        """Print session statistics"""
        print(f"{Fore.YELLOW}[SESSION STATISTICS]{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Emails Processed: {Fore.GREEN}{self.session_stats['emails_processed']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Quotations Detected: {Fore.GREEN}{self.session_stats['quotations_detected']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Replies Sent: {Fore.GREEN}{self.session_stats['replies_sent']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Errors: {Fore.RED}{self.session_stats['errors']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Session Duration: {Fore.BLUE}{self._get_session_duration()}{Style.RESET_ALL}")
        print()
    
    def _print_email_report(self, email_result: Dict) -> None:
        """Print detailed report for single email"""
        email_data = email_result.get('email_data', {})
        classification = email_result.get('classification', {})
        analysis = email_result.get('analysis', {})
        details = email_result.get('details', {})
        reply = email_result.get('reply', {})
        
        # Email header
        self._print_email_header(email_data, classification)
        
        # Get classification info
        primary_type = classification.get('primary_classification', 'unknown')
        confidence = classification.get('confidence', 0)
        is_processable = classification.get('is_processable', False)
        
        # Display classification results
        if primary_type != 'unknown':
            print(f"\n{Fore.GREEN}[EMAIL CLASSIFICATION]{Style.RESET_ALL}")
            print(f"{Fore.WHITE}- Type: {Fore.CYAN}{primary_type.upper()}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}- Confidence: {Fore.YELLOW}{confidence:.1f}%{Style.RESET_ALL}")
            print(f"{Fore.WHITE}- Processable: {Fore.GREEN}YES{Style.RESET_ALL}" if is_processable else f"{Fore.WHITE}- Processable: {Fore.RED}NO{Style.RESET_ALL}")
            
            # Show type-specific details if available
            if details:
                print(f"{Fore.WHITE}- Priority: {Fore.BLUE}{details.get('processing_priority', 'normal').upper()}{Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Urgency: {Fore.BLUE}{details.get('urgency_level', 'low').upper()}{Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Response Required: {Fore.GREEN}YES{Style.RESET_ALL}" if details.get('response_required') else f"{Fore.WHITE}- Response Required: {Fore.RED}NO{Style.RESET_ALL}")
                
                # Show suggested actions
                actions = details.get('suggested_actions', [])
                if actions:
                    print(f"\n{Fore.YELLOW}[SUGGESTED ACTIONS]{Style.RESET_ALL}")
                    for i, action in enumerate(actions[:3], 1):
                        print(f"  {Fore.CYAN}{i}. {action}{Style.RESET_ALL}")
            
            # Show type-specific analysis if available
            if analysis:
                self._print_type_specific_analysis(primary_type, analysis)
            
            # Show reply status if reply was generated
            if reply:
                self._print_reply_status(reply)
        else:
            print(f"\n{Fore.YELLOW}[EMAIL NOT CLASSIFIED]{Style.RESET_ALL}")
            print(f"{Fore.WHITE}This email could not be classified into any specific category.")
            print(f"{Fore.WHITE}Manual review may be required.")
        
        # Separator
        print(f"{Fore.WHITE}{'-' * 80}{Style.RESET_ALL}\n")
    
    def _print_email_header(self, email_data: Dict, classification: Dict) -> None:
        """Print email header information"""
        subject = email_data.get('subject', 'No Subject')
        sender = email_data.get('sender', 'Unknown Sender')
        date = email_data.get('date', 'Unknown Date')
        
        print(f"{Fore.MAGENTA}[EMAIL DETAILS]{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Subject: {Fore.CYAN}{subject}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}From: {Fore.CYAN}{sender}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Date: {Fore.CYAN}{date}{Style.RESET_ALL}")
    
    def _print_type_specific_analysis(self, email_type: str, analysis: Dict) -> None:
        """Print analysis based on email type"""
        print(f"\n{Fore.BLUE}[AI ANALYSIS]{Style.RESET_ALL}")
        
        # Common AI analysis info
        if isinstance(analysis, dict):
            # Summary (if available)
            summary = analysis.get('summary', '')
            if summary:
                print(f"{Fore.WHITE}- Summary: {Fore.WHITE}{summary}{Style.RESET_ALL}")
            
            # Type-specific analysis
            if email_type == 'enquiry':
                topics = analysis.get('topics', [])
                questions = analysis.get('questions', [])
                interest_level = analysis.get('interest_level', 'unknown')
                
                if topics:
                    print(f"{Fore.WHITE}- Topics of Interest: {Fore.CYAN}{', '.join(topics[:3])}{Style.RESET_ALL}")
                if questions:
                    print(f"{Fore.WHITE}- Questions Asked: {Fore.YELLOW}{len(questions)} question(s){Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Interest Level: {Fore.BLUE}{interest_level.upper()}{Style.RESET_ALL}")
            
            elif email_type == 'meeting':
                meeting_purpose = analysis.get('meeting_purpose', '')
                proposed_times = analysis.get('proposed_times', [])
                meeting_type = analysis.get('meeting_type', 'general')
                
                if meeting_purpose:
                    print(f"{Fore.WHITE}- Meeting Purpose: {Fore.CYAN}{meeting_purpose}{Style.RESET_ALL}")
                if proposed_times:
                    print(f"{Fore.WHITE}- Proposed Times: {Fore.YELLOW}{len(proposed_times)} time(s) mentioned{Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Meeting Type: {Fore.BLUE}{meeting_type.upper()}{Style.RESET_ALL}")
            
            elif email_type == 'support':
                issue_description = analysis.get('issue_description', '')
                category = analysis.get('category', 'general')
                urgency = analysis.get('urgency_level', 'low')
                
                if issue_description:
                    print(f"{Fore.WHITE}- Issue: {Fore.CYAN}{issue_description[:100]}{Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Category: {Fore.BLUE}{category.upper()}{Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Support Urgency: {Fore.BLUE}{urgency.upper()}{Style.RESET_ALL}")
            
            elif email_type == 'complaint':
                complaint_category = analysis.get('complaint_category', '')
                severity = analysis.get('severity', 'low')
                
                if complaint_category:
                    print(f"{Fore.WHITE}- Complaint Category: {Fore.CYAN}{complaint_category.upper()}{Style.RESET_ALL}")
                print(f"{Fore.WHITE}- Severity: {Fore.RED}{severity.upper()}{Style.RESET_ALL}")
            
            elif email_type == 'quotation':
                # Legacy quotation analysis
                requirements = analysis.get('requirements', [])
                deadlines = analysis.get('deadlines', [])
                estimated_value = analysis.get('estimated_value', 'unknown')
                
                if requirements:
                    print(f"{Fore.WHITE}- Requirements: {Fore.YELLOW}{len(requirements)} requirement(s) identified{Style.RESET_ALL}")
                if deadlines:
                    print(f"{Fore.WHITE}- Deadlines: {Fore.RED}{len(deadlines)} deadline(s) mentioned{Style.RESET_ALL}")
                if estimated_value != 'unknown':
                    print(f"{Fore.WHITE}- Estimated Value: {Fore.GREEN}{estimated_value}{Style.RESET_ALL}")
        
        # Key insights if available
        insights = analysis.get('key_insights', [])
        if insights:
            print(f"\n{Fore.WHITE}- Key Insights:{Style.RESET_ALL}")
            for i, insight in enumerate(insights[:3], 1):
                print(f"  {Fore.CYAN}{i}. {insight}{Style.RESET_ALL}")
    
    def _print_quotation_analysis(self, email_data: Dict, analysis: Dict) -> None:
        """Print detailed quotation analysis"""
        print(f"\n{Fore.YELLOW}🔍 AI ANALYSIS{Style.RESET_ALL}")
        
        # Summary
        summary = analysis.get('summary', 'No summary available')
        print(f"{Fore.WHITE}Summary: {Fore.WHITE}{summary}{Style.RESET_ALL}")
        
        # Key insights
        insights = analysis.get('key_insights', [])
        if insights:
            print(f"{Fore.WHITE}Key Insights:{Style.RESET_ALL}")
            for i, insight in enumerate(insights[:5], 1):  # Show top 5
                print(f"  {Fore.BLUE}{i}. {insight}{Style.RESET_ALL}")
        
        # Risk assessment
        risks = analysis.get('risk_assessment', {})
        if risks:
            print(f"\n{Fore.WHITE}Risk Assessment:{Style.RESET_ALL}")
            risk_colors = {
                'high': Fore.RED,
                'medium': Fore.YELLOW,
                'low': Fore.GREEN
            }
            
            for risk_type, risk_level in risks.items():
                if risk_type != 'overall_risk':
                    color = risk_colors.get(risk_level.lower(), Fore.WHITE)
                    print(f"  • {risk_type.replace('_', ' ').title()}: {color}{risk_level.upper()}{Style.RESET_ALL}")
            
            overall_risk = risks.get('overall_risk', 'unknown')
            overall_color = risk_colors.get(overall_risk.lower(), Fore.WHITE)
            print(f"  {Fore.WHITE}Overall Risk: {overall_color}{overall_risk.upper()}{Style.RESET_ALL}")
        
        # Business impact
        business_impact = analysis.get('business_impact', '')
        if business_impact:
            print(f"\n{Fore.WHITE}Business Impact: {Fore.WHITE}{business_impact}{Style.RESET_ALL}")
    
    def _print_action_items(self, analysis: Dict) -> None:
        """Print action items"""
        action_items = analysis.get('action_items', [])
        if action_items:
            print(f"\n{Fore.CYAN}[IMMEDIATE ACTION ITEMS]{Style.RESET_ALL}")
            for i, action in enumerate(action_items[:5], 1):  # Show top 5
                print(f"  {Fore.YELLOW}{i}. {action}{Style.RESET_ALL}")
    
    def _print_recommendations(self, analysis: Dict) -> None:
        """Print recommendations"""
        recommendations = analysis.get('recommendations', [])
        if recommendations:
            print(f"\n{Fore.MAGENTA}[RECOMMENDATIONS]{Style.RESET_ALL}")
            for i, rec in enumerate(recommendations[:5], 1):  # Show top 5
                print(f"  {Fore.CYAN}{i}. {rec}{Style.RESET_ALL}")
    
    def _print_reply_status(self, reply: Dict) -> None:
        """Print reply generation status"""
        print(f"\n{Fore.GREEN}[REPLY STATUS]{Style.RESET_ALL}")
        
        template_used = reply.get('template_used', 'unknown')
        to_email = reply.get('to_email', 'unknown')
        subject = reply.get('subject', 'unknown')
        
        print(f"{Fore.WHITE}- Template: {Fore.GREEN}{template_used.upper()}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- To: {Fore.CYAN}{to_email}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Subject: {Fore.CYAN}{subject[:50]}{'...' if len(subject) > 50 else ''}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Status: {Fore.GREEN}READY TO SEND{Style.RESET_ALL}")
        
        if reply.get('urgency_adjusted'):
            print(f"{Fore.YELLOW}![WARNING] Urgency level adjusted for priority handling{Style.RESET_ALL}")
    
    def _print_final_summary(self, processed_emails: List[Dict]) -> None:
        """Print final session summary"""
        self._print_header("SESSION SUMMARY")
        
        total_emails = len(processed_emails)
        
        # Count email types
        email_type_counts = {
            'quotation': 0,
            'enquiry': 0,
            'meeting': 0,
            'support': 0,
            'complaint': 0,
            'unknown': 0
        }
        
        for email in processed_emails:
            email_type = email.get('classification', {}).get('primary_classification', 'unknown')
            email_type_counts[email_type] = email_type_counts.get(email_type, 0) + 1
        
        processed_replies = sum(1 for email in processed_emails if email.get('reply'))
        
        print(f"{Fore.WHITE}Total emails checked: {Fore.CYAN}{total_emails}{Style.RESET_ALL}")
        print(f"\n{Fore.YELLOW}[EMAIL TYPE BREAKDOWN]{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Quotations: {Fore.GREEN}{email_type_counts['quotation']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Enquiries: {Fore.BLUE}{email_type_counts['enquiry']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Meetings: {Fore.MAGENTA}{email_type_counts['meeting']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Support: {Fore.CYAN}{email_type_counts['support']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Complaints: {Fore.RED}{email_type_counts['complaint']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Unknown: {Fore.WHITE}{email_type_counts['unknown']}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Replies sent: {Fore.GREEN}{processed_replies}{Style.RESET_ALL}")
        
        # Calculate success metrics
        processable_emails = total_emails - email_type_counts['unknown']
        if processable_emails > 0:
            reply_rate = (processed_replies / processable_emails) * 100
            print(f"{Fore.WHITE}- Reply success rate: {Fore.GREEN}{reply_rate:.1f}%{Style.RESET_ALL}")
        
        print(f"\n{Fore.CYAN}[NEXT STEPS RECOMMENDED]{Style.RESET_ALL}")
        step_num = 1
        if email_type_counts['quotation'] > 0:
            print(f"{Fore.WHITE}{step_num}. Review {email_type_counts['quotation']} quotation request(s) manually{Style.RESET_ALL}")
            step_num += 1
        if email_type_counts['enquiry'] > 0:
            print(f"{Fore.WHITE}{step_num}. Follow up on {email_type_counts['enquiry']} enquiry email(s){Style.RESET_ALL}")
            step_num += 1
        if email_type_counts['meeting'] > 0:
            print(f"{Fore.WHITE}{step_num}. Schedule {email_type_counts['meeting']} meeting request(s){Style.RESET_ALL}")
            step_num += 1
        if email_type_counts['support'] > 0:
            print(f"{Fore.WHITE}{step_num}. Address {email_type_counts['support']} support request(s){Style.RESET_ALL}")
            step_num += 1
        if email_type_counts['complaint'] > 0:
            print(f"{Fore.WHITE}{step_num}. Escalate {email_type_counts['complaint']} complaint(s){Style.RESET_ALL}")
            step_num += 1
        if email_type_counts['unknown'] > 0:
            print(f"{Fore.WHITE}{step_num}. Manually review {email_type_counts['unknown']} unclassified email(s){Style.RESET_ALL}")
            step_num += 1
        print(f"{Fore.WHITE}{step_num}. Monitor email responses for feedback{Style.RESET_ALL}")
        step_num += 1
        print(f"{Fore.WHITE}{step_num}. Adjust classification thresholds if needed{Style.RESET_ALL}")
    
    def _get_session_duration(self) -> str:
        """Calculate session duration"""
        duration = datetime.now() - self.session_stats['start_time']
        hours, remainder = divmod(int(duration.total_seconds()), 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    
    def print_system_status(self) -> None:
        """Print current system status"""
        self._print_header("SYSTEM STATUS")
        
        print(f"{Fore.GREEN}[OK] Email connector: Ready{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[OK] Email classifier: Ready{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[OK] AI analyzer: {'Available' if hasattr(self, '_check_openai_availability') else 'Rule-based'}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[OK] Reply generator: Ready{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[OK] Console reporter: Ready{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}[EMAIL CLASSIFICATION TYPES]{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Quotations: {Fore.GREEN}Price requests, RFQs, proposals{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Enquiries: {Fore.BLUE}General questions, information requests{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Meetings: {Fore.MAGENTA}Meeting requests, appointments{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Support: {Fore.CYAN}Technical issues, help requests{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Complaints: {Fore.RED}Service complaints, feedback{Style.RESET_ALL}")
        
        print(f"\n{Fore.YELLOW}[CONFIGURATION]{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Check interval: {Fore.CYAN}30 minutes{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Auto-reply: {Fore.GREEN}Enabled{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- Company: {Fore.CYAN}Configurable{Style.RESET_ALL}")
        print(f"{Fore.WHITE}- AI responses: {Fore.GREEN}Type-specific templates{Style.RESET_ALL}")
    
    def print_progress(self, current: int, total: int, task: str = "Processing") -> None:
        """Print progress indicator"""
        percentage = (current / total) * 100 if total > 0 else 0
        bar_length = 30
        filled_length = int(bar_length * current // total)
        
        bar = '█' * filled_length + '-' * (bar_length - filled_length)
        print(f'\r{Fore.CYAN}{task}: |{bar}| {percentage:.1f}% Complete{Style.RESET_ALL}', end='', flush=True)
        
        if current == total:
            print()  # New line when complete
    
    def log_error(self, error: str, context: str = "") -> None:
        """Log error with formatting"""
        self.session_stats['errors'] += 1
        self.logger.error(f"Error in {context}: {error}")
        print(f"{Fore.RED}❌ ERROR: {error}{Style.RESET_ALL}")
        if context:
            print(f"{Fore.RED}Context: {context}{Style.RESET_ALL}")
    
    def export_report(self, processed_emails: List[Dict], filename: Optional[str] = None) -> str:
        """Export detailed report to JSON file"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"email_agent_report_{timestamp}.json"
        
        try:
            # Ensure reports directory exists
            os.makedirs("reports", exist_ok=True)
            filepath = os.path.join("reports", filename)
            
            # Clean up data for JSON serialization
            cleaned_emails = []
            for email_data in processed_emails:
                cleaned_email = self._clean_for_json(email_data)
                cleaned_emails.append(cleaned_email)
            
            # Prepare export data
            export_data = {
                'session_info': {
                    'timestamp': datetime.now().isoformat(),
                    'total_emails': len(processed_emails),
                    'quotations_detected': sum(1 for e in processed_emails if e.get('detection', {}).get('is_quotation', False)),
                    'replies_generated': sum(1 for e in processed_emails if e.get('reply')),
                    'errors': self.session_stats['errors']
                },
                'emails': cleaned_emails
            }
            
            # Write to file
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            print(f"{Fore.GREEN}📁 Report exported to: {filepath}{Style.RESET_ALL}")
            return filepath
            
        except Exception as e:
            self.log_error(f"Failed to export report: {e}")
            return ""
    
    def _clean_for_json(self, data):
        """Recursively clean data structure for JSON serialization"""
        if isinstance(data, dict):
            cleaned = {}
            for key, value in data.items():
                if key == 'raw_message':
                    # Skip non-serializable email message objects
                    cleaned[key] = "[Email Message Object - Not Serialized]"
                elif hasattr(value, '__dict__') or str(type(value)).startswith("<class 'email"):
                    # Skip objects that can't be serialized
                    cleaned[key] = f"[{type(value).__name__} Object - Not Serialized]"
                elif isinstance(value, (list, dict)):
                    cleaned[key] = self._clean_for_json(value)
                else:
                    cleaned[key] = value
            return cleaned
        elif isinstance(data, list):
            return [self._clean_for_json(item) for item in data]
        else:
            return data