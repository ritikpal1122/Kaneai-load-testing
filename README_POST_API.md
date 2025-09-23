# 🚀 POST API Load Testing for LambdaTest Test Manager

This directory contains comprehensive POST API load testing tools specifically designed for high-throughput testing of LambdaTest Test Manager's creation and update operations.

## 📋 Overview

The POST API load testing suite targets the following high-throughput operations:

| Operation | Target Throughput | Description |
|-----------|------------------|-------------|
| **Project Creation** | 200+ ops/sec | Create new test projects |
| **Folder Creation** | 200+ ops/sec | Create folders within projects |
| **Test Case Creation** | 180+ ops/sec | Create test cases (3 per request) |
| **Test Run Creation** | 160+ ops/sec | Create and update test runs |
| **Status Updates** | 1000+ ops/sec | Update test case execution status |
| **Environment Creation** | 100+ ops/sec | Create test environments |
| **Milestone Creation** | 120+ ops/sec | Create project milestones |

## 🛠️ Files Overview

### Core Files
- **`post_locustfile.py`** - Main Locust test file with all POST operations
- **`run_post_load_test.py`** - Script to run POST load tests with configuration
- **`post_load_scenarios.py`** - Different load testing scenarios and configurations
- **`env_post_example.txt`** - Environment variable template

### Supporting Files
- **`post_load_ftest.txt`** - Original curl commands for reference
- **`requirements.txt`** - Python dependencies

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Copy environment template
cp env_post_example.txt .env

# Edit with your API token
nano .env
```

Set your API token in `.env`:
```bash
API_TOKEN=your_actual_jwt_token_here
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Load Test

```bash
# Quick test with default settings (10 users, 5 spawn rate, 300 seconds)
python3 run_post_load_test.py

# Or with custom settings
export POST_USERS=15
export POST_SPAWN_RATE=5
export POST_RUNTIME=600
python3 run_post_load_test.py
```

### 4. Interactive Web UI

```bash
# Start web interface for real-time control
python3 run_post_load_test.py --web

# Then open http://localhost:8089 in your browser
```

## 📊 Load Testing Scenarios

### Scenario 1: Light Load (Initial Testing)
```bash
export POST_USERS=3
export POST_SPAWN_RATE=1
export POST_RUNTIME=120
python3 run_post_load_test.py
```

### Scenario 2: Medium Load (Realistic Usage)
```bash
export POST_USERS=8
export POST_SPAWN_RATE=2
export POST_RUNTIME=600
python3 run_post_load_test.py
```

### Scenario 3: Heavy Load (Performance Testing)
```bash
export POST_USERS=15
export POST_SPAWN_RATE=5
export POST_RUNTIME=300
python3 run_post_load_test.py
```

### Scenario 4: Stress Load (Breaking Point)
```bash
export POST_USERS=25
export POST_SPAWN_RATE=10
export POST_RUNTIME=180
python3 run_post_load_test.py
```

## 🎯 Expected Results

### Throughput Calculations

With **10 users** at **200 req/sec each** (default configuration):

| Operation | Task Weight | Expected Rate | Target Rate | Status |
|-----------|-------------|---------------|-------------|---------|
| Project Creation | 10 | ~204/sec | 200/sec | ✅ |
| Folder Creation | 10 | ~204/sec | 200/sec | ✅ |
| Test Case Creation | 9 | ~184/sec | 180/sec | ✅ |
| Test Run Creation | 8 | ~163/sec | 160/sec | ✅ |
| Status Updates | 50 | ~1020/sec | 1000/sec | ✅ |
| Environment Creation | 5 | ~102/sec | 100/sec | ✅ |
| Milestone Creation | 6 | ~122/sec | 120/sec | ✅ |

**Total Expected: ~2000 operations/second**

### Resource Creation (per 5-minute test)

- **Projects**: ~61,200 created
- **Folders**: ~61,200 created  
- **Test Cases**: ~165,600 created (55,200 requests × 3 cases each)
- **Test Runs**: ~48,900 created
- **Status Updates**: ~306,000 processed
- **Environments**: ~30,600 created
- **Milestones**: ~36,600 created

## 📈 Monitoring and Reports

### Real-Time Monitoring

During the test, you'll see real-time output like:
```
✅ Project created: 01K5EXAMPLE123
✅ Folder created: 01K5FOLDER456
✅ 3 Test cases created
📈 project_creation: 200 operations (100.0% of target 200)
📈 status_updates: 1050 operations (105.0% of target 1000)
```

### Generated Reports

