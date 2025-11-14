#!/usr/bin/env python3
"""
Test specific medium confidence scenario to show clarifying questions
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reply_generator import ReplyGenerator
from quotation_detector import EmailClassifier

def test_medium_confidence_scenario():
    """Test specific medium confidence scenario"""
    
    print("Testing Medium Confidence Scenario - Follow-up Questions")
    print("=" * 70)
    
    # Initialize components
    reply_generator = ReplyGenerator()
    classifier = EmailClassifier()
    
    # Test scenario designed for medium confidence
    email_data = {
        'subject': 'Question about AI services',
        'body': 'Hi, I have some questions about your AI capabilities. Can you help me understand what you offer? Also, do you have implementation support?',
        'sender_email': 'potential@client.com',
        'sender': 'Potential Client <potential@client.com>',
        'date': '2025-11-12 13:00:00'
    }
    
    print("Processing email:")
    print(f"Subject: {email_data['subject']}")
    print(f"Body: {email_data['body'][:100]}...")
    
    # Classify email
    classification = classifier.classify_email(email_data)
    confidence = classification.get('confidence', 0)
    email_type = classification.get('primary_classification', 'unknown')
    
    print(f"\nClassification Results:")
    print(f"Email Type: {email_type.upper()}")
    print(f"Confidence: {confidence:.1%}")
    
    # Extract details
    details = classifier.extract_email_details(email_data, classification)
    
    # Generate AI-powered reply
    reply = reply_generator.generate_ai_reply(email_data, classification, details)
    
    # Display results
    print(f"\n{'='*50}")
    print("AI REPLY GENERATED")
    print(f"{'='*50}")
    print(f"Template Used: {reply.get('template_used', 'N/A')}")
    print(f"Confidence Level: {reply.get('confidence_level', 'N/A')}")
    print(f"Response Strategy: {'Detailed AI Response' if confidence >= 0.8 else 'AI with Questions' if confidence >= 0.6 else 'Clarifying Questions' if confidence >= 0.4 else 'Basic Acknowledgment'}")
    
    # Show clarifying questions if any
    clarifying_questions = reply.get('clarifying_questions', [])
    if clarifying_questions:
        print(f"\n[FOLLOW-UP QUESTIONS GENERATED]: {len(clarifying_questions)}")
        for i, question in enumerate(clarifying_questions, 1):
            print(f"  {i}. {question}")
    
    print(f"\n[REPLY PREVIEW]:")
    print(f"To: {reply.get('to_email', 'N/A')}")
    print(f"Subject: {reply.get('subject', 'N/A')}")
    print(f"Status: {reply.get('status', 'N/A').upper()}")
    
    print(f"\n[EMAIL BODY PREVIEW]:")
    body = reply.get('body', '')
    print(body[:400] + "..." if len(body) > 400 else body)
    
    print(f"\n{'='*50}")
    print("SUMMARY")
    print(f"{'='*50}")
    if clarifying_questions:
        print("✅ FOLLOW-UP QUESTIONS GENERATED SUCCESSFULLY!")
        print(f"   → {len(clarifying_questions)} intelligent questions asked")
        print("   → Email will be sent automatically")
        print("   → Customer will provide more details for better response")
    else:
        print("ℹ️  No clarifying questions needed (high confidence)")
        print(f"   → Direct AI response generated")
        print("   → Email will be sent automatically")

if __name__ == "__main__":
    test_medium_confidence_scenario()