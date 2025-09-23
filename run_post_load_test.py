#!/usr/bin/env python3
"""
Script to run POST API Load tests with custom configuration
Optimized for high-throughput POST operations
"""
import os
import subprocess
import sys
import time
from dotenv import load_dotenv

def print_banner():
    """Print a nice banner for the POST load test"""
    print("=" * 70)
    print("🚀 LambdaTest POST API Load Testing Suite")
    print("=" * 70)
    print("📝 Testing POST operations with high throughput targets:")
    print("   • Project Creation: 200+ ops/sec")
    print("   • Folder Creation: 200+ ops/sec") 
    print("   • Test Case Creation: 180+ ops/sec")
    print("   • Test Run Creation: 160+ ops/sec")
    print("   • Status Updates: 1000+ ops/sec")
    print("   • Environment Creation: 100+ ops/sec")
    print("   • Milestone Creation: 120+ ops/sec")
    print("=" * 70)

def validate_environment():
    """Validate environment variables and API connectivity"""
    load_dotenv()
    
    # Check Basic Auth credentials
    username = os.getenv('USERNAME')
    password = os.getenv('PASSWORD')
    if not username or username == 'your_username_here' or not password or password == 'your_password_here':
        print("❌ Error: USERNAME and PASSWORD not set in environment variables")
        print("Please set your actual LambdaTest staging credentials in .env file")
        print("Example: USERNAME=your_username")
        print("         PASSWORD=your_password")
        return False
    
    # Check base URL
    base_url = os.getenv('BASE_URL', 'https://stage-test-manager-api.lambdatestinternal.com')
    print(f"🌐 Target API: {base_url}")
    
    # Check constant project and folder IDs
    constant_project_id = os.getenv('CONSTANT_PROJECT_ID')
    constant_folder_id = os.getenv('CONSTANT_FOLDER_ID')
    
    if constant_project_id:
        print(f"📁 Constant Project ID: {constant_project_id}")
    else:
        print("⚠️  Warning: CONSTANT_PROJECT_ID not set - using default")
        
    if constant_folder_id:
        print(f"📂 Constant Folder ID: {constant_folder_id}")
    else:
        print("⚠️  Warning: CONSTANT_FOLDER_ID not set - using default")
    
    print("✅ Environment validation complete")
    return True

def get_test_configuration():
    """Get test configuration from environment variables"""
    # Default configuration optimized for POST operations
    config = {
        'users': int(os.getenv('POST_USERS', '10')),
        'spawn_rate': int(os.getenv('POST_SPAWN_RATE', '5')),
        'runtime': int(os.getenv('POST_RUNTIME', '300')),
        'host': os.getenv('BASE_URL', 'https://stage-test-manager-api.lambdatestinternal.com')
    }
    
    return config

def print_test_configuration(config):
    """Print the test configuration"""
    print("📊 Test Configuration:")
    print(f"   👥 Concurrent Users: {config['users']}")
    print(f"   📈 Spawn Rate: {config['spawn_rate']} users/second")
    print(f"   ⏱️  Runtime: {config['runtime']} seconds ({config['runtime']//60}m {config['runtime']%60}s)")
    print(f"   🌐 Target Host: {config['host']}")
    
    # Calculate expected throughput
    total_weight = 10 + 10 + 9 + 8 + 6 + 5 + 50  # Sum of task weights
    base_throughput = config['users'] * 200  # 200 req/sec per user
    
    print("\n🎯 Expected Throughput (approximate):")
    operations = {
        'Project Creation': (10, 200),
        'Folder Creation': (10, 200),
        'Test Case Creation': (9, 180),
        'Test Run Creation': (8, 160),
        'Milestone Creation': (6, 120),
        'Environment Creation': (5, 100),
        'Status Updates': (50, 1000)
    }
    
    for operation, (weight, target) in operations.items():
        expected = int(base_throughput * (weight / total_weight))
        status = "✅" if expected >= target else "⚠️"
        print(f"   {status} {operation}: ~{expected}/sec (target: {target}/sec)")
    
    print(f"\n📈 Total Expected Throughput: ~{base_throughput} operations/second")