After each test run, you'll get:
- **HTML Report**: `post_load_test_report_TIMESTAMP.html`
- **CSV Stats**: `post_load_test_results_TIMESTAMP_stats.csv`
- **CSV History**: `post_load_test_results_TIMESTAMP_stats_history.csv`
- **CSV Failures**: `post_load_test_results_TIMESTAMP_failures.csv`

### Key Metrics to Monitor

1. **Throughput**: Operations per second for each endpoint
2. **Response Times**: 95th percentile should be < 2000ms
3. **Success Rate**: Should be > 95%
4. **Error Rate**: Should be < 5%
5. **Resource Creation**: Count of successfully created resources

## 🔧 Configuration Options

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `POST_USERS` | 10 | Number of concurrent users |
| `POST_SPAWN_RATE` | 5 | Users spawned per second |
| `POST_RUNTIME` | 300 | Test duration in seconds |
| `POST_AUTO_START` | false | Skip confirmation prompt |
| `API_TOKEN` | - | LambdaTest JWT token (required) |
| `BASE_URL` | https://test-manager-api.lambdatest.com | API base URL |
| `PROJECT_ID` | - | Fallback project ID |
| `FOLDER_ID` | - | Fallback folder ID |

### Task Weight Customization

Edit `post_locustfile.py` to adjust operation frequency:

```python
@task(10)  # Project creation weight
@task(10)  # Folder creation weight
@task(9)   # Test case creation weight
@task(8)   # Test run creation weight
@task(50)  # Status updates weight (highest)
@task(5)   # Environment creation weight
@task(6)   # Milestone creation weight
```

Higher weights = more frequent execution.

## 🚨 Troubleshooting

### Common Issues

#### 1. Authentication Errors
```
❌ HTTP 401 Unauthorized
```
**Solution**: Check your API token in `.env` file

#### 2. Rate Limiting
```
❌ HTTP 429 Too Many Requests
```
**Solutions**:
- Reduce `POST_USERS` or `POST_SPAWN_RATE`
- Increase `POST_RUNTIME` to spread load
- Contact LambdaTest for rate limit increases

#### 3. Low Throughput
```
⚠️ project_creation: 50 operations (25.0% of target 200)
```
**Solutions**:
- Increase `POST_USERS`
- Check for API rate limiting
- Verify network connectivity
- Monitor system resources

#### 4. High Error Rate
```
❌ Status update failed: HTTP 404
```
**Solutions**:
- Ensure test case creation succeeds before status updates
- Check API token permissions
- Verify resource IDs are valid

#### 5. Dependency Issues
```
❌ Test run creation failed: Missing test case
```
**Solutions**:
- Let the test create resources dynamically (recommended)
- Set fallback IDs in environment variables
- Check resource creation success rates

### Debug Mode

```bash
# Run with detailed logging
locust -f post_locustfile.py --loglevel=DEBUG --host=https://test-manager-api.lambdatest.com
```

## 🔒 Security Best Practices

1. **Never commit `.env` files** to version control
2. **Rotate API tokens regularly**
3. **Use appropriate user counts** to avoid overwhelming the API
4. **Monitor API usage** against your quotas
5. **Test in non-production environments** first

## 📚 Advanced Usage

### Custom Load Profiles

Edit `post_locustfile.py` to create custom load profiles:

```python
# For high status update testing
wait_time = constant_throughput(500)  # 500 req/sec per user

# Task weights for status update focus
@task(2)   # Reduce creation operations
@task(2)
@task(2)
@task(2)
@task(100) # Maximize status updates
```

### Distributed Testing

```bash
# Master node
locust -f post_locustfile.py --master --host=https://test-manager-api.lambdatest.com

# Worker nodes (run on multiple machines)
locust -f post_locustfile.py --worker --master-host=master-ip
```

### CI/CD Integration

```bash
# Automated testing
export POST_AUTO_START=true
export POST_USERS=5
export POST_RUNTIME=60
python3 run_post_load_test.py

# Check exit code
if [ $? -eq 0 ]; then
    echo "✅ POST API load test passed"
else
    echo "❌ POST API load test failed"
    exit 1
fi
```

## 📞 Support

For issues specific to:
- **LambdaTest API**: Contact LambdaTest support
- **Load testing setup**: Check the troubleshooting section
- **Performance tuning**: Review the scenarios documentation

## 🤝 Contributing

To improve the POST API load testing:

1. **Add new operations**: Extend `post_locustfile.py` with new endpoints
2. **Optimize scenarios**: Update `post_load_scenarios.py` with better configurations
3. **Improve monitoring**: Enhance real-time feedback and reporting
4. **Add validations**: Include more thorough response validation

---

**Happy Load Testing! 🚀**

This POST API load testing suite is designed to help you validate the performance and scalability of LambdaTest Test Manager's creation and update operations under high load conditions.
