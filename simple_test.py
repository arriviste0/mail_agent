#!/usr/bin/env python3
"""
Simple test script for AI Email Agent
"""
import sys
import os

def test_imports():
    """Test basic imports"""
    print("Testing imports...")
    
    try:
        from config import Config
        print("Config module: OK")
    except Exception as e:
        print(f"Config module: FAILED - {e}")
        return False
    
    try:
        from email_connector import EmailConnector
        print("Email connector: OK")
    except Exception as e:
        print(f"Email connector: FAILED - {e}")
        return False
    
    try:
        from quotation_detector import QuotationDetector
        print("Quotation detector: OK")
    except Exception as e:
        print(f"Quotation detector: FAILED - {e}")
        return False
    
    try:
        from ai_analyzer import AIAnalyzer
        print("AI analyzer: OK")
    except Exception as e:
        print(f"AI analyzer: FAILED - {e}")
        return False
    
    try:
        from reply_generator import ReplyGenerator
        print("Reply generator: OK")
    except Exception as e:
        print(f"Reply generator: FAILED - {e}")
        return False
    
    try:
        from console_reporter import ConsoleReporter
        print("Console reporter: OK")
    except Exception as e:
        print(f"Console reporter: FAILED - {e}")
        return False
    
    return True

def test_configuration():
    """Test configuration"""
    print("\nTesting configuration...")
    
    try:
        from config import Config
        errors = Config.validate_config()
        if errors:
            print("Configuration warnings:")
            for error in errors:
                print(f"  - {error}")
        else:
            print("Configuration: OK")
        return True
    except Exception as e:
        print(f"Configuration test failed: {e}")
        return False

def test_basic_functionality():
    """Test basic functionality"""
    print("\nTesting basic functionality...")
    
    try:
        # Test quotation detection
        from quotation_detector import QuotationDetector
        detector = QuotationDetector()
        
        test_email = {
            'subject': 'Request for Quotation - Office Supplies',
            'body': 'Please provide quotation for office supplies including paper, pens, and folders.',
            'sender': 'john.doe@company.com',
            'sender_email': 'john.doe@company.com'
        }
        
        is_quotation, confidence = detector.is_quotation_email(test_email)
        print(f"Quotation detection: {'YES' if is_quotation else 'NO'} (confidence: {confidence:.2f})")
        
        # Test AI analyzer initialization
        from ai_analyzer import AIAnalyzer
        analyzer = AIAnalyzer()
        print(f"AI analyzer initialized - OpenAI available: {analyzer.openai_available}, Gemini available: {analyzer.gemini_available}")
        
        # Test reply generator
        from reply_generator import ReplyGenerator
        generator = ReplyGenerator()
        print("Reply generator: OK")
        
        return True
        
    except Exception as e:
        print(f"Basic functionality test failed: {e}")
        return False

def main():
    """Main test function"""
    print("AI EMAIL AGENT - BASIC TEST")
    print("=" * 40)
    
    # Test imports
    if not test_imports():
        print("\nFAILED: Import test failed")
        sys.exit(1)
    
    # Test configuration
    if not test_configuration():
        print("\nWARNING: Configuration issues found")
    
    # Test basic functionality
    if not test_basic_functionality():
        print("\nFAILED: Basic functionality test failed")
        sys.exit(1)
    
    print("\nSUCCESS: All basic tests passed!")
    print("The AI Email Agent is ready for configuration and use.")
    print("\nNext steps:")
    print("1. Copy .env.example to .env")
    print("2. Edit .env with your email credentials")
    print("3. Run: python main.py")

if __name__ == "__main__":
    main()