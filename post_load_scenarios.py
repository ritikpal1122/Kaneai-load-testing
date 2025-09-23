#!/usr/bin/env python3
"""
POST API Load Test Scenarios for LambdaTest Test Manager API
Different configurations to achieve specific throughput targets
"""

# ============================================================================
# SCENARIO 1: HIGH-THROUGHPUT CREATION (Target: 200+ ops/sec)
# ============================================================================
"""
Use this scenario for testing maximum POST operation throughput:

# In post_locustfile.py, ensure this line:
wait_time = constant_throughput(200)  # 200 requests per second per user

# Web UI Settings:
# - Number of users: 5-10
# - Spawn rate: 2-5
# - Runtime: 300 seconds (5 minutes)

# Expected Results:
# - Project Creation: 200+ per second
# - Folder Creation: 200+ per second  
# - Test Case Creation: 180+ per second
# - Test Run Creation: 160+ per second
# - Status Updates: 1000+ per second

# Command:
export POST_USERS=10
export POST_SPAWN_RATE=5
export POST_RUNTIME=300
python3 run_post_load_test.py
"""

# ============================================================================
# SCENARIO 2: SUSTAINED CREATION (Target: 100-150 ops/sec)
# ============================================================================
"""
Use this scenario for sustained POST operations over longer periods:

# In post_locustfile.py, change this line:
wait_time = constant_throughput(100)  # 100 requests per second per user

# Web UI Settings:
# - Number of users: 8-12
# - Spawn rate: 2
# - Runtime: 1800 seconds (30 minutes)

# Expected Results:
# - Project Creation: 100-150 per second
# - Folder Creation: 100-150 per second
# - Test Case Creation: 90-135 per second
# - Test Run Creation: 80-120 per second
# - Status Updates: 500-750 per second

# Command:
export POST_USERS=12
export POST_SPAWN_RATE=2
export POST_RUNTIME=1800
python3 run_post_load_test.py
"""

# ============================================================================
# SCENARIO 3: STRESS TEST (Maximum Load)
# ============================================================================
"""
Use this scenario to test system limits with aggressive POST operations:

# In post_locustfile.py, change this line:
wait_time = constant_throughput(500)  # 500 requests per second per user

# Web UI Settings:
# - Number of users: 20
# - Spawn rate: 10
# - Runtime: 180 seconds (3 minutes)

# Expected Results:
# - Very high API load
# - May trigger rate limiting
# - Useful for finding breaking points

# Command:
export POST_USERS=20
export POST_SPAWN_RATE=10
export POST_RUNTIME=180
python3 run_post_load_test.py
"""

# ============================================================================
# SCENARIO 4: REALISTIC WORKFLOW (Mixed Operations)
# ============================================================================
"""
Use this scenario to simulate realistic user behavior with mixed operations:

# In post_locustfile.py, change this line:
wait_time = between(1, 5)  # 1-5 seconds between requests (realistic user behavior)

# Web UI Settings:
# - Number of users: 15
# - Spawn rate: 3
# - Runtime: 900 seconds (15 minutes)

# Expected Results:
# - More realistic API usage patterns
# - Lower but sustained throughput
# - Better representation of actual user load

# Command:
export POST_USERS=15
export POST_SPAWN_RATE=3
export POST_RUNTIME=900
python3 run_post_load_test.py
"""

# ============================================================================
# SCENARIO 5: BULK OPERATIONS FOCUS (Test Case Heavy)
# ============================================================================
"""
Use this scenario to focus on test case creation and status updates:

# In post_locustfile.py, modify task weights:
# @task(5)   # Reduce project creation weight
# @task(5)   # Reduce folder creation weight  
# @task(20)  # Increase test case creation weight
# @task(10)  # Moderate test run creation
# @task(100) # Maximum status update weight

# Web UI Settings:
# - Number of users: 10
# - Spawn rate: 5
# - Runtime: 600 seconds (10 minutes)

# Expected Results:
# - High test case creation rate
# - Very high status update rate (1000+/sec target)
# - Moderate other operations

# Command:
export POST_USERS=10
export POST_SPAWN_RATE=5
export POST_RUNTIME=600
python3 run_post_load_test.py
"""

# ============================================================================
# SCENARIO 6: ENVIRONMENT CREATION FOCUS
# ============================================================================
"""
Use this scenario to test environment creation specifically:

# In post_locustfile.py, modify task weights:
# @task(2)   # Reduce project creation weight
# @task(2)   # Reduce folder creation weight
# @task(2)   # Reduce test case creation weight
# @task(2)   # Reduce test run creation weight
# @task(20)  # High environment creation weight
# @task(10)  # Moderate status updates

# Web UI Settings:
# - Number of users: 8
# - Spawn rate: 2
# - Runtime: 600 seconds (10 minutes)

# Expected Results:
# - High environment creation rate
# - Tests browser/OS configuration generation
# - Builds up environment ID pool for test runs

# Command:
export POST_USERS=8
export POST_SPAWN_RATE=2
export POST_RUNTIME=600
python3 run_post_load_test.py
"""

