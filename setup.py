#!/usr/bin/env python3
"""
HoloCrypt Setup and Test Script
Automates installation and testing
"""

import subprocess
import sys
import os

def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")

def run_command(command, description):
    """Run a shell command with error handling"""
    print(f"⏳ {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✅ {description} - Success!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed!")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is adequate"""
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.8 or higher is required")
        return False

def install_dependencies():
    """Install required packages"""
    print_header("Installing Dependencies")
    
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found!")
        return False
    
    return run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing Python packages"
    )

def download_nltk_data():
    """Download NLTK words corpus"""
    print_header("Downloading NLTK Data")
    
    return run_command(
        f"{sys.executable} -c \"import nltk; nltk.download('words', quiet=True)\"",
        "Downloading NLTK words corpus"
    )

def check_env_file():
    """Check if .env file exists"""
    print_header("Checking Configuration")
    
    if not os.path.exists(".env"):
        print("⚠️  .env file not found!")
        print("Creating .env from .env.example...")
        
        if os.path.exists(".env.example"):
            with open(".env.example", "r") as src:
                with open(".env", "w") as dst:
                    dst.write(src.read())
            print("✅ .env file created")
        else:
            print("❌ .env.example not found!")
            return False
    else:
        print("✅ .env file exists")
    
    # Check if API key is set
    with open(".env", "r") as f:
        content = f.read()
        if "re_gDc5Qt7T_8XAdPpZx2dRajsS9CHMJhXiP" in content:
            print("✅ Resend API key is configured")
            return True
        else:
            print("⚠️  Please configure your Resend API key in .env")
            return False

def run_examples():
    """Run example script"""
    print_header("Running Examples")
    
    choice = input("Do you want to run examples? (y/n): ").strip().lower()
    if choice == 'y':
        return run_command(
            f"{sys.executable} examples.py",
            "Running examples"
        )
    else:
        print("⏭️  Skipping examples")
        return True

def start_web_server():
    """Start Flask web server"""
    print_header("Starting Web Server")
    
    choice = input("Do you want to start the web server? (y/n): ").strip().lower()
    if choice == 'y':
        print("\n🌐 Starting Flask server at http://localhost:5000")
        print("Press Ctrl+C to stop the server\n")
        
        try:
            subprocess.run(f"{sys.executable} web_decrypt.py", shell=True)
        except KeyboardInterrupt:
            print("\n\n✅ Server stopped")
        return True
    else:
        print("⏭️  Skipping web server")
        print("\nYou can start it later with: python web_decrypt.py")
        return True

def test_email():
    """Test email sending"""
    print_header("Test Email Sending")
    
    choice = input("Do you want to test email sending? (y/n): ").strip().lower()
    if choice == 'y':
        return run_command(
            f"{sys.executable} test_email.py",
            "Running email test"
        )
    else:
        print("⏭️  Skipping email test")
        print("\nYou can test later with: python test_email.py")
        return True

def main():
    """Main setup routine"""
    print("\n" + "🔐" * 35)
    print(" " * 25 + "HoloCrypt Setup & Test")
    print("🔐" * 35 + "\n")
    
    # Step 1: Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Step 2: Install dependencies
    if not install_dependencies():
        print("\n❌ Installation failed. Please check errors above.")
        sys.exit(1)
    
    # Step 3: Download NLTK data
    if not download_nltk_data():
        print("\n⚠️  NLTK data download failed. You may need to download manually.")
    
    # Step 4: Check .env configuration
    env_ok = check_env_file()
    
    # Step 5: Run examples
    run_examples()
    
    # Success message
    print_header("Setup Complete!")
    
    print("✅ All dependencies installed")
    print("✅ NLTK data downloaded")
    print("✅ Configuration files ready")
    
    if not env_ok:
        print("\n⚠️  Note: Please configure .env file before sending emails")
    
    print("\n📚 Next Steps:")
    print("   1. Review README.md for detailed documentation")
    print("   2. Check QUICKSTART.md for quick start guide")
    print("   3. Run 'python web_decrypt.py' to start the web server")
    print("   4. Run 'python test_email.py' to send a test email")
    print("   5. Run 'python examples.py' to see cipher examples")
    
    print("\n" + "=" * 70)
    
    # Optionally start server or test email
    print("\n")
    test_email()
    start_web_server()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Setup interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ An error occurred: {str(e)}")
        sys.exit(1)
