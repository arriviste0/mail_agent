"""
Quick Start Script for AI Email Agent
Simplified startup with basic error checking
"""
import os
import sys
import subprocess
import time
from datetime import datetime

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ required. Current version:", sys.version)
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        print("Run manually: pip install -r requirements.txt")
        return False

def setup_environment():
    """Setup environment configuration"""
    print("⚙️ Setting up environment...")
    
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            import shutil
            shutil.copy('.env.example', '.env')
            print("✅ Created .env file")
            print("⚠️  Please edit .env file with your email credentials before running")
            return False
        else:
            print("❌ .env.example not found")
            return False
    else:
        print("✅ .env file exists")
        return True

def create_directories():
    """Create necessary directories"""
    directories = ['logs', 'reports', 'temp']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    print("✅ Created necessary directories")

def run_system_test():
    """Run system test"""
    print("🧪 Running system test...")
    try:
        result = subprocess.run([sys.executable, 'test_system.py'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ System test passed")
            return True
        else:
            print("❌ System test failed")
            print(result.stdout)
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ System test error: {e}")
        return False

def start_agent():
    """Start the AI email agent"""
    print("🚀 Starting AI Email Agent...")
    try:
        # Import and run main
        from main import main
        main()
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
    except Exception as e:
        print(f"❌ Failed to start agent: {e}")
        return False
    return True

def main():
    """Main quick start function"""
    print("🤖 AI EMAIL AGENT - QUICK START")
    print("=" * 50)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Setup environment
    env_ready = setup_environment()
    
    # Create directories
    create_directories()
    
    # Run system test
    if not run_system_test():
        print("❌ System test failed. Please resolve issues before continuing.")
        return
    
    # Start agent
    if env_ready:
        print("\n🎉 System ready! Starting agent...")
        time.sleep(2)
        start_agent()
    else:
        print("\n⚠️ Please configure .env file with your email credentials")
        print("Then run: python main.py")

if __name__ == "__main__":
    main()