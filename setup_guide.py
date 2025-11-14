"""
AI Email Agent Setup and Installation Guide
"""
import os
import sys
import subprocess
from pathlib import Path

def setup_guide():
    """Complete setup guide for AI Email Agent"""
    print("""
🤖 AI EMAIL AGENT - SETUP GUIDE
================================

This AI agent automatically processes quotation emails, generates AI-powered analysis,
and sends professional temporary replies.

📋 REQUIREMENTS:
- Python 3.7 or higher
- Internet connection
- Gmail email account with IMAP/POP3 access

📁 FILES CREATED:
""")
    
    files_created = [
        'README.md - Complete documentation',
        'requirements.txt - Python dependencies',
        '.env.example - Environment configuration template',
        'config.py - Configuration management',
        'email_connector.py - IMAP/POP3 email connectivity',
        'quotation_detector.py - Email classification and analysis',
        'ai_analyzer.py - AI-powered content analysis',
        'reply_generator.py - Automated reply generation',
        'console_reporter.py - Console reporting and visualization',
        'main.py - Main orchestrator and application entry point',
        'test_system.py - System testing and validation',
        'start.py - Quick start script',
        'setup_guide.py - This setup guide'
    ]
    
    for i, file_desc in enumerate(files_created, 1):
        print(f"{i:2d}. {file_desc}")
    
    print(f"""
⚡ QUICK START:
1. Edit .env file with your email credentials:
   - EMAIL_ADDRESS=your_gmail_email@gmail.com
   - EMAIL_PASSWORD=your_app_specific_password
   
2. Install dependencies:
   pip install -r requirements.txt

3. Run system test:
   python test_system.py

4. Start the agent:
   python main.py

🔧 CONFIGURATION:
Edit .env file to customize:
- Email server settings (IMAP/POP3)
- Check frequency (default: 30 minutes)
- Company information for replies
- Specific sender filtering
- Auto-reply settings

🧪 TESTING:
Run the test suite to verify everything works:
python test_system.py

📊 FEATURES:
✅ Automatic email retrieval via IMAP/POP3
✅ Intelligent quotation detection
✅ AI-powered content analysis (OpenAI or rule-based)
✅ Professional automated replies
✅ Detailed console reports
✅ Session logging and export
✅ Configurable settings
✅ Error handling and recovery

🎯 USAGE:
The agent will:
1. Check for new emails every 30 minutes
2. Identify quotation requests automatically
3. Generate AI analysis and recommendations
4. Send temporary professional replies
5. Provide detailed console reports

📞 SUPPORT:
Check logs in the 'logs/' directory for detailed information.
Review console output for processing status and any issues.

🚀 ADVANCED USAGE:
- Enable OpenAI for enhanced AI analysis (add OPENAI_API_KEY to .env)
- Configure specific sender filtering
- Customize reply templates
- Adjust detection sensitivity
- Export reports for analysis

Happy automating! 🤖✨
""")

def installation_check():
    """Check if everything is ready for installation"""
    print("🔍 INSTALLATION CHECK")
    print("=" * 30)
    
    # Check Python version
    if sys.version_info >= (3, 7):
        print(f"✅ Python version: {sys.version.split()[0]}")
    else:
        print(f"❌ Python version too old: {sys.version}")
        return False
    
    # Check if all files exist
    required_files = [
        'requirements.txt', '.env.example', 'config.py', 'email_connector.py',
        'quotation_detector.py', 'ai_analyzer.py', 'reply_generator.py',
        'console_reporter.py', 'main.py'
    ]
    
    all_files_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            all_files_exist = False
    
    if all_files_exist:
        print("\n✅ All required files present")
    else:
        print("\n❌ Some files missing - incomplete installation")
    
    return all_files_exist

def main():
    """Main setup function"""
    print("🤖 AI EMAIL AGENT - COMPLETE IMPLEMENTATION")
    print("=" * 50)
    
    # Show setup guide
    setup_guide()
    
    # Check installation
    if installation_check():
        print("\n🎉 INSTALLATION COMPLETE!")
        print("Ready to configure and run your AI email agent.")
    else:
        print("\n⚠️ Installation incomplete - missing files")
    
    print("\nNext steps:")
    print("1. Copy .env.example to .env and edit with your email credentials")
    print("2. Run: python start.py for automatic setup")
    print("3. Or manually: pip install -r requirements.txt")
    print("4. Then: python main.py")

if __name__ == "__main__":
    main()