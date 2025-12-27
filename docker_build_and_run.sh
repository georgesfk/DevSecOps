#!/bin/bash

# Docker Build and Run Script for DevSecOps Vulnerable Application
echo "🐳 Building and Running Docker Container for DevSecOps Application"
echo "================================================================="

# Change to project directory
cd /Users/user/Desktop/devsecops-mini-project

echo "📦 Building Docker image..."
docker build -t vulnerable-app .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    
    echo "🚀 Running container..."
    docker run -d -p 8080:8080 --name vulnerable-app-container vulnerable-app
    
    if [ $? -eq 0 ]; then
        echo "✅ Container started successfully!"
        echo ""
        echo "🔍 Container Status:"
        docker ps | grep vulnerable-app
        
        echo ""
        echo "📊 Container Logs:"
        docker logs vulnerable-app-container
        
        echo ""
        echo "🧪 Testing the Application:"
        echo "Testing with curl..."
        curl -s http://localhost:8080
        echo ""
        
        echo "🛡️  Security Testing:"
        echo "Testing XSS vulnerability..."
        curl -s "http://localhost:8080?name=<script>alert('XSS')</script>"
        echo ""
        
        echo "✅ Application is running and ready for DevSecOps testing!"
        echo "📍 Access the app at: http://localhost:8080"
        echo "🛑 To stop: docker stop vulnerable-app-container"
        echo "🗑️  To remove: docker rm vulnerable-app-container"
        
    else
        echo "❌ Failed to start container"
    fi
else
    echo "❌ Failed to build Docker image"
    echo "💡 Make sure Docker Desktop is running before executing this script"
fi

