#!/bin/bash

# VSCode Docker Extension Compatibility Fix Script
# This script provides various solutions to fix the Docker extension compatibility issue

echo "🔧 VSCode Docker Extension Compatibility Fix"
echo "============================================"

# Solution 1: Direct VSCode extension installation commands
echo "📋 SOLUTION 1: Try these commands in your terminal:"
echo "----------------------------------------"
echo "# Install latest Docker extension"
echo "code --install-extension ms-azuretools.vscode-containers"
echo ""
echo "# Or install specific version compatible with VSCode 1.93.1"
echo "code --install-extension ms-azuretools.vscode-containers@1.29.0"
echo ""

# Solution 2: Manual steps
echo "📋 SOLUTION 2: Manual steps in VSCode:"
echo "---------------------------------------"
echo "1. Open VSCode (Ctrl/Cmd + Shift + X for Extensions)"
echo "2. Search for 'Docker' in extensions"
echo "3. Uninstall any existing Docker extension"
echo "4. Install 'Docker' by Microsoft (should be v1.29.0+)"
echo "5. Restart VSCode"
echo ""

# Solution 3: Alternative approach
echo "📋 SOLUTION 3: If above doesn't work:"
echo "-------------------------------------"
echo "1. Go to VS Code Extensions (Ctrl/Cmd + Shift + X)"
echo "2. Search 'Docker'"
echo "3. Click on Docker extension → dropdown arrow → 'Install Another Version'"
echo "4. Select version 1.29.0 or later"
echo "5. Install and restart VSCode"
echo ""

# Solution 4: Update VSCode
echo "📋 SOLUTION 4: Update VSCode to latest version:"
echo "-----------------------------------------------"
echo "1. Help → Check for Updates"
echo "2. Update to latest VSCode version"
echo "3. Then try installing Docker extension again"
echo ""

# Alternative Docker usage for DevSecOps project
echo "🐳 ALTERNATIVE: Use Docker CLI for your project:"
echo "-----------------------------------------------"
echo "# Check if Docker is running"
echo "docker version"
echo ""
echo "# Build your vulnerable app"
echo "docker build -t vulnerable-app ."
echo ""
echo "# Run the app for testing"
echo "docker run -d -p 8080:8080 vulnerable-app"
echo ""
echo "# Check running containers"
echo "docker ps"
echo ""
echo "# View app logs"
echo "docker logs <container_id>"
echo ""

echo "✅ Choose the solution that works best for your setup!"
echo "📄 For detailed instructions, see: VSCODE_EXTENSION_FIX.md"
