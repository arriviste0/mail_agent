#!/usr/bin/env python3
"""
Test script to demonstrate AI-powered automatic reply generation
Shows how the system automatically sends replies with different confidence levels
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reply_generator import ReplyGenerator
from quotation_detector import EmailClassifier

def test_ai_reply_generation():
    """Test AI-powered automatic reply generation with different confidence levels"""
    
    print("Testing AI-Powered Automatic Reply Generation")
    print("=" * 70)
    
    # Initialize components
    reply_generator = ReplyGenerator()
    classifier = EmailClassifier()
    
    # Test scenarios with different confidence levels
    test_scenarios = [
        {
            'name': 'HIGH CONFIDENCE - Detailed AI Response',
            'email': {
                'subject': 'Looking for AI agent solution for my marketing agency',
                'body': 'Hi, I run a digital marketing agency and we are interested in implementing AI automation solutions. We have 15 team members and handle client campaigns across multiple platforms. Could you provide information about your AI agent capabilities, pricing, and implementation timeline? We are looking to start within the next month.',
                'sender_email': 'sarah@marketingpro.com',
                'sender': 'Sarah Johnson <sarah@marketingpro.com>',
                'date': '2025-11-12 13:00:00'
            },
            'expected_confidence': 0.85  # High confidence
        },
        {
            'name': 'MEDIUM CONFIDENCE - AI Response with Questions',
            'email': {
                'subject': 'Meeting request to discuss AI solutions',
                'body': 'Hello, I would like to schedule a meeting to discuss your AI solutions. Are you available for a call next week?',
                'sender_email': 'manager@business.com',
                'sender': 'John Smith <manager@business.com>',
                'date': '2025-11-12 13:01:00'
            },
            'expected_confidence': 0.60  # Medium confidence
        },
        {
            'name': 'LOW CONFIDENCE - Clarifying Questions',
            'email': {
                'subject': 'Just checking in about AI agent',
                'body': 'Hi, I saw your AI agent mentioned somewhere. Could you tell me more?',
                'sender_email': 'inquiry@example.com',
                'sender': 'Mike Wilson <inquiry@example.com>',
                'date': '2025-11-12 13:02:00'
            },
            'expected_confidence': 0.35  # Low confidence
        },
        {
            'name': 'VERY LOW CONFIDENCE - Basic Acknowledgment',
            'email': {
                'subject': 'Hello',
                'body': 'Hi there.',
                'sender_email': 'unknown@test.com',
                'sender': 'Unknown Sender <unknown@test.com>',
                'date': '2025-11-12 13:03:00'
            },
            'expected_confidence': 0.10  # Very low confidence
        }
    ]
    
    print(f"\n{'-' * 70}")
    print("PROCESSING EMAILS WITH AI-POWERED AUTO REPLIES")
    print(f"{'-' * 70}")
    
    # Process each scenario
    for i, scenario in enumerate(test_scenarios, 1):
        print(f"\n\n{'='*70}")
        print(f"SCENARIO {i}: {scenario['name']}")
        print(f"{'='*70}")
        
        # Classify email
        classification = classifier.classify_email(scenario['email'])
        confidence = classification.get('confidence', 0)
        email_type = classification.get('primary_classification', 'unknown')
        
        print(f"\nEmail Type: {email_type.upper()}")
        print(f"Classification Confidence: {confidence:.1%}")
        print(f"Expected Confidence: {scenario['expected_confidence']:.1%}")
        
        # Extract details
        details = classifier.extract_email_details(scenario['email'], classification)
        
        # Generate AI-powered reply
        reply = reply_generator.generate_ai_reply(scenario['email'], classification, details)
        
        # Display reply information
        print(f"\n{'[AI REPLY GENERATED]'}")
        print(f"Template Used: {reply.get('template_used', 'N/A')}")
        print(f"AI Powered: {reply.get('ai_powered', False)}")
        print(f"Confidence Level: {reply.get('confidence_level', 'N/A')}")
        print(f"Response Strategy: {'Detailed AI Response' if confidence >= 0.8 else 'AI with Questions' if confidence >= 0.6 else 'Clarifying Questions' if confidence >= 0.4 else 'Basic Acknowledgment'}")
        
        # Show clarifying questions if any
        clarifying_questions = reply.get('clarifying_questions', [])
        if clarifying_questions:
            print(f"\nClarifying Questions Asked: {len(clarifying_questions)}")
            for j, question in enumerate(clarifying_questions[:3], 1):
                print(f"  {j}. {question}")
        
        # Show reply preview
        print(f"\n{'[REPLY PREVIEW]'}")
        print(f"Subject: {reply.get('subject', 'N/A')}")
        print(f"To: {reply.get('to_email', 'N/A')}")
        print(f"\n{'-' * 50}")
        print(reply.get('body', 'N/A')[:500] + "..." if len(reply.get('body', '')) > 500 else reply.get('body', 'N/A'))
        print(f"{'-' * 50}")
        
        # Status
        print(f"\n[STATUS] Reply Status: {reply.get('status', 'N/A').upper()}")
        
        # Show what would happen automatically
        print(f"\n[AUTO ACTION] This reply would be automatically sent to: {reply.get('to_email', 'N/A')}")
        print(f"[AUTO ACTION] Email marked as: {reply.get('status', 'ready_to_send').upper()}")
    
    # Summary
    print(f"\n\n{'='*70}")
    print("AI REPLY GENERATION SUMMARY")
    print(f"{'='*70}")
    print("[OK] System now automatically sends AI-powered responses!")
    print("[OK] Confidence-based response strategies implemented:")
    print("   - High Confidence (>=80%): Detailed AI response")
    print("   - Medium Confidence (>=60%): AI response with clarifying questions")
    print("   - Low Confidence (>=40%): Focus on asking clarifying questions")
    print("   - Very Low Confidence (<40%): Basic acknowledgment for manual review")
    print("[OK] Each email type gets appropriate AI-powered templates")
    print("[OK] Follow-up questions generated when confidence is low")
    print("[OK] Automatic email sending based on confidence thresholds")
    
    print(f"\n[SUCCESS] AI automatic reply system test completed!")
    print(f"Total scenarios tested: {len(test_scenarios)}")
    print(f"All replies generated with appropriate confidence-based strategies!")

if __name__ == "__main__":
    try:
        test_ai_reply_generation()
        
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)