# ============================================================================
# THROUGHPUT CALCULATION FORMULAS
# ============================================================================
"""
For POST operations with constant_throughput:

Target Throughput = Users × Requests_Per_Second_Per_User × Task_Weight_Ratio

Example 1 (High Throughput - Project Creation):
- Users: 10
- Throughput per user: 200 req/sec
- Task weight: 10 out of total ~98 (10+10+9+8+6+5+50)
- Expected project creation rate: 10 × 200 × (10/98) ≈ 204 projects/sec

Example 2 (Status Updates):
- Users: 10  
- Throughput per user: 200 req/sec
- Task weight: 50 out of total ~98
- Expected status update rate: 10 × 200 × (50/98) ≈ 1020 updates/sec

Total Expected Throughput:
- With 10 users at 200 req/sec each = 2000 total operations/sec
"""

# ============================================================================
# CONFIGURATION TEMPLATES
# ============================================================================

# Light Load (Good for initial testing)
LIGHT_LOAD_CONFIG = {
    "users": 3,
    "spawn_rate": 1,
    "runtime": 120,
    "throughput_per_user": 50,
    "description": "Light load for initial testing and validation"
}

# Medium Load (Realistic usage)
MEDIUM_LOAD_CONFIG = {
    "users": 8,
    "spawn_rate": 2,
    "runtime": 600,
    "throughput_per_user": 100,
    "description": "Medium load simulating realistic API usage"
}

# Heavy Load (Performance testing)
HEAVY_LOAD_CONFIG = {
    "users": 15,
    "spawn_rate": 5,
    "runtime": 300,
    "throughput_per_user": 200,
    "description": "Heavy load for performance and capacity testing"
}

# Stress Load (Breaking point testing)
STRESS_LOAD_CONFIG = {
    "users": 25,
    "spawn_rate": 10,
    "runtime": 180,
    "throughput_per_user": 300,
    "description": "Stress load to find system breaking points"
}

# ============================================================================
# MONITORING AND SUCCESS CRITERIA
# ============================================================================
"""
Key Performance Indicators (KPIs) for POST operations:

1. THROUGHPUT TARGETS:
   ✅ Project Creation: ≥ 200 operations/second
   ✅ Folder Creation: ≥ 200 operations/second
   ✅ Test Case Creation: ≥ 180 operations/second (with 3 cases per request)
   ✅ Test Run Creation: ≥ 160 operations/second
   ✅ Status Updates: ≥ 1000 operations/second
   ✅ Environment Creation: ≥ 100 operations/second
   ✅ Milestone Creation: ≥ 120 operations/second

2. RESPONSE TIME TARGETS:
   ✅ 95% of requests: < 2000ms
   ✅ 99% of requests: < 5000ms
   ✅ Average response time: < 1000ms

3. SUCCESS RATE TARGETS:
   ✅ Overall success rate: ≥ 95%
   ✅ Error rate: ≤ 5%
   ✅ No timeout errors: < 1%

4. RESOURCE CREATION TARGETS (per minute):
   ✅ Projects: 12,000+ created
   ✅ Folders: 12,000+ created
   ✅ Test Cases: 32,400+ created (10,800 requests × 3 cases each)
   ✅ Test Runs: 9,600+ created
   ✅ Status Updates: 60,000+ processed
"""

# ============================================================================
# QUICK START COMMANDS
# ============================================================================
"""
# 1. LIGHT LOAD TEST (Initial validation)
export POST_USERS=3
export POST_SPAWN_RATE=1
export POST_RUNTIME=120
python3 run_post_load_test.py

# 2. MEDIUM LOAD TEST (Realistic usage)
export POST_USERS=8
export POST_SPAWN_RATE=2
export POST_RUNTIME=600
python3 run_post_load_test.py

# 3. HEAVY LOAD TEST (Performance testing)
export POST_USERS=15
export POST_SPAWN_RATE=5
export POST_RUNTIME=300
python3 run_post_load_test.py

# 4. STRESS TEST (Breaking point)
export POST_USERS=25
export POST_SPAWN_RATE=10
export POST_RUNTIME=180
python3 run_post_load_test.py

# 5. WEB UI (Interactive control)
locust -f post_locustfile.py --host=https://test-manager-api.lambdatest.com
# Then configure in browser at http://localhost:8089

# 6. FOCUS ON SPECIFIC OPERATIONS
# Edit task weights in post_locustfile.py:
# - Increase @task(weight) for operations you want to test more
# - Decrease weights for operations to test less
"""

# ============================================================================
# TROUBLESHOOTING SCENARIOS
# ============================================================================
"""
COMMON ISSUES AND SOLUTIONS:

1. LOW THROUGHPUT:
   Problem: Not reaching target operations/second
   Solutions:
   - Increase number of users
   - Increase throughput per user in wait_time
   - Check for rate limiting responses
   - Verify API token validity

2. HIGH ERROR RATE:
   Problem: Many failed requests
   Solutions:
   - Reduce user count or spawn rate
   - Check API token permissions
   - Verify request payload format
   - Monitor for dependent resource creation

3. RESOURCE DEPENDENCIES:
   Problem: Test runs failing due to missing test cases
   Solutions:
   - Ensure test case creation runs before test run creation
   - Use fallback IDs from environment variables
   - Check resource creation success rates

4. MEMORY ISSUES:
   Problem: Client running out of memory
   Solutions:
   - Reduce user count
   - Clear created resource lists periodically
   - Run shorter test durations
   - Use multiple smaller test sessions

5. RATE LIMITING:
   Problem: API returning 429 Too Many Requests
   Solutions:
   - Reduce throughput per user
   - Implement exponential backoff
   - Spread load across longer time periods
   - Contact API provider for rate limit increase
"""
