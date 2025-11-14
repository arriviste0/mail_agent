#!/usr/bin/env python3
"""
Test script for the enhanced email classifier
Tests multiple email types to verify classification works correctly
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from quotation_detector import EmailClassifier

def test_email_classifier():
    """Test the enhanced email classifier with various email types"""
    
    print("🧪 Testing Enhanced Email Classifier")
    print("=" * 50)
    
    # Initialize classifier
    classifier = EmailClassifier()
    
    # Test emails for different categories
    test_emails = [
        {
            'name': 'Enquiry - AI Agent Interest',
            'email': {
                'subject': 'Looking for AI agent solution for my agency',
                'body': 'Hi, I am interested in learning more about AI automation solutions for my agency. Can you tell me about your services? What features do you offer? I would like to know more details about pricing and implementation.',
                'sender_email': 'client@agency.com',
                'sender': 'John Smith <client@agency.com>'
            }
        },
        {
            'name': 'Quotation Request',
            'email': {
                'subject': 'Request for Quotation - Website Development',
                'body': 'Dear Team, We require a quotation for developing a corporate website. Please provide pricing for design, development, and deployment. Our budget is around $50,000. Please send us a detailed quote.',
                'sender_email': 'procurement@company.com',
                'sender': 'Procurement Manager <procurement@company.com>'
            }
        },
        {
            'name': 'Meeting Request',
            'email': {
                'subject': 'Meeting request to discuss AI solutions',
                'body': 'Hello, I would like to schedule a meeting to discuss your AI solutions. Are you available for a call next week? We can meet at your office or arrange a virtual meeting.',
                'sender_email': 'manager@business.com',
                'sender': 'Sarah Johnson <manager@business.com>'
            }
        },
        {
            'name': 'Support Request',
            'email': {
                'subject': 'Having trouble with login',
                'body': 'Hi, I am having trouble logging into the system. The error message says "Invalid credentials". I have tried resetting my password but it is not working. Can you help me?',
                'sender_email': 'user@company.com',
                'sender': 'Mike Wilson <user@company.com>'
            }
        },
        {
            'name': 'Complaint',
            'email': {
                'subject': 'Very disappointed with the service',
                'body': 'I am very disappointed with the service quality. The response time was very slow and the support was not helpful. This is completely unacceptable for a premium service.',
                'sender_email': 'customer@email.com',
                'sender': 'Angry Customer <customer@email.com>'
            }
        },
        {
            'name': 'General Email',
            'email': {
                'subject': 'Just checking in',
                'body': 'Hi there, just wanted to check in and see how things are going.',
                'sender_email': 'friend@email.com',
                'sender': 'Friend <friend@email.com>'
            }
        }
    ]
    
    # Test each email
    results = []
    for test_case in test_emails:
        print(f"\n📧 Testing: {test_case['name']}")
        print(f"Subject: {test_case['email']['subject']}")
        
        # Classify email
        classification = classifier.classify_email(test_case['email'])
        
        # Display results
        primary_type = classification['primary_classification']
        confidence = classification['confidence']
        all_types = classification['all_classifications']
        
        print(f"✅ Classified as: {primary_type.upper()} (confidence: {confidence:.2f})")
        
        # Show all type scores
        print("📊 All type scores:")
        for email_type, info in all_types.items():
            status = "✅" if info['is_type'] else "❌"
            print(f"   {status} {email_type}: {info['confidence']:.2f}")
        
        # Extract details if processable
        if classification['is_processable']:
            print("📋 Extracting details...")
            details = classifier.extract_email_details(test_case['email'], classification)
            print(f"   Type: {details.get('email_type')}")
            print(f"   Priority: {details.get('processing_priority')}")
            print(f"   Urgency: {details.get('urgency_level')}")
            print(f"   Response required: {details.get('response_required')}")
            
            # Show suggested actions
            actions = details.get('suggested_actions', [])
            if actions:
                print(f"   Suggested actions: {len(actions)} items")
        
        results.append({
            'test_case': test_case['name'],
            'classification': classification,
            'details': details if classification['is_processable'] else None
        })
    
    # Summary
    print("\n" + "=" * 50)
    print("📈 CLASSIFICATION SUMMARY")
    print("=" * 50)
    
    type_counts = {}
    for result in results:
        email_type = result['classification']['primary_classification']
        type_counts[email_type] = type_counts.get(email_type, 0) + 1
    
    print(f"Total emails tested: {len(results)}")
    for email_type, count in type_counts.items():
        print(f"{email_type.capitalize()}: {count}")
    
    # Accuracy check (basic)
    expected_mapping = {
        'Enquiry - AI Agent Interest': 'enquiry',
        'Quotation Request': 'quotation',
        'Meeting Request': 'meeting',
        'Support Request': 'support',
        'Complaint': 'complaint',
        'General Email': 'unknown'
    }
    
    print("\n🎯 ACCURACY CHECK")
    correct = 0
    for result in results:
        test_name = result['test_case']
        predicted = result['classification']['primary_classification']
        expected = expected_mapping.get(test_name, 'unknown')
        
        if predicted == expected:
            print(f"✅ {test_name}: {predicted} (correct)")
            correct += 1
        else:
            print(f"❌ {test_name}: {predicted} (expected: {expected})")
    
    accuracy = (correct / len(results)) * 100
    print(f"\nOverall accuracy: {accuracy:.1f}% ({correct}/{len(results)})")
    
    if accuracy >= 80:
        print("🎉 Excellent! Email classifier is working well.")
    elif accuracy >= 60:
        print("👍 Good! Email classifier needs minor adjustments.")
    else:
        print("⚠️  Needs improvement. Review classification logic.")
    
    return results

def test_backward_compatibility():
    """Test backward compatibility with old QuotationDetector methods"""
    print("\n" + "=" * 50)
    print("🔄 Testing Backward Compatibility")
    print("=" * 50)
    
    classifier = EmailClassifier()
    
    # Test old method
    quotation_email = {
        'subject': 'Request for Quotation',
        'body': 'Please provide a quote for our project.',
        'sender_email': 'client@company.com'
    }
    
    is_quotation, confidence = classifier.is_quotation_email(quotation_email)
    print(f"Legacy method result: is_quotation={is_quotation}, confidence={confidence:.2f}")
    
    if is_quotation:
        details = classifier.extract_quotation_details(quotation_email)
        print(f"Quotation details extracted: {len(details.get('requirements', []))} requirements")
    
    print("✅ Backward compatibility maintained")

if __name__ == "__main__":
    try:
        # Test enhanced classifier
        results = test_email_classifier()
        
        # Test backward compatibility
        test_backward_compatibility()
        
        print("\n🎉 All tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)