# 🚀 Load Testing Application - Replit Deployment Guide

This guide will help you deploy and run the Load Testing Application on Replit.

## 📋 Prerequisites

- A Replit account
- Your LambdaTest API token
- Basic understanding of load testing concepts

## 🚀 Quick Start

### 1. Import to Replit

1. Go to [replit.com](https://replit.com) and sign in
2. Click "Create Repl"
3. Choose "Import from GitHub" or "Upload a file"
4. Upload your project files or clone from your repository

### 2. Configure Environment Variables

#### Option A: Using Replit Secrets (Recommended)
1. In your Repl, click on the "Tools" icon in the left sidebar
2. Select "Secrets"
3. Add the following secrets:
   - `API_TOKEN`: Your LambdaTest JWT token
   - `BASE_URL`: `https://test-manager-api.lambdatest.com`
   - `PROJECT_ID`: Your LambdaTest project ID
   - `FOLDER_ID`: Your LambdaTest folder ID
   - `TARGET_FOLDER_ID`: Your target folder ID

#### Option B: Using .env file
1. Create a `.env` file in your Repl
2. Add your configuration:
```env
API_TOKEN=your_jwt_token_here
BASE_URL=https://test-manager-api.lambdatest.com
PROJECT_ID=your_project_id
FOLDER_ID=your_folder_id
TARGET_FOLDER_ID=your_target_folder_id
```

### 3. Run the Application

1. Click the "Run" button in Replit
2. The application will automatically:
   - Install dependencies
   - Set up the environment
   - Start the Locust web interface

### 4. Access the Web Interface

- The web interface will be available at your Repl's URL
- You can also access it via the webview tab in Replit

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default Value |
|----------|-------------|---------------|
| `API_TOKEN` | Your LambdaTest JWT token | Required |
| `BASE_URL` | LambdaTest API base URL | `https://test-manager-api.lambdatest.com` |
| `PROJECT_ID` | Your LambdaTest project ID | Required |
| `FOLDER_ID` | Your LambdaTest folder ID | Required |
| `TARGET_FOLDER_ID` | Your target folder ID | Required |

### Load Testing Parameters

In the Locust web interface, you can configure:

- **Number of Users**: Total concurrent users to simulate
- **Spawn Rate**: How many users to add per second
- **Host**: The target API endpoint (auto-filled from BASE_URL)

## 📊 Using the Load Testing Application

### 1. Start a Test

1. Open the Locust web interface
2. Set the number of users and spawn rate
3. Click "Start swarming"

### 2. Monitor Results

- **Real-time Charts**: View response times and request rates
- **Statistics**: See success/failure rates and response times
- **Failures**: Check any failed requests and their details

### 3. Download Reports

- Click "Download Data" to get CSV reports
- Use "Download Report" for HTML reports

## 🛠️ Troubleshooting

### Common Issues

#### 1. Dependencies Not Installing
```bash
# Manually install in Replit shell
pip install locust requests python-dotenv
```

#### 2. API Token Issues
- Ensure your API token is valid and not expired
- Check that the token has the necessary permissions
- Verify the token is set in Replit Secrets or .env file

#### 3. Port Issues
- Replit automatically handles port forwarding
- The application uses port 8080 by default
- If you see port conflicts, check the Replit console

#### 4. Memory Issues
- Replit has memory limits for free accounts
- Reduce the number of concurrent users if you encounter memory issues
- Consider upgrading to a paid plan for higher limits

### Getting Help

1. Check the Replit console for error messages
2. Verify your environment variables are set correctly
3. Ensure your LambdaTest API token is valid
4. Check the Replit community forums

## 🔒 Security Notes

- Never commit your `.env` file to version control
- Use Replit Secrets for sensitive information
- Keep your API tokens secure and rotate them regularly
- Be mindful of rate limits when running load tests

## 📈 Performance Tips

- Start with a small number of users and gradually increase
- Monitor your Replit resource usage
- Use appropriate spawn rates to avoid overwhelming the target API
- Consider running tests during off-peak hours

## 🎯 Next Steps

After successfully deploying on Replit:

1. **Customize Tests**: Modify `locustfile.py` for your specific API endpoints
2. **Add Monitoring**: Integrate with external monitoring tools
3. **Scale Up**: Use Replit's paid features for larger load tests
4. **Automate**: Set up scheduled load tests

## 📚 Additional Resources

- [Locust Documentation](https://docs.locust.io/)
- [Replit Documentation](https://docs.replit.com/)
- [LambdaTest API Documentation](https://www.lambdatest.com/support/docs/)
- [Load Testing Best Practices](https://www.blazemeter.com/blog/load-testing-best-practices)

---

**Happy Load Testing! 🚀**

If you encounter any issues or have questions, feel free to check the troubleshooting section or reach out to the Replit community.
