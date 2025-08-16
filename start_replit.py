#!/usr/bin/env python3
"""
Replit-specific startup script for the Load Testing Application
This script handles environment setup and launches Locust web interface
"""
import os
import subprocess
import sys
import time
from dotenv import load_dotenv

def setup_replit_environment():
    """Setup environment variables for Replit"""
    print("🔧 Setting up Replit environment...")
    
    # Set default values for Replit
    if not os.getenv('BASE_URL'):
        os.environ['BASE_URL'] = 'https://test-manager-api.lambdatest.com'
    
    # Check if API token is set
    api_token = os.getenv('API_TOKEN')
    if not api_token or api_token == 'your_jwt_token_here':
        print("⚠️  Warning: API_TOKEN not set")
        print("Please set your API token in the Secrets tab in Replit")
        print("You can also create a .env file with your configuration")
        
        # Create a basic .env file if it doesn't exist
        if not os.path.exists('.env'):
            with open('.env', 'w') as f:
                f.write("# Load Testing Configuration\n")
                f.write("BASE_URL=https://test-manager-api.lambdatest.com\n")
                f.write("API_TOKEN=your_jwt_token_here\n")
                f.write("PROJECT_ID=01K25C271W01PGDW71YR73WW26\n")
                f.write("FOLDER_ID=01K20J9H8K25XH8XG42NHBGBYS\n")
                f.write("TARGET_FOLDER_ID=01K2S3RBZMSPXTW0K69AVTQR8N\n")
            print("📝 Created .env file with default values")
    
    print("✅ Environment setup complete")

def install_dependencies():
    """Install Python dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True)
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        print("Trying alternative installation method...")
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "locust", "requests", "python-dotenv"], 
                          check=True, capture_output=True)
            print("✅ Core dependencies installed")
        except subprocess.CalledProcessError as e2:
            print(f"❌ Failed to install even core dependencies: {e2}")
            sys.exit(1)

def start_locust_web_ui():
    """Start Locust with web interface for Replit"""
    load_dotenv()
    
    # Get configuration
    host = os.getenv('BASE_URL', 'https://test-manager-api.lambdatest.com')
    
    print("🌐 Starting Locust Web Interface on Replit...")
    print(f"🌐 Target: {host}")
    print(f"🔗 Web UI: https://{os.getenv('REPL_SLUG')}.{os.getenv('REPL_OWNER')}.repl.co")
    print("-" * 50)
    print("💡 In the web interface, you can configure:")
    print("   • Number of users (concurrent load)")
    print("   • Spawn rate (users per second)")
    print("   • Real-time monitoring")
    print("   • Download reports")
    print("-" * 50)
    
    # Build Locust command for Replit
    cmd = [
        sys.executable, "-m", "locust",
        "--locustfile", "locustfile.py",
        "--host", host,
        "--web-host", "0.0.0.0",  # Allow external access
        "--web-port", "8080"  # Use Replit's default port
    ]
    
    try:
        print("🚀 Launching Locust web interface...")
        print("⏳ The web interface will be available shortly...")
        
        # Run Locust
        subprocess.run(cmd)
        
    except KeyboardInterrupt:
        print("\n🛑 Locust web interface stopped")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

def main():
    """Main function"""
    print("==========================================")
    print("🚀 Load Testing Application - Replit")
    print("==========================================")
    print()
    
    setup_replit_environment()
    install_dependencies()
    start_locust_web_ui()

if __name__ == "__main__":
    main()