def run_locust_test(config):
    """Run the Locust test with given configuration"""
    print("\n🔄 Preparing to start POST API load test...")
    
    # Find Locust executable
    locust_commands = [
        'locust',
        'python3 -m locust',
        'python -m locust',
        os.path.expanduser('~/Library/Python/3.13/bin/locust')
    ]
    
    locust_cmd = None
    for cmd in locust_commands:
        try:
            if cmd.startswith('/'):
                if os.path.exists(cmd):
                    locust_cmd = cmd
                    break
            else:
                result = subprocess.run(cmd.split()[0] if ' ' not in cmd else cmd.split(), 
                                      capture_output=True, text=True, timeout=5)
                if result.returncode == 0 or 'locust' in result.stderr.lower():
                    locust_cmd = cmd
                    break
        except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
            continue
    
    if not locust_cmd:
        print("❌ Error: Locust not found. Please install it using:")
        print("   pip install -r requirements.txt")
        return False
    
    # Build command
    timestamp = time.strftime('%Y%m%d_%H%M%S')
    
    if locust_cmd.startswith('python'):
        cmd = locust_cmd.split() + [
            '--locustfile', 'post_locustfile.py',
            '--host', config['host'],
            '--users', str(config['users']),
            '--spawn-rate', str(config['spawn_rate']),
            '--run-time', f"{config['runtime']}s",
            '--headless',
            '--html', f'post_load_test_report_{timestamp}.html',
            '--csv', f'post_load_test_results_{timestamp}'
        ]
    else:
        cmd = [
            locust_cmd,
            '--locustfile', 'post_locustfile.py',
            '--host', config['host'],
            '--users', str(config['users']),
            '--spawn-rate', str(config['spawn_rate']),
            '--run-time', f"{config['runtime']}s",
            '--headless',
            '--html', f'post_load_test_report_{timestamp}.html',
            '--csv', f'post_load_test_results_{timestamp}'
        ]
    
    print(f"🚀 Starting POST API load test...")
    print(f"📊 Monitoring will show real-time throughput for each operation type")
    print(f"⏱️  Test will run for {config['runtime']} seconds")
    print("-" * 50)
    
    try:
        # Run the test
        result = subprocess.run(cmd, check=True, text=True)
        
        print("\n" + "=" * 50)
        print("✅ POST API Load Test Completed Successfully!")
        print("=" * 50)
        
        print(f"📊 Reports generated:")
        print(f"   📈 HTML Report: post_load_test_report_{timestamp}.html")
        print(f"   📋 CSV Stats: post_load_test_results_{timestamp}_stats.csv")
        print(f"   📊 CSV History: post_load_test_results_{timestamp}_stats_history.csv")
        print(f"   ❌ CSV Failures: post_load_test_results_{timestamp}_failures.csv")
        
        print(f"\n🎯 Key Metrics to Check in Reports:")
        print(f"   • Total POST operations completed")
        print(f"   • Operations per second for each endpoint")
        print(f"   • Response times (95th percentile should be < 2000ms)")
        print(f"   • Success rate (should be > 95%)")
        print(f"   • Error rate (should be < 5%)")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Load test failed with error code {e.returncode}")
        print("Common issues:")
        print("  • API token expired or invalid")
        print("  • Network connectivity issues")
        print("  • API rate limiting")
        print("  • Insufficient permissions")
        return False
        
    except FileNotFoundError:
        print("❌ Error: post_locustfile.py not found")
        print("Please ensure you're running this script from the correct directory")
        return False

def run_web_ui_mode():
    """Run Locust in web UI mode for interactive testing"""
    print("🌐 Starting POST API Load Test in Web UI Mode...")
    print("📊 This will open a web interface for interactive testing")
    
    # Find Locust executable
    locust_cmd = 'locust'
    try:
        subprocess.run([locust_cmd, '--version'], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        locust_cmd = 'python3 -m locust'
    
    host = os.getenv('BASE_URL', 'https://stage-test-manager-api.lambdatestinternal.com')
    
    if locust_cmd.startswith('python'):
        cmd = locust_cmd.split() + [
            '--locustfile', 'post_locustfile.py',
            '--host', host
        ]
    else:
        cmd = [
            locust_cmd,
            '--locustfile', 'post_locustfile.py',
            '--host', host
        ]
    
    print(f"🌐 Target: {host}")
    print(f"🔗 Web UI will be available at: http://localhost:8089")
    print(f"📊 Recommended settings for high throughput:")
    print(f"   • Number of users: 10-15")
    print(f"   • Spawn rate: 5-10")
    print(f"   • Run time: 300-600 seconds")
    print("-" * 50)
    
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\n🛑 Web UI stopped by user")
    except Exception as e:
        print(f"❌ Error starting web UI: {e}")

def main():
    """Main function"""
    print_banner()
    
    # Validate environment
    if not validate_environment():
        sys.exit(1)
    
    print("-" * 70)
    
    # Check if user wants web UI mode
    if len(sys.argv) > 1 and sys.argv[1] == '--web':
        run_web_ui_mode()
        return
    
    # Get configuration
    config = get_test_configuration()
    print_test_configuration(config)
    
    print("-" * 70)
    
    # Confirm before starting
    if os.getenv('POST_AUTO_START') != 'true':
        response = input("🔄 Start POST API load test? (y/N): ").strip().lower()
        if response not in ['y', 'yes']:
            print("🛑 Test cancelled by user")
            return
    
    # Run the test
    success = run_locust_test(config)
    
    if success:
        print("\n🎉 POST API Load Testing Complete!")
        print("📊 Check the generated reports for detailed results")
    else:
        print("\n❌ POST API Load Testing Failed!")
        print("📋 Check the error messages above for troubleshooting")
        sys.exit(1)

if __name__ == "__main__":
    main()
