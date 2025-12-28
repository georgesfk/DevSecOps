"""
Secure Flask Application - DevSecOps Implementation

This module implements security best practices to address vulnerabilities
identified in the initial security assessment.
"""

import os
import logging
import secrets
import html
from flask import Flask, request, jsonify, make_response
from functools import wraps
from datetime import timedelta


def setup_logging():
    """Configure security-focused logging"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('security.log')
        ]
    )
    return logging.getLogger(__name__)


def validate_api_key():
    """Validate API key from environment variables"""
    api_key = os.getenv('API_KEY')
    if not api_key:
        logger.warning("API_KEY environment variable not set")
        return None
    return api_key


def sanitize_input(user_input, max_length=100):
    """
    Sanitize user input to prevent XSS attacks
    
    Args:
        user_input (str): Raw user input
        max_length (int): Maximum allowed length
    
    Returns:
        str: Sanitized input
    """
    if not user_input:
        return ""
    
    # Remove null bytes
    user_input = user_input.replace('\x00', '')
    
    # Limit length
    if len(user_input) > max_length:
        logger.warning(f"Input truncated from {len(user_input)} to {max_length} characters")
        user_input = user_input[:max_length]
    
    # HTML escape to prevent XSS
    sanitized = html.escape(user_input)
    
    # Additional validation - only allow alphanumeric and spaces
    import re
    if not re.match(r'^[a-zA-Z0-9\s]+$', sanitized):
        logger.warning(f"Invalid characters detected in input: {user_input}")
        return ""
    
    return sanitized.strip()


def security_headers_middleware(response):
    """Add security headers to all responses"""
    # Content Security Policy
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "img-src 'self' data:; "
        "font-src 'self'; "
        "connect-src 'self'; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "form-action 'self'"
    )
    
    # HTTP Strict Transport Security
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    
    # X-Frame-Options
    response.headers['X-Frame-Options'] = 'DENY'
    
    # X-Content-Type-Options
    response.headers['X-Content-Type-Options'] = 'nosniff'
    
    # X-XSS-Protection
    response.headers['X-XSS-Protection'] = '1; mode=block'
    
    # Referrer-Policy
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    
    # Permissions-Policy
    response.headers['Permissions-Policy'] = (
        'accelerometer=(), '
        'camera=(), '
        'geolocation=(), '
        'gyroscope=(), '
        'magnetometer=(), '
        'microphone=(), '
        'payment=(), '
        'usb=()'
    )
    
    return response


def security_error_handler(error):
    """Handle security-related errors with logging"""
    logger.warning(f"Security event: {type(error).__name__} - {str(error)}")
    
    error_response = {
        'error': 'Security policy violation',
        'message': 'Your request was blocked due to security policies',
        'status': 'denied'
    }
    
    return jsonify(error_response), 403


def rate_limit(max_requests=100, window_seconds=3600):
    """Simple rate limiting decorator"""
    requests = {}
    
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            client_ip = request.remote_addr
            current_time = request.timestamp if hasattr(request, 'timestamp') else None
            
            if current_time is None:
                import time
                current_time = time.time()
            
            # Clean old requests
            cutoff = current_time - window_seconds
            requests[client_ip] = [req_time for req_time in requests.get(client_ip, []) 
                                 if req_time > cutoff]
            
            # Check rate limit
            if len(requests.get(client_ip, [])) >= max_requests:
                logger.warning(f"Rate limit exceeded for IP: {client_ip}")
                return jsonify({
                    'error': 'Rate limit exceeded',
                    'message': 'Too many requests. Please try again later.'
                }), 429
            
            # Record this request
            if client_ip not in requests:
                requests[client_ip] = []
            requests[client_ip].append(current_time)
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def create_secure_app():
    """Create and configure a secure Flask application"""
    app = Flask(__name__)
    
    # Configure Flask for security
    app.config.update(
        SECRET_KEY=os.getenv('SECRET_KEY', secrets.token_hex(32)),
        SESSION_COOKIE_SECURE=True,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE='Lax',
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
        WTF_CSRF_ENABLED=True,
        WTF_CSRF_TIME_LIMIT=None,
        MAX_CONTENT_LENGTH=16 * 1024 * 1024,  # 16MB max file size
    )
    
    # Set environment-specific configurations
    if os.getenv('FLASK_ENV') == 'production':
        app.config.update(
            SESSION_COOKIE_SECURE=True,
            WTF_CSRF_TIME_LIMIT=3600,
        )
    
    # Apply security middleware
    app.after_request(security_headers_middleware)
    
    # Register error handlers
    app.errorhandler(403)(security_error_handler)
    app.errorhandler(429)(security_error_handler)
    
    # Store API key securely
    api_key = validate_api_key()
    
    return app, api_key


# Initialize secure application
logger = setup_logging()
app, API_KEY = create_secure_app()


@app.route("/")
@rate_limit(max_requests=50, window_seconds=3600)  # 50 requests per hour
def index():
    """
    Secure homepage endpoint with XSS protection
    
    Returns:
        str: HTML response with sanitized user input
    """
    try:
        name = request.args.get("name", "")
        
        # Log security event
        logger.info(f"Request to index endpoint with name parameter: {name[:50]}...")
        
        # Sanitize input to prevent XSS
        sanitized_name = sanitize_input(name)
        
        # Create secure HTML response
        if sanitized_name:
            response_html = f"<h1>Hello {sanitized_name}!</h1><p>Welcome to our secure application.</p>"
        else:
            response_html = "<h1>Hello World!</h1><p>Welcome to our secure application.</p>"
        
        return response_html
        
    except Exception as e:
        logger.error(f"Error in index endpoint: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@app.route("/api/status")
@rate_limit(max_requests=30, window_seconds=3600)
def api_status():
    """
    Secure API status endpoint
    
    Returns:
        dict: Application status information
    """
    return jsonify({
        'status': 'healthy',
        'security_features': {
            'xss_protection': True,
            'input_sanitization': True,
            'security_headers': True,
            'rate_limiting': True,
            'secure_sessions': True
        },
        'api_key_configured': API_KEY is not None,
        'version': '2.0.0-secure'
    })


@app.route("/api/test-xss")
@rate_limit(max_requests=10, window_seconds=3600)
def test_xss_protection():
    """
    Test endpoint to demonstrate XSS protection
    
    This endpoint intentionally shows how malicious input is sanitized
    """
    test_input = request.args.get("test", "")
    sanitized = sanitize_input(test_input, max_length=200)
    
    return jsonify({
        'original_input': test_input,
        'sanitized_input': sanitized,
        'xss_protected': test_input != sanitized,
        'message': 'XSS protection is active'
    })


@app.route("/health")
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        'status': 'healthy',
        'version': '2.0.0-secure'
    })


@app.errorhandler(404)
def not_found(error):
    """Secure 404 handler"""
    logger.warning(f"404 error for path: {request.path}")
    return jsonify({
        'error': 'Resource not found',
        'message': 'The requested resource does not exist',
        'status': 404
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Secure 500 handler"""
    logger.error(f"500 error: {str(error)}")
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred',
        'status': 500
    }), 500


def main():
    """Main application entry point"""
    # Get configuration from environment
    host = os.getenv('HOST', '127.0.0.1')  # Default to localhost for security
    port = int(os.getenv('PORT', 8080))
    debug = os.getenv('DEBUG', 'false').lower() == 'true'
    
    # Security check: warn if running on all interfaces in production
    if host == '0.0.0.0' and os.getenv('FLASK_ENV') == 'production':
        logger.warning("WARNING: Running on 0.0.0.0 in production environment!")
    
    logger.info(f"Starting secure Flask application on {host}:{port}")
    logger.info("Security features enabled: XSS protection, input sanitization, security headers, rate limiting")
    
    # Run application
    app.run(
        host=host,
        port=port,
        debug=debug,
        threaded=True,
        use_reloader=False  # Disable reloader in production
    )


if __name__ == "__main__":
    main()
