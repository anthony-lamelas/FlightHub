# Import Flask library
from flask import Flask, render_template
from db_connection import *

from routes.airline_staff import airline_staff_bp
from routes.auth import auth_bp
from routes.public_info import public_bp
from routes.customer import customer_bp
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize app from Flask
app = Flask(__name__)
# SECRET_KEY must be provided via the environment; there is no insecure default.
secret_key = os.environ.get('SECRET_KEY')
if not secret_key:
    raise RuntimeError("SECRET_KEY environment variable is not set")
app.secret_key = secret_key

# Session cookie hardening
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Register blueprints
app.register_blueprint(airline_staff_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(public_bp)
app.register_blueprint(customer_bp)

# Production configuration
if os.environ.get('FLASK_ENV') == 'production':
    app.config['DEBUG'] = False
    app.config['TESTING'] = False
    # Send session cookie over HTTPS only (set SESSION_COOKIE_SECURE=0 if served over plain HTTP)
    app.config['SESSION_COOKIE_SECURE'] = os.environ.get('SESSION_COOKIE_SECURE', '1') == '1'

# Run the app only if this file is executed directly (for development)
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    # Debugger is opt-in only (never enable it on a publicly reachable host)
    debug_mode = os.environ.get('FLASK_DEBUG') == '1'
    app.run('0.0.0.0', port, debug=debug_mode)

