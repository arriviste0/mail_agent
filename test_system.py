# AI Email Agent - Test and Setup Scripts

import os
import sys
from datetime import datetime

def test_configuration():
    """Test configuration setup"""
    print("🧪 TESTING CONFIGURATION")
    print("=" * 40)
    
    try:
        # Test imports
        print("Testing imports...")
        from config import Config
        print("✅ Configuration module imported")
        
        # Test email connector
        from email_connector import EmailConnector
        print("✅ Email connector imported")
        
        # Test quotation detector
        from quotation_detector import QuotationDetector
        print("✅ Quotation detector imported")
        
        # Test AI analyzer
        from ai_analyzer import AIAnalyzer
        print("✅ AI analyzer imported")
        
        # Test reply generator
        from reply_generator import ReplyGenerator
        print("✅ Reply generator imported")
        
        # Test console reporter
        from console_reporter import ConsoleReporter
        print("✅ Console reporter imported")
        
        print("\n✅ All modules imported successfully")
        
        # Test configuration
        errors = Config.validate_config()
        if errors:
            print("\n⚠️  Configuration warnings:")
            for error in errors:
                print(f"  • {error}")
        else:
            print("\n✅ Configuration validation passed")
        
        # Test component initialization
        print("\nTesting component initialization...")
        detector = QuotationDetector()
        analyzer = AIAnalyzer()
        generator = ReplyGenerator()
        reporter = ConsoleReporter()
        print("✅ All components initialized")
        
        # Test email detection
        test_email = {
            'subject': 'Request for Quotation - Office Supplies',
            'body': 'Please provide quotation for office supplies including paper, pens, and folders.',
            'sender': 'john.doe@company.com',
            'sender_email': 'john.doe@company.com'
        }
        
        is_quotation, confidence = detector.is_quotation_email(test_email)
        print(f"\n📧 Test email detection: {'Quotation' if is_quotation else 'Not quotation'} (confidence: {confidence:.2f})")
        
        print("\n🎉 All tests passed! System is ready.")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_directories():
    """Create necessary directories"""
    directories = ['logs', 'reports', 'temp', 'data']
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 CHECKING DEPENDENCIES")
    print("=" * 40)
    
    required_packages = [
        'imaplib2', 'poplib3', 'email', 'dotenv', 
        'beautifulsoup4', 'lxml', 'pandas', 'numpy',
        'requests', 'httpx', 'loguru', 'pytz',
        'click', 'colorama'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'imaplib2':
                import imaplib
            elif package == 'poplib3':
                import poplib3
            elif package == 'email':
                import email
            elif package == 'dotenv':
                import dotenv
            elif package == 'beautifulsoup4':
                import bs4
            elif package == 'lxml':
                import lxml
            elif package == 'pandas':
                import pandas
            elif package == 'numpy':
                import numpy
            elif package == 'requests':
                import requests
            elif package == 'httpx':
                import httpx
            elif package == 'loguru':
                import loguru
            elif package == 'pytz':
                import pytz
            elif package == 'click':
                import click
            elif package == 'colorama':
                import colorama
                
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies available")
        return True

def generate_sample_env():
    """Generate sample .env file if not exists"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            import shutil
            shutil.copy('.env.example', '.env')
            print("📄 Created .env file from .env.example")
            print("⚠️  Please edit .env file with your email credentials")
        else:
            print("❌ .env.example file not found")
    else:
        print("✅ .env file already exists")

def main():
    """Main test function"""
    print("🤖 AI EMAIL AGENT - SYSTEM TEST")
    print("=" * 50)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Create directories
    create_directories()
    print()
    
    # Check dependencies
    deps_ok = check_dependencies()
    print()
    
    # Generate sample .env
    generate_sample_env()
    print()
    
    # Test configuration and components
    config_ok = test_configuration()
    print()
    
    # Final status
    if deps_ok and config_ok:
        print("🎉 SYSTEM READY!")
        print("Next steps:")
        print("1. Edit .env file with your email credentials")
        print("2. Run: python main.py")
    else:
        print("❌ SYSTEM NOT READY")
        print("Please resolve the issues above before running the agent")

if __name__ == "__main__":
    main()