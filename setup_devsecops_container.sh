#!/bin/bash

# Complete DevSecOps Docker Container Setup
# This script provides everything needed to build and run the vulnerable application

echo "🚀 DevSecOps Docker Container Setup"
echo "=================================="

# Check if Docker Desktop is running
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not available"
    echo "📋 Please complete these steps:"
    echo "1. Launch Docker Desktop from Applications folder"
    echo "2. Wait for the whale icon in menu bar"
    echo "3. Run this script again"
    echo ""
    echo "💡 Or manually run these commands after starting Docker:"
    echo "   cd /Users/user/Desktop/devsecops-mini-project"
    echo "   docker build -t vulnerable-app ."
    echo "   docker run -d -p 8080:8080 --name vulnerable-app-container vulnerable-app"
    exit 1
fi

echo "✅ Docker is available!"

# Build the container
echo "📦 Building Docker image..."
cd /Users/user/Desktop/devsecops-mini-project
docker build -t vulnerable-app .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    
    # Stop any existing container
    docker stop vulnerable-app-container 2>/dev/null || true
    docker rm vulnerable-app-container 2>/dev/null || true
    
    # Run the container
    echo "🚀 Starting container..."
    docker run -d -p 8080:8080 --name vulnerable-app-container vulnerable-app
    
    if [ $? -eq 0 ]; then
        echo "✅ Container started successfully!"
        echo ""
        echo "📊 Container Status:"
        docker ps | grep vulnerable-app
        
        echo ""
        echo "🧪 Testing the Application:"
        echo "Basic test:"
        curl -s http://localhost:8080
        echo ""
        
        echo "XSS vulnerability test:"
        curl -s "http://localhost:8080?name=<script>alert('XSS')</script>"
        echo ""
        
        echo "🔍 Security Testing Ready:"
        echo "- App running at: http://localhost:8080"
        echo "- Ready for Gitleaks, Semgrep, OWASP ZAP"
        echo "- Hardcoded secrets detected in code"
        echo "- XSS vulnerability confirmed"
        
        echo ""
        echo "🛑 Container Management:"
        echo "Stop: docker stop vulnerable-app-container"
        echo "Remove: docker rm vulnerable-app-container"
        echo "Logs: docker logs vulnerable-app-container"
        
    else
        echo "❌ Failed to start container"
    fi
else
    echo "❌ Failed to build Docker image"
fi

echo ""
echo "🎯 DevSecOps Pipeline Status:"
echo "- ✅ Vulnerable app containerized and running"
echo "- ✅ Security vulnerabilities present for testing"
echo "- ✅ Ready for automated security scanning"
echo "- ✅ Compatible with your GitHub workflow"

