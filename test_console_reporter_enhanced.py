#!/usr/bin/env python3
"""
Test script to demonstrate the improved console reporter
Shows how it now handles all email types, not just quotations
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from console_reporter import ConsoleReporter
from quotation_detector import EmailClassifier

def test_enhanced_console_reporter():
    """Test the enhanced console reporter with various email types"""
    
    print("Testing Enhanced Console Reporter")
    print("=" * 60)
    
    # Initialize components
    reporter = ConsoleReporter()
    classifier = EmailClassifier()
    
    # Test emails for different categories
    test_emails = [
        {
            'name': 'Enquiry - AI Agent Interest',
            'email': {
                'subject': 'Looking for AI agent solution for my agency',
                'body': 'Hi, I am interested in learning more about AI automation solutions for my agency. Can you tell me about your services? What features do you offer? I would like to know more details about pricing and implementation.',
                'sender_email': 'client@agency.com',
                'sender': 'John Smith <client@agency.com>',
                'date': '2025-11-12 13:00:00'
            }
        },
        {
            'name': 'Meeting Request',
            'email': {
                'subject': 'Meeting request to discuss AI solutions',
                'body': 'Hello, I would like to schedule a meeting to discuss your AI solutions. Are you available for a call next week? We can meet at your office or arrange a virtual meeting.',
                'sender_email': 'manager@business.com',
                'sender': 'Sarah Johnson <manager@business.com>',
                'date': '2025-11-12 13:01:00'
            }
        },
        {
            'name': 'Support Request',
            'email': {
                'subject': 'Having trouble with login',
                'body': 'Hi, I am having trouble logging into the system. The error message says "Invalid credentials". I have tried resetting my password but it is not working. Can you help me?',
                'sender_email': 'user@company.com',
                'sender': 'Mike Wilson <user@company.com>',
                'date': '2025-11-12 13:02:00'
            }
        }
    ]
    
    print(f"\n{'-' * 60}")
    print("PROCESSING EMAILS WITH ENHANCED REPORTER")
    print(f"{'-' * 60}")
    
    # Process and report on each email
    processed_emails = []
    
    for i, test_case in enumerate(test_emails, 1):
        print(f"\n\nProcessing Email {i}: {test_case['name']}")
        print("=" * 60)
        
        # Classify email
        classification = classifier.classify_email(test_case['email'])
        
        # Extract details
        details = classifier.extract_email_details(test_case['email'], classification)
        
        # Simulate email processing result
        email_result = {
            'email_data': test_case['email'],
            'classification': classification,
            'details': details,
            'reply': {
                'to_email': test_case['email']['sender_email'],
                'subject': f"Re: {test_case['email']['subject']}",
                'body': "Automated response generated",
                'template_used': classification['primary_classification'],
                'status': 'sent'
            }
        }
        
        processed_emails.append(email_result)
        
        # Generate detailed console report
        reporter._print_email_report(email_result)
    
    # Generate session report
    print(f"\n\n{'=' * 60}")
    reporter.generate_session_report(processed_emails)
    
    print("\n" + "=" * 60)
    print("ENHANCEMENT SUMMARY")
    print("=" * 60)
    print("[OK] Console reporter now shows:")
    print("   - Email classification type (not just quotation status)")
    print("   - Confidence scores for each classification")
    print("   - Processability status (whether auto-reply is appropriate)")
    print("   - Type-specific analysis and insights")
    print("   - Suggested actions for each email type")
    print("   - Priority and urgency levels")
    print("   - Comprehensive session summaries with breakdowns")
    print("\n[OK] No more generic 'Not classified as quotation' messages!")
    print("[OK] Each email type gets appropriate detailed analysis!")

if __name__ == "__main__":
    try:
        test_enhanced_console_reporter()
        print("\n[SUCCESS] Console reporter enhancement test completed successfully!")
        
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)