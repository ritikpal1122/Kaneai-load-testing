#!/usr/bin/env python3
"""
Script to run Locust load tests with custom configuration
"""
import os
import subprocess
import sys
from dotenv import load_dotenv

def main():
    # Load environment variables
    load_dotenv()
    
    # Get configuration from environment variables
    users = os.getenv('USERS', '10')
    spawn_rate = os.getenv('SPAWN_RATE', '2')
    runtime = os.getenv('RUNTIME', '60')
    host = os.getenv('BASE_URL', 'https://test-manager-api.lambdatest.com')
    
    # Check if API token is set
    api_token = os.getenv('API_TOKEN')
    if not api_token or api_token == 'your_jwt_token_here':
        print("❌ Error: API_TOKEN not set in environment variables")
        print("Please copy env_example.txt to .env and set your actual API token")
        sys.exit(1)
    
    print("🚀 Starting LambdaTest API Load Test")
    print(f"📊 Users: {users}")
    print(f"📈 Spawn Rate: {spawn_rate} users/second")
    print(f"⏱️  Runtime: {runtime} seconds")
    print(f"🌐 Target: {host}")
    print("-" * 50)
    
    # Build Locust command with full path
    locust_path = os.path.expanduser('~/Library/Python/3.13/bin/locust')
    if not os.path.exists(locust_path):
        # Fallback to system locust if available
        locust_path = 'locust'
    
    cmd = [
        locust_path,
        '--locustfile', 'locustfile.py',
        '--host', host,
        '--users', users,
        '--spawn-rate', spawn_rate,
        '--run-time', f'{runtime}s',
        '--headless',  # Run without web UI
        '--html', 'load_test_report.html',  # Generate HTML report
        '--csv', 'load_test_results'  # Generate CSV reports
    ]
    
    try:
        print("🔄 Running load test...")
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ Load test completed successfully!")
        print("\n📊 Reports generated:")
        print("   - load_test_report.html")
        print("   - load_test_results.csv")
        print("   - load_test_results_stats.csv")
        print("   - load_test_results_stats_history.csv")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Load test failed with error code {e.returncode}")
        if e.stderr:
            print(f"Error details: {e.stderr}")
        sys.exit(1)
    except FileNotFoundError:
        print("❌ Error: Locust not found. Please install it using:")
        print("   pip install -r requirements.txt")
        sys.exit(1)

if __name__ == "__main__":
    main()
