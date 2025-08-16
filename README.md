# LambdaTest API Load Testing with Locust

This project implements comprehensive load testing for the LambdaTest Test Manager API using Python Locust. It tests all the major API endpoints including GET operations and bulk operations.

## 🚀 Features

- **Comprehensive API Coverage**: Tests all 5 main API endpoints from your specification
- **Realistic Load Simulation**: Simulates real user behavior with proper delays
- **Detailed Metrics**: Tracks response times, success rates, and failure reasons
- **Multiple Report Formats**: Generates HTML and CSV reports
- **Environment Configuration**: Easy configuration via environment variables
- **Error Handling**: Robust error handling and validation

## 📋 API Endpoints Tested

1. **GET Projects** - `/api/v1/tms/projects` (Priority: High)
2. **GET Folder** - `/api/v1/folder/entity/{folder_id}` (Priority: High)
3. **GET Test Cases** - `/api/v1/projects/{project_id}/test-cases?filter[path]=true&all=false` (Priority: High)
4. **GET Test Cases for Test Run** - `/api/v1/projects/{project_id}/test-cases?filter[path]=true&filter[is_auteur_generated]=false&filter[sort_order]=desc` (Priority: High)
5. **GET Test Runs** - `/api/v1/projects/{project_id}/test-runs` (Priority: High)
6. **GET Test Runs Milestone** - `/api/v1/projects/01JTZ92DMSBHDR61ENRSQE9022/test-runs` (Priority: High)
7. **GET Test Runs Detailed Execution** - `/api/v1/projects/01JTZ92DMSBHDR61ENRSQE9022/test-runs?per_page=50` (Priority: High)
8. **GET Datasets** - `/api/v1/project/01JTZ92DMSBHDR61ENRSQE9022/datasets` (Priority: High)
9. **GET Project Details** - `/api/v1/tms/projects/{project_id}` (Priority: Low)
10. **GET Folder Contents** - `/api/v1/folder/{folder_id}/contents` (Priority: Low)

## 🛠️ Installation

### Prerequisites
- Python 3.7+
- pip

### Setup
1. **Clone or download the project files**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Copy the example file
   cp env_example.txt .env
   
   # Edit .env with your actual values
   nano .env
   ```

4. **Set your API token**
   ```bash
   # In your .env file, replace:
   API_TOKEN=your_jwt_token_here
   
   # With your actual JWT token from the curl commands
   API_TOKEN=eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIs...
   ```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `API_TOKEN` | Your LambdaTest JWT token | Required |
| `BASE_URL` | API base URL | `https://test-manager-api.lambdatest.com` |
| `PROJECT_ID` | Default project ID | `01K20J9H8K25XH8XG42NHBGBYS` |
| `FOLDER_ID` | Default folder ID | `01K20J9H8K25XH8XG42NHBGBYS` |
| `TARGET_FOLDER_ID` | Target folder for bulk operations | `01K2S3RBZMSPXTW0K69AVTQR8N` |
| `USERS` | Number of concurrent users | `10` |
| `SPAWN_RATE` | Users spawned per second | `2` |
| `RUNTIME` | Test duration in seconds | `60` |

## 🚀 Usage

### Quick Start
```bash
# Run with default settings
python run_load_test.py
```

### Manual Locust Commands
```bash
# Run with web UI
locust -f locustfile.py --host=https://test-manager-api.lambdatest.com

# Run headless with custom parameters
locust -f locustfile.py \
  --host=https://test-manager-api.lambdatest.com \
  --users=20 \
  --spawn-rate=5 \
  --run-time=120s \
  --headless \
  --html=report.html \
  --csv=results
```

### Custom Load Test Scenarios

#### Light Load Test
```bash
export USERS=5
export SPAWN_RATE=1
export RUNTIME=30
python run_load_test.py
```

#### Heavy Load Test
```bash
export USERS=50
export SPAWN_RATE=10
export RUNTIME=300
python run_load_test.py
```

#### Stress Test
```bash
export USERS=100
export SPAWN_RATE=20
export RUNTIME=600
python run_load_test.py
```

## 📊 Understanding Results

### Metrics Tracked
- **Response Time**: Average, median, 95th percentile
- **Request Rate**: Requests per second
- **Success Rate**: Percentage of successful requests
- **Failure Rate**: Percentage of failed requests
- **Error Details**: Specific failure reasons

### Report Files Generated
- `load_test_report.html` - Comprehensive HTML report
- `load_test_results.csv` - Overall statistics
- `load_test_results_stats.csv` - Detailed endpoint statistics
- `load_test_results_stats_history.csv` - Time-series data

## 🔍 Monitoring During Test

### Real-time Metrics
```bash
# Run with web UI for real-time monitoring
locust -f locustfile.py --host=https://test-manager-api.lambdatest.com

# Open browser to http://localhost:8089
```

### Key Performance Indicators
- **Response Time**: Should be under 2 seconds for most endpoints
- **Success Rate**: Should be above 95%
- **Error Rate**: Should be below 5%
- **Throughput**: Requests per second

## 🚨 Troubleshooting

### Common Issues

#### 1. API Token Error
```
❌ Error: API_TOKEN not found in environment variables
```
**Solution**: Check your `.env` file and ensure `API_TOKEN` is set correctly.

#### 2. Import Error
```
ModuleNotFoundError: No module named 'locust'
```
**Solution**: Install dependencies with `pip install -r requirements.txt`

#### 3. Permission Denied
```
PermissionError: [Errno 13] Permission denied
```
**Solution**: Ensure you have write permissions in the current directory.

#### 4. High Failure Rate
**Possible Causes**:
- Invalid API token
- Rate limiting from API
- Network connectivity issues
- Invalid project/folder IDs

**Solutions**:
- Verify API token validity
- Reduce user count and spawn rate
- Check network connectivity
- Verify project and folder IDs

### Debug Mode
```bash
# Run with verbose logging
locust -f locustfile.py --loglevel=DEBUG
```

## 📈 Performance Tuning

### Optimizing Load Test Parameters

#### For API Performance Testing
```bash
export USERS=10
export SPAWN_RATE=2
export RUNTIME=60
```

#### For Stress Testing
```bash
export USERS=100
export SPAWN_RATE=10
export RUNTIME=300
```

#### For Endurance Testing
```bash
export USERS=20
export SPAWN_RATE=1
export RUNTIME=3600
```

## 🔒 Security Notes

- **Never commit your `.env` file** to version control
- **Keep your API token secure** and rotate it regularly
- **Monitor API usage** to avoid hitting rate limits
- **Use appropriate user counts** to avoid overwhelming the API

## 📚 Additional Resources

- [Locust Documentation](https://docs.locust.io/)
- [LambdaTest API Documentation](https://www.lambdatest.com/support/docs/)
- [Load Testing Best Practices](https://docs.locust.io/en/stable/what-is-locust.html)

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this load testing solution.

## 📄 License

This project is provided as-is for educational and testing purposes.
