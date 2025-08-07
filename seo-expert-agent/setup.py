#!/usr/bin/env python3
"""
Setup script for SEO Expert Agent
Helps users install dependencies and configure the environment
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file with template"""
    env_file = Path(".env")
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    print("\n🔧 Creating .env file...")
    env_template = """# SEO Expert Agent Environment Variables
# Replace these with your actual API keys

# Google Cloud (for Gemini models)
GOOGLE_API_KEY=your_gemini_api_key_here
GOOGLE_CLOUD_PROJECT_ID=your_project_id_here

# OpenAI (for GPT models via LiteLLM)
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Set SSL certificate path if needed
# SSL_CERT_FILE=/path/to/cacert.pem
"""
    
    try:
        with open(env_file, 'w') as f:
            f.write(env_template)
        print("✅ .env file created successfully")
        print("⚠️  Please edit .env file with your actual API keys")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def check_adk_installation():
    """Check if ADK is properly installed"""
    print("\n🔍 Checking ADK installation...")
    try:
        import google.adk
        print("✅ Google ADK is installed")
        return True
    except ImportError:
        print("❌ Google ADK not found")
        print("💡 Try running: pip install --upgrade google-adk")
        return False

def run_test():
    """Run the test script"""
    print("\n🧪 Running tests...")
    try:
        result = subprocess.run([sys.executable, "test_agent.py"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Tests passed!")
            return True
        else:
            print("❌ Tests failed:")
            print(result.stdout)
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Failed to run tests: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 SEO Expert Agent Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Install dependencies
    if not install_dependencies():
        return 1
    
    # Create .env file
    if not create_env_file():
        return 1
    
    # Check ADK installation
    if not check_adk_installation():
        return 1
    
    # Run tests
    if not run_test():
        print("\n⚠️  Setup completed with warnings. Please check the issues above.")
        return 1
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file with your API keys")
    print("2. Run 'adk web' to start the web interface")
    print("3. Or run 'adk chat' for command-line interaction")
    print("\n📖 For more information, see README.md")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
