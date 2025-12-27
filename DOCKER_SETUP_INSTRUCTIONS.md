# 🐳 Docker Setup and Build Instructions

## Step 1: Launch Docker Desktop
Docker Desktop has been installed but needs to be started:

1. **Open Docker Desktop**: 
   - Find "Docker Desktop" in your Applications folder
   - Double-click to launch it
   - Wait for the whale icon to appear in your menu bar

2. **Verify Docker is Running**:
   ```bash
   docker --version
   docker ps
   ```

## Step 2: Build and Run Your Container
Once Docker is running, execute these commands:

```bash
# Navigate to your project directory
cd /Users/user/Desktop/devsecops-mini-project

# Build the Docker image
docker build -t vulnerable-app .

# Run the container
docker run -d -p 8080:8080 --name vulnerable-app-container vulnerable-app

# Check if container is running
docker ps

# View container logs
docker logs vulnerable-app-container

# Test the application
curl http://localhost:8080
curl "http://localhost:8080?name=<script>alert('XSS')</script>"
```

## Step 3: DevSecOps Security Testing
Your containerized app is ready for security testing:

```bash
# Check for hardcoded secrets (simulating Gitleaks)
grep -r "SECRET\|PASSWORD\|API_KEY" /Users/user/Desktop/devsecops-mini-project/

# The vulnerable app is running at http://localhost:8080
# Ready for OWASP ZAP and other security scans
```

## Step 4: Container Management
```bash
# Stop the container
docker stop vulnerable-app-container

# Remove the container
docker rm vulnerable-app-container

# Remove the image
docker rmi vulnerable-app
```

## Alternative: Use the Automated Script
Run the provided script for automated setup:
```bash
chmod +x docker_build_and_run.sh
./docker_build_and_run.sh
```

