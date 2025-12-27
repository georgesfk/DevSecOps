# VSCode Extension Compatibility Fix

## Problem
Can't install 'ms-azuretools.vscode-containers' extension because it is not compatible with VSCode version 1.93.1.

## Solutions

### Solution 1: Update Extension to Latest Version
The most likely solution is to install the latest compatible version of the Docker extension:

1. **Open VSCode Extensions** (Ctrl+Shift+X)
2. **Search for "Docker"** 
3. **Uninstall existing Docker extension** if installed
4. **Install the latest Docker extension** by Microsoft (publisher: Microsoft)
   - Current compatible version should be v1.29.0 or later for VSCode 1.93.1

### Solution 2: Install Specific Compatible Version
If the latest version still doesn't work, install a specific compatible version:

1. **Open VSCode Extensions**
2. **Click on the Docker extension**
3. **Click the dropdown arrow** next to "Uninstall"
4. **Select "Install Another Version..."**
5. **Choose version 1.29.0 or later** (these are compatible with VSCode 1.93.1)

### Solution 3: Update VSCode
If you prefer to keep an older extension version:

1. **Check for VSCode updates** (Help → Check for Updates)
2. **Update to the latest VSCode version** which should have better extension compatibility

### Solution 4: Manual Installation via CLI
If GUI installation fails, try command line:

```bash
# Install latest Docker extension
code --install-extension ms-azuretools.vscode-containers

# Or install specific version
code --install-extension ms-azuretools.vscode-containers@1.29.0
```

### Solution 5: Check Extension Compatibility
Verify extension compatibility:

1. **Go to VSCode Extensions**
2. **Search for Docker extension**
3. **Check the "Compatibility" section** - it should show "This extension is compatible with VSCode 1.93.1"

## Verification
After installation:
1. **Restart VSCode**
2. **Check Extensions** (Ctrl+Shift+X) to ensure Docker extension is enabled
3. **Test Docker functionality** - you should see Docker commands in Command Palette (Ctrl+Shift+P)

## Alternative: Use Docker CLI Directly
If extension issues persist, you can use Docker CLI directly for your DevSecOps project:

```bash
# Build your vulnerable app
docker build -t vulnerable-app .

# Run the app
docker run -d -p 8080:8080 vulnerable-app

# Check running containers
docker ps

# View logs
docker logs <container_id>
```

## Project-Specific Notes
Since you're working on a DevSecOps mini project:
- The Docker extension will help with container management
- You can use it to build and run your vulnerable app for testing
- It integrates well with the security scanning tools in your workflow
