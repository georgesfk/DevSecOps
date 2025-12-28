# DevSecOps Mini Project - Secure Implementation

A comprehensive DevSecOps project demonstrating security best practices, vulnerability remediation, and secure coding implementation.

## 🛡️ Project Overview

This project demonstrates the complete DevSecOps lifecycle from vulnerability identification through secure remediation. It contains both vulnerable and secure implementations to showcase security improvements.

### Original Vulnerabilities (Now Remediated)
- **Hardcoded Secrets**: API keys embedded in source code
- **Cross-Site Scripting (XSS)**: Unvalidated user input reflection
- **Security Misconfiguration**: Insecure Flask configuration
- **Missing Security Headers**: No Content Security Policy or security controls

### Security Features Implemented
- ✅ **Environment Variable Management**: Secure secret handling
- ✅ **XSS Protection**: Comprehensive input sanitization
- ✅ **Security Headers**: CSP, HSTS, X-Frame-Options, and more
- ✅ **Rate Limiting**: API endpoint protection
- ✅ **Container Security**: Non-root user, multi-stage builds
- ✅ **Security Testing**: Comprehensive validation suite

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Docker (optional)
- Git

### 1. Clone and Setup
```bash
git clone <repository-url>
cd devsecops-mini-project
```

### 2. Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your values
nano .env
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Secure Application
```bash
python app/app.py
```

### 5. Verify Security Features
```bash
# Run security validation tests
python tests/test_security.py
```

The application will be available at `http://localhost:8080`

## 🔧 Configuration

### Environment Variables
Copy `.env.example` to `.env` and configure:

```bash
# Application Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
API_KEY=your-api-key-here
API_BASE_URL=https://api.example.com

# Security Settings
SECURE_HEADERS=true
SESSION_TIMEOUT=1800
DEBUG=false
HOST=127.0.0.1
PORT=8080
```

## 🧪 Testing

### Security Validation Suite
```bash
# Run comprehensive security tests
python tests/test_security.py

# Manual testing endpoints
curl "http://localhost:8080/?name=<script>alert('XSS')</script>"
curl "http://localhost:8080/api/status"
curl "http://localhost:8080/health"
```

### Security Scanning
```bash
# Secret detection
gitleaks detect --source .

# Static analysis
semgrep --config=.semgrep.yml .

# Container scanning
docker build -t secure-app .
docker run -p 8080:8080 --env-file .env secure-app
```

## 📁 Project Structure

```
devsecops-mini-project/
├── app/
│   └── app.py                    # Secure Flask application
├── tests/
│   └── test_security.py          # Security validation suite
├── security-configs/
│   └── container-security-policy.yaml
├── .github/workflows/
│   └── devsecops.yml             # CI/CD security pipeline
├── .env.example                  # Environment template
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Secure container configuration
├── SECURITY_REMEDIATION_PLAN.md # Detailed remediation plan
├── SECURITY_ANALYSIS_REPORT.md   # Initial vulnerability assessment
├── DEVSECOPS_BEST_PRACTICES.md   # Comprehensive best practices
└── README.md                     # This file
```

## 🔒 Security Features

### Input Sanitization
- HTML entity escaping
- Input length validation
- Character whitelist validation
- Null byte removal

### Security Headers
- Content Security Policy (CSP)
- HTTP Strict Transport Security (HSTS)
- X-Frame-Options: DENY
- X-Content-Type-Options: nosniff
- X-XSS-Protection: 1; mode=block
- Referrer-Policy: strict-origin-when-cross-origin

### Rate Limiting
- 50 requests per hour on main endpoint
- 30 requests per hour on API endpoints
- 10 requests per hour on test endpoints

### Secure Configuration
- Environment-based secrets
- Secure session management
- CSRF protection enabled
- Minimal file upload size limits

## 🐳 Docker Deployment

### Build Secure Container
```bash
docker build -t secure-app .
```

### Run with Environment Variables
```bash
docker run -p 8080:8080 --env-file .env secure-app
```

### Container Security Features
- Non-root user execution
- Multi-stage build optimization
- Health check monitoring
- Minimal attack surface
- Security labels and metadata

## 📊 Security Validation

### Automated Testing
The project includes a comprehensive security test suite that validates:

1. **Hardcoded Secrets Removal**
2. **XSS Protection Implementation**
3. **Security Headers Presence**
4. **Input Sanitization**
5. **API Security Features**
6. **Container Security**
7. **Error Handling Security**

### Manual Validation
```bash
# Test XSS protection
curl "http://localhost:8080/?name=<script>alert('XSS')</script>"

# Verify security headers
curl -I "http://localhost:8080/"

# Test rate limiting
for i in {1..60}; do curl "http://localhost:8080/"; done
```

## 🔧 Development

### Running in Development Mode
```bash
export FLASK_ENV=development
export DEBUG=true
python app/app.py
```

### Adding New Security Features
1. Implement the security feature in `app/app.py`
2. Add corresponding tests in `tests/test_security.py`
3. Update documentation
4. Run security validation suite

### Code Quality
- Follow OWASP secure coding practices
- Implement defense in depth
- Use principle of least privilege
- Fail securely on errors

## 📚 Documentation

- **[Security Analysis Report](SECURITY_ANALYSIS_REPORT.md)**: Initial vulnerability assessment
- **[Security Remediation Plan](SECURITY_REMEDIATION_PLAN.md)**: Detailed implementation plan
- **[DevSecOps Best Practices](DEVSECOPS_BEST_PRACTICES.md)**: Comprehensive security guidelines
- **[Container Security Policy](security-configs/container-security-policy.yaml)**: Kubernetes security configuration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement security improvements
4. Add tests for new features
5. Run security validation suite
6. Submit a pull request

### Security Guidelines
- All changes must pass security validation
- New features require security testing
- Follow secure coding practices
- Document security implications

## 📈 CI/CD Pipeline

The project includes a GitHub Actions workflow for automated security scanning:

- **Gitleaks**: Secret detection
- **Semgrep**: Static application security testing
- **OWASP ZAP**: Dynamic application security testing
- **Container Scanning**: Image vulnerability assessment

## 🎯 Learning Objectives

This project demonstrates:

1. **Vulnerability Assessment**: Identifying security issues
2. **Risk Prioritization**: Focusing on critical vulnerabilities
3. **Secure Development**: Implementing security controls
4. **Testing & Validation**: Ensuring security effectiveness
5. **DevSecOps Integration**: Automating security in CI/CD
6. **Container Security**: Secure containerization practices

## ⚠️ Security Notice

This project demonstrates both vulnerable and secure code patterns. The vulnerable patterns are included for educational purposes and should **NEVER** be used in production environments.

## 📞 Support

For questions about security implementation or DevSecOps practices:

1. Review the security documentation
2. Check the test suite examples
3. Consult OWASP guidelines
4. Create an issue for questions

## 📄 License

This project is for educational purposes. Use responsibly.

---

**Status**: 🛡️ **SECURE IMPLEMENTATION**  
**Last Updated**: 2024  
**Version**: 2.0.0-secure
# DevSecOps Mini Project - Secure Implementation
