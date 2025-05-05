# Deployment Guide for Quantum Computational Research Platform

This guide provides step-by-step instructions for deploying the Quantum Computational Research Platform on Replit.

## Prerequisites

- A Replit account
- The Quantum Computational Research Platform codebase
- XAI_API_KEY environment secret configured (if using Grok integration features)

## Deployment Steps

### 1. Prepare for Deployment

Before deploying, ensure that:

- All training buttons are properly disabled (TRAINING_COMPLETED = True)
- The build script (build.sh) is executable
- The deployment configuration script has been run:
  ```bash
  python replit_deploy_config.py
  ```

### 2. Deploy on Replit

1. Click the **Deploy** button in the Replit interface
2. Choose deployment settings:
   - Deployment target: autoscale
   - Build command: `./build.sh`
   - Run command: `streamlit run main.py --server.port=5000 --server.address=0.0.0.0 --server.headless true --server.enableCORS=false --server.enableXsrfProtection=false`

3. Click **Deploy** to start the deployment process

### 3. Verify Deployment

Once deployed, verify that:

- The application is accessible at the provided URL
- The training buttons are disabled as expected
- The Grok integration is working properly (if configured)
- All simulations and visualizations are functioning correctly

### 4. Troubleshooting

If deployment fails:

1. Check the deployment logs for specific error messages
2. Ensure that the build script (build.sh) is executable
3. Verify that all necessary deployment files are present:
   - .replit.deploy
   - Procfile
   - runtime.txt
   - deployment_config.json

4. Run the deployment configuration script again:
   ```bash
   python replit_deploy_config.py
   ```

5. If issues persist, try manually creating the deployment with:
   ```bash
   ./build.sh
   streamlit run main.py
   ```

### 5. Environment Variables

The following environment variables are set during deployment:

- DEPLOYMENT_MODE: "production"
- TRAINING_COMPLETED: "true"
- PORT: "5000"

If needed, additional environment variables can be configured in the Replit Secrets tab.