#!/usr/bin/env python3
"""
Fixed Locust file for LambdaTest API testing
Compatible with Locust 2.17.0+
"""
import os
import json
import random
from locust import HttpUser, task, between, events, constant, constant_throughput
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LambdaTestAPIUser(HttpUser):
    """
    Locust user class for testing LambdaTest Test Manager API endpoints
    """
    # wait_time = between(1, 3)  # Wait 1-3 seconds between requests
    # wait_time = constant(0)  # No wait - execute immediately
    # wait_time = constant_throughput(1000)  # 1000 requests per second per user
    wait_time = constant_throughput(999999)  # MAXIMUM SPEED - All calls simultaneously
    
    def on_start(self):
        """Initialize user with API token and headers"""
        self.api_token = os.getenv('API_TOKEN')
        if not self.api_token:
            raise ValueError("API_TOKEN not found in environment variables")
        
        # Common headers for all requests
        self.headers = {
            'accept': 'application/json',
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
            'authorization': f'Bearer {self.api_token}',
            'origin': 'https://test-manager.lambdatest.com',
            'priority': 'u=1, i',
            'referer': 'https://test-manager.lambdatest.com/',
            'sec-ch-ua': '"Chromium";v="136", "Google Chrome";v="136", "Not.A/Brand";v="99"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"macOS"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-site',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36'
        }
        
        # API endpoints
        self.base_url = os.getenv('BASE_URL', 'https://test-manager-api.lambdatest.com')
        self.project_id = os.getenv('PROJECT_ID', '01K25C271W01PGDW71YR73WW26')
        self.folder_id = os.getenv('FOLDER_ID', '01K20J9H8K25XH8XG42NHBGBYS')
        self.target_folder_id = os.getenv('TARGET_FOLDER_ID', '01K2S3RBZMSPXTW0K69AVTQR8N')

    @task(1)
    def get_projects(self):
        """Test GET /api/v1/tms/projects endpoint - MUST RUN FIRST"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/tms/projects",
                params={
                    'per_page': 10,
                    'page': 1,
                    'filter[product]': 'KTM'
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    if 'data' in data and len(data['data']) > 0:
                        # Store project ID for other operations
                        if not hasattr(self, 'current_project_id'):
                            self.current_project_id = data['data'][0].get('id')
                        print(f"✅ Project ID obtained: {self.current_project_id}")
                    else:
                        print("❌ No projects found in response")
                except json.JSONDecodeError:
                    print("❌ Invalid JSON response")
            else:
                print(f"❌ HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Request failed: {str(e)}")

    @task(2)
    def get_folder(self):
        """Test GET /api/v1/folder/entity/{project_id} endpoint"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/folder/entity/{self.project_id}",
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Folder API successful")
            else:
                print(f"❌ Folder API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Folder API error: {str(e)}")

    @task(2)
    def get_test_cases(self):
        """Test GET /api/v1/projects/{project_id}/test-cases endpoint"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/projects/{self.project_id}/test-cases",
                params={
                    'page': 1,
                    'per_page': 10,
                    'filter[path]': 'true',
                    'filter[is_auteur_generated]': 'false',
                    'filter[sort_order]': 'desc'
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Test Cases API successful")
            else:
                print(f"❌ Test Cases API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Test Cases API error: {str(e)}")

 
    @task(2)
    def get_test_runs(self):
        """Test GET /api/v1/projects/{project_id}/test-runs endpoint"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/projects/{self.project_id}/test-runs",
                params={
                    'page': 1,
                    'per_page': 10
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Test Runs API successful")
            else:
                print(f"❌ Test Runs API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Test Runs API error: {str(e)}")
     
    @task(2)
    def get_dataset(self):
        """Test GET /api/v1/project/{project_id}/datasets endpoint"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/project/{self.project_id}/datasets",
                params={
                    'page': 1,
                    'per_page': 5
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Datasets API successful")
            else:
                print(f"❌ Datasets API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Datasets API error: {str(e)}")
     
    @task(2)
    def get_test_run_detailed_execution(self):
        """Test GET /api/v1/projects/{project_id}/test-runs endpoint for detailed execution"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/projects/{self.project_id}/test-runs",
                params={
                    'page': 1,
                    'per_page': 50
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Test Runs Detailed Execution API successful")
            else:
                print(f"❌ Test Runs Detailed Execution API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Test Runs Detailed Execution API error: {str(e)}")

#     def get_project_details(self):
#         """Test GET /api/v1/tms/projects/{project_id} endpoint"""
#         try:
#             response = self.client.get(
#                 f"{self.base_url}/api/v1/tms/projects/{self.project_id}",
#                 headers=self.headers
#             )
            
#             if response.status_code == 200:
#                 print("✅ Project Details API successful")
#             else:
#                 print(f"❌ Project Details API failed: HTTP {response.status_code}")
#         except Exception as e:
#             print(f"❌ Project Details API error: {str(e)}")

#     def get_folder_contents(self):
#         """Test GET /api/v1/folder/{folder_id}/contents endpoint"""
#         try:
#             response = self.client.get(
#                 f"{self.base_url}/api/v1/folder/{self.folder_id}/contents",
#                 params={'page': 1, 'per_page': 20},
#                 headers=self.headers
#             )
            
#             if response.status_code == 200:
#                 print("✅ Folder Contents API successful")
#             else:
#                 print(f"❌ Folder Contents API failed: HTTP {response.status_code}")
#         except Exception as e:
#             print(f"❌ Folder Contents API error: {str(e)}")

    @task(2)
    def get_milestones(self):
        """Test GET /api/v1/project/{project_id}/milestones endpoint"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/project/{self.project_id}/milestones",
                params={
                    'filter[status]': 'open',
                    'page': 1,
                    'per_page': 10
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Milestones API successful")
            else:
                print(f"❌ Milestones API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Milestones API error: {str(e)}")

    @task(2)
    def get_testcases_in_test_run(self):
        """Test GET /api/v1/projects/{project_id}/test-cases endpoint for test run page"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/projects/{self.project_id}/test-cases",
                params={
                    'page': 1,
                    'per_page': 10,
                    'filter[path]': 'true',
                    'filter[is_auteur_generated]': 'false',
                    'filter[sort_order]': 'desc'
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Test Cases in Test Run API successful")
            else:
                print(f"❌ Test Cases in Test Run API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Test Cases in Test Run API error: {str(e)}")

    @task(2)
    def get_auteur_test_cases_in_test_run(self):
        """Test GET /api/v1/projects/{project_id}/test-cases endpoint for auteur test cases in test run"""
        try:
            response = self.client.get(
                f"{self.base_url}/api/v1/projects/{self.project_id}/test-cases",
                params={
                    'page': 1,
                    'per_page': 10,
                    'filter[path]': 'true',
                    'filter[is_auteur_generated]': 'true',  # Key difference: true instead of false
                    'filter[sort_order]': 'desc'
                },
                headers=self.headers
            )
            
            if response.status_code == 200:
                print("✅ Auteur Test Cases in Test Run API successful")
            else:
                print(f"❌ Auteur Test Cases in Test Run API failed: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ Auteur Test Cases in Test Run API error: {str(e)}")

    def on_stop(self):
        """Cleanup when user stops"""
        pass

    def get_parallel_hit_stats(self):
        """Get current parallel hit statistics"""
        stats_text = "📊 PARALLEL HIT STATISTICS:\n"
        stats_text += "=" * 40 + "\n"
        
        for endpoint, data in parallel_hits.items():
            stats_text += f"🔗 {endpoint}: {data['count']} parallel hits\n"
        
        return stats_text

# Event handlers for better monitoring
@events.request.add_listener
def my_request_handler(request_type, name, response_time, response_length, response, context, exception, start_time, url, **kwargs):
    """Custom request handler for monitoring"""
    if exception:
        print(f"❌ Request failed: {name} - {exception}")
    else:
        print(f"✅ Request successful: {name} - {response_time}ms")

# Custom metrics for parallel hit tracking
from locust import events, stats
import time

# Track parallel hits for each endpoint
parallel_hits = {}

@events.request.add_listener
def track_parallel_hits(request_type, name, response_time, response_length, response, context, exception, start_time, url, **kwargs):
    """Track how many parallel hits each endpoint receives"""
    current_time = time.time()
    
    if name not in parallel_hits:
        parallel_hits[name] = {'count': 0, 'last_reset': current_time}
    
    # Reset counter every second to show current parallel hits
    if current_time - parallel_hits[name]['last_reset'] >= 1.0:
        parallel_hits[name]['count'] = 0
        parallel_hits[name]['last_reset'] = current_time
    
    parallel_hits[name]['count'] += 1
    
    # Print parallel hit count every 5 seconds
    if int(current_time) % 5 == 0:
        print(f"🔄 {name}: {parallel_hits[name]['count']} parallel hits in last second")

@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """Called when a test is starting"""
    print("🚀 Load test starting...")
    print("📊 Parallel hit tracking enabled!")
    print("🔄 Real-time counters will show every 5 seconds")

@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    """Called when a test is ending"""
    print("🛑 Load test stopping...")
    print("📊 Final parallel hit summary:")
    for endpoint, data in parallel_hits.items():
        print(f"   {endpoint}: {data['count']} total hits")
