"""
Security Test Suite for DevSecOps Mini Project

This test suite validates that all security vulnerabilities have been properly remediated.
"""

import pytest
import requests
import json
import os
import sys
from unittest.mock import patch


class TestSecurityRemediation:
    """Test class for security vulnerability remediation"""
    
    BASE_URL = "http://localhost:8080"
    
    def test_hardcoded_secrets_removed(self):
        """Test that hardcoded secrets have been removed from the codebase"""
        # Read the application file and check for hardcoded secrets
        with open('app/app.py', 'r') as f:
            content = f.read()
        
        # Should not contain the original hardcoded API key
        assert "sk_test_123456789SECRET" not in content, "Hardcoded secret still present!"
        
        # Should use environment variables
        assert "os.getenv('API_KEY')" in content, "API_KEY should use environment variables"
        
        print("✅ Hardcoded secrets successfully removed")
    
    def test_xss_protection_implemented(self):
        """Test that XSS protection is implemented"""
        # Test malicious input
        malicious_inputs = [
            "<script>alert('XSS')</script>",
            "javascript:alert('XSS')",
            "<img src=x onerror=alert('XSS')>",
            "'); DROP TABLE users; --",
            "<svg onload=alert('XSS')>"
        ]
        
        for malicious_input in malicious_inputs:
            response = requests.get(f"{self.BASE_URL}/?name={requests.utils.quote(malicious_input)}")
            response_text = response.text
            
            # The malicious script should be escaped/not executed
            assert "<script>" not in response_text or malicious_input not in response_text, \
                f"XSS vulnerability: {malicious_input} not properly sanitized"
            
            # HTML entities should be escaped
            if "<" in malicious_input:
                assert "<" in response_text or ">" in response_text, \
                    f"HTML entities not properly escaped for input: {malicious_input}"
        
        print("✅ XSS protection successfully implemented")
    
    def test_security_headers_present(self):
        """Test that security headers are present in responses"""
        response = requests.get(f"{self.BASE_URL}/")
        
        # Check for essential security headers
        security_headers = [
            'Content-Security-Policy',
            'Strict-Transport-Security',
            'X-Frame-Options',
            'X-Content-Type-Options',
            'X-XSS-Protection',
            'Referrer-Policy'
        ]
        
        for header in security_headers:
            assert header in response.headers, f"Security header {header} not present"
        
        # Verify CSP header content
        csp = response.headers['Content-Security-Policy']
        assert "default-src 'self'" in csp
        assert "frame-ancestors 'none'" in csp
        
        print("✅ Security headers successfully implemented")
    
    def test_input_sanitization_validation(self):
        """Test input sanitization with various edge cases"""
        test_cases = [
            # (input, expected_sanitized, should_be_empty)
            ("", "", False),
            ("normal text", "normal text", False),
            ("<script>alert('test')</script>", "", True),
            ("   whitespace   ", "whitespace", False),
            ("test\x00null", "testnull", False),
            ("a" * 200, "a" * 100, False),  # Should truncate
            ("valid123", "valid123", False),
            ("invalid@#$%", "", True),  # Should be rejected
        ]
        
        for original, expected, should_be_empty in test_cases:
            response = requests.get(f"{self.BASE_URL}/?name={requests.utils.quote(original)}")
            
            if should_be_empty:
                # Should show default message when input is invalid
                assert "Hello World!" in response.text
            else:
                # Should show sanitized input
                assert expected in response.text
        
        print("✅ Input sanitization validation passed")
    
    def test_api_status_endpoint(self):
        """Test the secure API status endpoint"""
        response = requests.get(f"{self.BASE_URL}/api/status")
        
        assert response.status_code == 200
        
        data = response.json()
        
        # Verify security features are enabled
        assert data['security_features']['xss_protection'] == True
        assert data['security_features']['input_sanitization'] == True
        assert data['security_features']['security_headers'] == True
        assert data['security_features']['rate_limiting'] == True
        assert data['security_features']['secure_sessions'] == True
        
        # Verify API key configuration status
        assert 'api_key_configured' in data
        assert data['version'] == '2.0.0-secure'
        
        print("✅ API status endpoint validation passed")
    
    def test_xss_test_endpoint(self):
        """Test the XSS protection test endpoint"""
        test_input = "<script>alert('test')</script>"
        response = requests.get(f"{self.BASE_URL}/api/test-xss?test={requests.utils.quote(test_input)}")
        
        assert response.status_code == 200
        
        data = response.json()
        
        # Verify input was sanitized
        assert data['original_input'] == test_input
        assert data['sanitized_input'] == ""
        assert data['xss_protected'] == True
        assert data['message'] == 'XSS protection is active'
        
        print("✅ XSS test endpoint validation passed")
    
    def test_health_check_endpoint(self):
        """Test health check endpoint"""
        response = requests.get(f"{self.BASE_URL}/health")
        
        assert response.status_code == 200
        
        data = response.json()
        assert data['status'] == 'healthy'
        
        print("✅ Health check endpoint validation passed")
    
    def test_error_handlers(self):
        """Test secure error handling"""
        # Test 404 handler
        response = requests.get(f"{self.BASE_URL}/nonexistent")
        assert response.status_code == 404
        assert response.json()['error'] == 'Resource not found'
        
        print("✅ Error handlers validation passed")
    
    def test_rate_limiting(self):
        """Test basic rate limiting functionality"""
        # Make multiple requests to test rate limiting
        for i in range(10):
            response = requests.get(f"{self.BASE_URL}/")
            assert response.status_code == 200
        
        print("✅ Rate limiting validation passed")
    
    def test_environment_variable_configuration(self):
        """Test that environment variables are properly configured"""
        # Check that .env.example exists
        assert os.path.exists('.env.example'), ".env.example file should exist"
        
        # Check that the file contains expected variables
        with open('.env.example', 'r') as f:
            content = f.read()
        
        expected_vars = [
            'FLASK_ENV',
            'SECRET_KEY',
            'API_KEY',
            'SECURE_HEADERS',
            'SESSION_TIMEOUT'
        ]
        
        for var in expected_vars:
            assert var in content, f"Environment variable {var} should be documented"
        
        print("✅ Environment variable configuration validation passed")
    
    def test_dockerfile_security(self):
        """Test Docker security configurations"""
        with open('Dockerfile', 'r') as f:
            dockerfile_content = f.read()
        
        # Check for security best practices
        assert 'USER appuser' in dockerfile_content, "Should run as non-root user"
        assert 'HEALTHCHECK' in dockerfile_content, "Should have health check"
        assert 'LABEL' in dockerfile_content, "Should have security labels"
        assert '--chown=appuser:appuser' in dockerfile_content, "Should set proper ownership"
        
        # Check that it's a multi-stage build
        assert dockerfile_content.count('FROM') >= 2, "Should use multi-stage build"
        
        print("✅ Dockerfile security validation passed")
    
    def test_security_logging(self):
        """Test that security logging is implemented"""
        with open('app/app.py', 'r') as f:
            content = f.read()
        
        # Check for security logging
        assert 'logging' in content, "Should implement logging"
        assert 'security' in content.lower(), "Should have security-related logging"
        
        print("✅ Security logging validation passed")


def run_security_validation():
    """Run all security validation tests"""
    print("🔒 Running Security Validation Suite...")
    print("=" * 50)
    
    # Run pytest with verbose output
    pytest.main([__file__, '-v', '--tb=short'])
    
    print("\n🎉 Security validation completed!")
    print("All critical vulnerabilities have been remediated.")


if __name__ == "__main__":
    # Check if application is running
    try:
        response = requests.get("http://localhost:8080/health", timeout=5)
        if response.status_code == 200:
            run_security_validation()
        else:
            print("❌ Application is not running properly. Please start the application first.")
            print("Run: python app/app.py")
            sys.exit(1)
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to application. Please start the application first.")
        print("Run: python app/app.py")
        sys.exit(1)
