#!/usr/bin/env python3
"""
POST API Load Testing for LambdaTest Test Manager API
Comprehensive load testing for all POST/PUT operations with high throughput
"""
import os
import json
import random
import string
import time
import uuid
from locust import HttpUser, task, between, events, constant, constant_throughput
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LambdaTestPOSTAPIUser(HttpUser):
    """
    Locust user class for testing LambdaTest Test Manager POST API endpoints
    Optimized for high throughput operations
    """
    # Dynamic wait time - will be set based on user count to achieve 1:1 ratio (users = RPS)
    wait_time = constant_throughput(1)  # Default, will be updated dynamically
    
    def on_start(self):
        """Initialize user with basic auth credentials and headers"""
        self.username = os.getenv('USERNAME')
        self.password = os.getenv('PASSWORD')
        if not self.username or not self.password:
            raise ValueError("USERNAME and PASSWORD not found in environment variables")
        
        # Dynamic wait time adjustment: each user should make 1 RPS to achieve total_users = total_RPS
        # This ensures 200 users = 200 RPS, 100 users = 100 RPS, etc.
        self.wait_time = constant_throughput(1)
        
        import base64
        credentials = base64.b64encode(f"{self.username}:{self.password}".encode()).decode()
        
        # Common headers for all requests
        self.headers = {
            'accept': 'application/json',
            'accept-language': 'en-GB,en-US;q=0.9,en;q=0.8',
            'authorization': f'Basic {credentials}',
            'origin': 'https://stage-test-manager-api.lambdatestinternal.com',
            'priority': 'u=1, i',
            'referer': 'https://stage-test-manager-api.lambdatestinternal.com/',
            'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"macOS"',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-site',
            'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            'content-type': 'application/json'
        }
        
        # API configuration
        self.base_url = os.getenv('BASE_URL', 'https://stage-test-manager-api.lambdatestinternal.com')
        
        # Store created IDs for dependent operations
        self.created_projects = []
        self.created_folders = []
        self.created_test_cases = []
        self.created_test_runs = []
        self.created_milestones = []
        self.created_environments = []
        self.created_datasets = []
        
        # Constant IDs for staging environment
        self.constant_project_id = os.getenv('CONSTANT_PROJECT_ID', '01K5EEY2Q029MGZRMNVPH0VWNF')
        self.constant_folder_id = os.getenv('CONSTANT_FOLDER_ID', '01K5BQWY90DZDRVKKKMHGP8CJ9')
        
        # Environment IDs for test run instances (from your curl examples)
        self.environment_ids = [
            5281, 5283, 5285, 5287, 5288, 5289, 5290, 5291, 5292, 5293, 5294,
            6265, 6266, 6436, 6437, 6451, 6520, 6627, 6676, 6853
        ]
        
        print(f"🚀 POST API User initialized - Target throughput: 200 requests/second")

    def generate_unique_name(self, prefix="test"):
        """Generate unique names for resources"""
        timestamp = int(time.time())
        random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
        return f"{prefix}_{timestamp}_{random_str}"

    # @task(1)  # Equal weight - all APIs called simultaneously
    def create_project(self):
        """Create Project - Target: 200 per second"""
        try:
            project_name = self.generate_unique_name("project")
            payload = {
                "name": project_name,
                "description": f"Load test project created at {time.strftime('%Y-%m-%d %H:%M:%S')}",
                "tags": [f"loadtest_{random.randint(1000, 9999)}"],
                "source": "KTM"
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/projects",
                json=payload,
                headers=self.headers,
                name="POST_Create_Project"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    project_id = data.get('data', {}).get('id')
                    if project_id:
                        self.created_projects.append(project_id)
                        print(f"✅ Project created: {project_id}")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Project creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Project creation error: {str(e)}")

    # @task(1)  # Equal weight - all APIs called simultaneously
    def create_folder(self):
        """Create Folder - Target: 200 per second"""
        try:
            # Use constant project ID for folder creation
            project_id = self.constant_project_id
            
            folder_name = self.generate_unique_name("folder")
            payload = {
                "folders": [{
                    "name": folder_name,
                    "description": f"Load test folder created at {time.strftime('%Y-%m-%d %H:%M:%S')}",
                    "entity_id": project_id,
                    "entity_type": "project"
                }]
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/folder",
                json=payload,
                headers=self.headers,
                name="POST_Create_Folder"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    if 'data' in data and len(data['data']) > 0:
                        folder_id = data['data'][0].get('id')
                        if folder_id:
                            self.created_folders.append(folder_id)
                            print(f"✅ Folder created: {folder_id}")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Folder creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Folder creation error: {str(e)}")

    @task(1)  # Equal weight - all APIs called simultaneously
    def create_test_cases(self):
        """Create Test Cases - Target: ~180 per second"""
        try:
            # Use constant project and folder IDs for test case creation
            project_id = self.constant_project_id
            folder_id = self.constant_folder_id
            
            # Create multiple test cases in one request for efficiency
            test_cases = []
            for i in range(3):  # Create 3 test cases per request
                test_cases.append({
                    "title": self.generate_unique_name("testcase"),
                    "description": f"Load test case {i+1}",
                    "priority": random.choice(["High", "Medium", "Low"]),
                    "type": "Manual"
                })
            
            payload = {
                "project_id": project_id,
                "test_cases": test_cases,
                "folder_id": folder_id
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/test-cases",
                json=payload,
                headers=self.headers,
                name="POST_Create_Test_Cases"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    if 'data' in data:
                        for test_case in data['data']:
                            test_case_id = test_case.get('id')
                            if test_case_id:
                                self.created_test_cases.append(test_case_id)
                        print(f"✅ {len(test_cases)} Test cases created")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Test case creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Test case creation error: {str(e)}")

    # @task(1)  # Equal weight - all APIs called simultaneously
    def create_test_run(self):
        """Create Test Run with predefined test instances - Target: ~160 per second"""
        try:
            project_id = self.constant_project_id
            
            test_run_name = self.generate_unique_name("testrun")
            
            # Use the predefined test run instances data
            test_run_instances = [
                {
                    "test_case_id": "01K5EH9QQCF26XHEY2KTH62YN1",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_pasz8m",
                    "serial_no": 1,
                    "environment_id": 2
                },
                {
                    "test_case_id": "01K5EH9QQCF26XHEY2KTH62YN1",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_pasz8m",
                    "serial_no": 2,
                    "environment_id": 6
                },
                {
                    "test_case_id": "01K5EH9QQCF26XHEY2KTH62YN1",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_pasz8m",
                    "serial_no": 3,
                    "environment_id": 7
                },
                {
                    "test_case_id": "01K5EH9QQCF26XHEY2KTH62YN1",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_pasz8m",
                    "serial_no": 4,
                    "environment_id": 8
                },
                {
                    "test_case_id": "01K5EH9QQCF26XHEY2KTH62YN1",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_pasz8m",
                    "serial_no": 5,
                    "environment_id": 9
                },
                {
                    "test_case_id": "01K5EH9QQCF26XHEY2KTH62YN1",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_pasz8m",
                    "serial_no": 6,
                    "environment_id": 5308
                },
                {
                    "test_case_id": "01K5EH9QQCPKRD1F5BWK0D6KFY",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_be9rj7",
                    "serial_no": 7,
                    "environment_id": 2
                },
                {
                    "test_case_id": "01K5EH9QQCPKRD1F5BWK0D6KFY",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_be9rj7",
                    "serial_no": 8,
                    "environment_id": 6
                },
                {
                    "test_case_id": "01K5EH9QQCPKRD1F5BWK0D6KFY",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_be9rj7",
                    "serial_no": 9,
                    "environment_id": 7
                },
                {
                    "test_case_id": "01K5EH9QQCPKRD1F5BWK0D6KFY",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_be9rj7",
                    "serial_no": 10,
                    "environment_id": 8
                },
                {
                    "test_case_id": "01K5EH9QQCPKRD1F5BWK0D6KFY",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_be9rj7",
                    "serial_no": 11,
                    "environment_id": 9
                },
                {
                    "test_case_id": "01K5EH9QQCPKRD1F5BWK0D6KFY",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "testcase_1758203272_be9rj7",
                    "serial_no": 12,
                    "environment_id": 5308
                },
                {
                    "test_case_id": "01K5EH9QQCPX6AQV8M2WGXFAPP",
                    "assignee": 0,
                    "priority": "High",
                    "name": "testcase_1758203272_6xkzgu",
                    "serial_no": 13,
                    "environment_id": 2
                },
                {
                    "test_case_id": "01K5EH9QQCPX6AQV8M2WGXFAPP",
                    "assignee": 0,
                    "priority": "High",
                    "name": "testcase_1758203272_6xkzgu",
                    "serial_no": 14,
                    "environment_id": 6
                },
                {
                    "test_case_id": "01K5EH9QQCPX6AQV8M2WGXFAPP",
                    "assignee": 0,
                    "priority": "High",
                    "name": "testcase_1758203272_6xkzgu",
                    "serial_no": 15,
                    "environment_id": 7
                },
                {
                    "test_case_id": "01K5EH9QQCPX6AQV8M2WGXFAPP",
                    "assignee": 0,
                    "priority": "High",
                    "name": "testcase_1758203272_6xkzgu",
                    "serial_no": 16,
                    "environment_id": 8
                },
                {
                    "test_case_id": "01K5EH9QQCPX6AQV8M2WGXFAPP",
                    "assignee": 0,
                    "priority": "High",
                    "name": "testcase_1758203272_6xkzgu",
                    "serial_no": 17,
                    "environment_id": 9
                },
                {
                    "test_case_id": "01K5EH9QQCPX6AQV8M2WGXFAPP",
                    "assignee": 0,
                    "priority": "High",
                    "name": "testcase_1758203272_6xkzgu",
                    "serial_no": 18,
                    "environment_id": 5308
                },
                {
                    "test_case_id": "01K5EK4V42S5BQ4EN1AP555GY3",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "Verify that a new folder can be created successfully",
                    "serial_no": 19,
                    "environment_id": 2
                },
                {
                    "test_case_id": "01K5EK4V42S5BQ4EN1AP555GY3",
                    "assignee": 0,
                    "priority": "Medium",
                    "name": "Verify that a new folder can be created successfully",
                    "serial_no": 20,
                    "environment_id": 6
                }
                # Note: Using first 20 instances for better performance, but includes all test case types
            ]
            
            payload = {
                "title": test_run_name,
                "objective": f"Load test objective created at {time.strftime('%Y-%m-%d %H:%M:%S')}",
                "test_run_instances": test_run_instances,
                "tags": [f"loadtest_{random.randint(1000, 9999)}", "automation", "performance"],
                "project_id": project_id,
                "is_auteur_generated": False,
                "milestone_ids": [],
                "folder_id": "01K5EM68HECCST53F36X3GCVZ7"
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/test-run",
                json=payload,
                headers=self.headers,
                name="POST_Create_Test_Run"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    test_run_id = data.get('data', {}).get('id')
                    if test_run_id:
                        self.created_test_runs.append(test_run_id)
                        print(f"✅ Test run created with {len(test_run_instances)} instances: {test_run_id}")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Test run creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Test run creation error: {str(e)}")

    # @task(1)  # Equal weight - all APIs called simultaneously
    def create_milestone(self):
        """Create Milestone - Target: ~120 per second"""
        try:
            project_id = self.constant_project_id
          
            
            milestone_name = self.generate_unique_name("milestone")
            
            # Generate random descriptions for realistic testing
            descriptions = [
                "Load test milestone for performance validation",
                "Automated milestone for API endpoint testing",
                "Stress test milestone for system reliability",
                "Integration milestone for component testing",
                "End-to-end milestone for workflow validation"
            ]
            
            # Use exact payload structure from your curl command
            payload = {
                "project_id": project_id,
                "title": milestone_name,
                "description": random.choice(descriptions),
                "test_run_id": ["01K5EKB1T47R6R867KAFZXCNFH"],
                "tags": [f"milestone_{random.randint(1000, 9999)}"],
                "start_at": time.strftime('%Y-%m-%d'),
                "end_at": None,  # Set to null as in your curl example
                "owned_by": 1000365724,  # Updated to match your curl example
                "attachments": ["01K5EKJS57VFMD7W3035GZCR46"]  # Using attachment ID from your curl
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/milestone",
                json=payload,
                headers=self.headers,
                name="POST_Create_Milestone"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    milestone_id = data.get('data', {}).get('id')
                    if milestone_id:
                        self.created_milestones.append(milestone_id)
                        print(f"✅ Milestone created: {milestone_id}")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Milestone creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Milestone creation error: {str(e)}")

    # @task(1)  # Equal weight - all APIs called simultaneously
    def create_dataset(self):
        """Create Dataset - Target: ~100 per second"""
        try:
            project_id = self.constant_project_id
            
            dataset_name = self.generate_unique_name("dataset")
            
            # Generate random descriptions for realistic testing
            descriptions = [
                "Load test dataset for performance validation",
                "Automated dataset for API endpoint testing", 
                "Stress test dataset for system reliability",
                "Integration dataset for component testing",
                "End-to-end dataset for workflow validation"
            ]
            
            # Use exact payload structure from your curl command
            payload = {
                "project_id": project_id,
                "name": dataset_name,
                "description": random.choice(descriptions)
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/datasets",
                json=payload,
                headers=self.headers,
                name="POST_Create_Dataset"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    dataset_id = data.get('data', {}).get('id')
                    if dataset_id:
                        self.created_datasets = getattr(self, 'created_datasets', [])
                        self.created_datasets.append(dataset_id)
                        print(f"✅ Dataset created: {dataset_id}")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Dataset creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Dataset creation error: {str(e)}")

    # @task(1)  # Equal weight - all APIs called simultaneously
    def create_environment(self):
        """Create Environment - Target: ~100 per second"""
        try:
            env_name = self.generate_unique_name("env")
            
            # Generate realistic browser/OS combinations
            browsers = ["Chrome", "Firefox", "Safari", "Edge"]
            os_options = ["Windows", "macOS", "Linux"]
            versions = ["130", "131", "132", "133"]
            resolutions = ["1920x1080", "1366x768", "2560x1440", "1440x900"]
            
            browser = random.choice(browsers)
            os_name = random.choice(os_options)
            version = random.choice(versions)
            resolution = random.choice(resolutions)
            
            payload = {
                "configurations": [{
                    "name": env_name,
                    "platform": "desktop",
                    "environments": [{
                        "os": os_name,
                        "os_name": os_name,
                        "os_id": os_name,
                        "os_version": f"{os_name} 11" if os_name == "Windows" else f"{os_name} Latest",
                        "os_version_id": f"OSV{random.randint(100000000000000000, 999999999999999999)}",
                        "browser": browser,
                        "browser_id": f"BRS{random.randint(100000000000000000, 999999999999999999)}",
                        "browser_version": version,
                        "browser_version_id": f"BRV{random.randint(10000000000000000000, 99999999999999999999)}",
                        "resolution": resolution,
                        "resolution_id": f"RES{random.randint(100000000000000000, 999999999999999999)}",
                        "url": f"https://loadtest-{random.randint(1000, 9999)}.example.com",
                        "platform_type": "web"
                    }],
                    "id": None
                }]
            }
            
            response = self.client.post(
                f"{self.base_url}/api/v1/environments",
                json=payload,
                headers=self.headers,
                name="POST_Create_Environment"
            )
            
            if response.status_code in [200, 201]:
                try:
                    data = response.json()
                    if 'data' in data and len(data['data']) > 0:
                        env_id = data['data'][0].get('id')
                        if env_id:
                            self.created_environments.append(env_id)
                            self.environment_ids.append(env_id)  # Add to available environments
                            print(f"✅ Environment created: {env_id}")
                except json.JSONDecodeError:
                    pass
            else:
                print(f"❌ Environment creation failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Environment creation error: {str(e)}")

    # @task(1)  # Equal weight - all APIs called simultaneously
    def update_test_case_status(self):
        """Update Test Case - Target: 1000 per second"""
        try:
            # Use created test case or fallback
            test_case_id = (random.choice(self.created_test_cases) if self.created_test_cases 
                           else "01K5EG16H06HS4H5TMA9V5XKAY")
            
            # Random test case data
            statuses = ["Verified", "Unverified", "Draft", "Deprecated"]
            priorities = ["High", "Medium", "Low", "Critical"]
            automation_statuses = ["Not Automated", "Automated", "To Be Automated"]
            
            status = random.choice(statuses)
            priority = random.choice(priorities)
            automation_status = random.choice(automation_statuses)
            
            # Generate random descriptions and preconditions
            descriptions = [
                "<p>Load test description for performance validation</p><div><br></div>",
                "<p>Automated test case for API endpoint validation</p><div><br></div>",
                "<p>Stress test scenario for system reliability</p><div><br></div>",
                "<p>Integration test for component interaction</p><div><br></div>",
                "<p>End-to-end test for user workflow validation</p><div><br></div>"
            ]
            
            preconditions = [
                "<p>System should be running and accessible</p><div><br></div>",
                "<p>Test environment should be properly configured</p><div><br></div>", 
                "<p>Database should be populated with test data</p><div><br></div>",
                "<p>Authentication credentials should be valid</p><div><br></div>",
                "<p>Network connectivity should be stable</p><div><br></div>"
            ]
            
            # Generate random test steps
            step_descriptions = [
                "<p>Open the application</p><div><br></div>",
                "<p>Navigate to the main dashboard</p><div><br></div>",
                "<p>Perform the test action</p><div><br></div>",
                "<p>Verify the expected result</p><div><br></div>",
                "<p>Clean up test data</p><div><br></div>"
            ]
            
            step_outcomes = [
                "<p>The application opens successfully and is ready for testing</p><div><br></div>",
                "<p>Dashboard loads correctly with all required elements</p><div><br></div>",
                "<p>Action completes successfully without errors</p><div><br></div>",
                "<p>Expected result is displayed correctly</p><div><br></div>",
                "<p>Test data is cleaned up successfully</p><div><br></div>"
            ]
            
            # Generate random step events
            step_events = []
            num_steps = random.randint(1, 3)
            for i in range(num_steps):
                step_id = f"custom-{uuid.uuid4()}"
                step_events.append({
                    "test_step_info_id": step_id,
                    "step_type": "step",
                    "operation": "ADD",
                    "description": random.choice(step_descriptions),
                    "outcome": random.choice(step_outcomes),
                    "attachments": []
                })
                
                # Sometimes add a MODIFY operation for the same step
                if random.choice([True, False]):
                    step_events.append({
                        "test_step_info_id": step_id,
                        "step_type": "step", 
                        "operation": "MODIFY",
                        "description": random.choice(step_descriptions),
                        "outcome": random.choice(step_outcomes),
                        "attachments": []
                    })
            
            # Create comprehensive test case update payload
            payload = {
                "id": test_case_id,
                "project_id": self.constant_project_id,
                "title": f"Load Test Case - {self.generate_unique_name('tc')}",
                "description": random.choice(descriptions),
                "type": "",
                "preconditions": random.choice(preconditions),
                "status": status,
                "priority": priority,
                "automation_status": automation_status,
                "external_id": f"TC-{random.randint(1, 9999)}",
                "attachments": [],
                "dynamic_fields": [],
                "tags": [f"loadtest_{random.randint(1000, 9999)}", "automated", "performance"],
                "commit_message": f"Updated test case - {time.strftime('%Y-%m-%d %H:%M:%S')}",
                "snapshot_id": "01K5EG16H0W73AGS67898H3MAG",
                "step_events": step_events,
                "override": True
            }
            
            # Use v2 API endpoint for test case updates
            response = self.client.put(
                f"{self.base_url}/api/v2/test-cases",
                json=payload,
                headers=self.headers,
                name="PUT_Update_Test_Case_V2"
            )
            
            if response.status_code in [200, 204]:
                print(f"✅ Test case updated: {status} - {priority}")
            else:
                print(f"❌ Test case update failed: HTTP {response.status_code}")
                
        except Exception as e:
            print(f"❌ Test case update error: {str(e)}")

    def on_stop(self):
        """Cleanup when user stops"""
        print(f"🛑 POST API User stopping...")
        print(f"📊 Created during session:")
        print(f"   - Projects: {len(self.created_projects)}")
        print(f"   - Folders: {len(self.created_folders)}")
        print(f"   - Test Cases: {len(self.created_test_cases)}")
        print(f"   - Test Runs: {len(self.created_test_runs)}")
        print(f"   - Milestones: {len(self.created_milestones)}")
        print(f"   - Environments: {len(self.created_environments)}")
        print(f"   - Datasets: {len(self.created_datasets)}")

# Custom event handlers for POST API monitoring
@events.request.add_listener
def post_request_handler(request_type, name, response_time, response_length, response, context, exception, start_time, url, **kwargs):
    """Custom request handler for POST API monitoring"""
    if request_type in ["POST", "PUT"]:
        if exception:
            print(f"❌ {request_type} {name} failed: {exception}")
        elif response and response.status_code in [200, 201, 204]:
            print(f"✅ {request_type} {name} success: {response_time}ms")
        else:
            print(f"⚠️ {request_type} {name} unexpected status: {response.status_code if response else 'No response'}")

# Throughput tracking for POST operations
post_operation_stats = {
    "project_creation": {"count": 0, "target": 200},
    "folder_creation": {"count": 0, "target": 200},
    "test_case_creation": {"count": 0, "target": 180},
    "test_run_creation": {"count": 0, "target": 160},
    "milestone_creation": {"count": 0, "target": 120},
    "environment_creation": {"count": 0, "target": 100},
    "dataset_creation": {"count": 0, "target": 100},
    "status_updates": {"count": 0, "target": 1000}
}

@events.request.add_listener
def track_post_throughput(request_type, name, response_time, response_length, response, context, exception, start_time, url, **kwargs):
    """Track POST operation throughput against targets"""
    if request_type in ["POST", "PUT"] and not exception and response and response.status_code in [200, 201, 204]:
        current_time = time.time()
        
        # Map request names to operation types
        operation_mapping = {
            "POST_Create_Project": "project_creation",
            "POST_Create_Folder": "folder_creation", 
            "POST_Create_Test_Cases": "test_case_creation",
            "POST_Create_Test_Run": "test_run_creation",
            "POST_Create_Milestone": "milestone_creation",
            "POST_Create_Environment": "environment_creation",
            "POST_Create_Dataset": "dataset_creation",
            "PUT_Update_Test_Case_V2": "status_updates"
        }
        
        operation = operation_mapping.get(name)
        if operation and operation in post_operation_stats:
            post_operation_stats[operation]["count"] += 1
            
            # Print throughput status every 10 successful operations
            if post_operation_stats[operation]["count"] % 10 == 0:
                count = post_operation_stats[operation]["count"]
                target = post_operation_stats[operation]["target"]
                percentage = (count / target) * 100 if target > 0 else 0
                print(f"📈 {operation}: {count} operations ({percentage:.1f}% of target {target})")

@events.test_start.add_listener
def on_post_test_start(environment, **kwargs):
    """Called when POST API test starts"""
    print("🚀 POST API Load Test Starting...")
    print("📊 Throughput Targets:")
    for operation, stats in post_operation_stats.items():
        print(f"   - {operation.replace('_', ' ').title()}: {stats['target']} per second")
    print("=" * 60)

@events.test_stop.add_listener
def on_post_test_stop(environment, **kwargs):
    """Called when POST API test stops"""
    print("🛑 POST API Load Test Complete!")
    print("📊 Final Throughput Results:")
    
    total_operations = 0
    for operation, stats in post_operation_stats.items():
        count = stats["count"]
        target = stats["target"]
        percentage = (count / target) * 100 if target > 0 else 0
        status = "✅" if percentage >= 80 else "⚠️" if percentage >= 50 else "❌"
        
        print(f"   {status} {operation.replace('_', ' ').title()}: {count}/{target} ({percentage:.1f}%)")
        total_operations += count
    
    print(f"\n🎯 Total POST Operations Completed: {total_operations}")
    print("=" * 60)
