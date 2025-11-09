from flask import Flask, g
from flask_login import LoginManager, current_user
from .app_factory import create_app
from .db_connect import close_db, get_db
from .models import User
import os
from dotenv import load_dotenv

load_dotenv()

app = create_app()
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'

@login_manager.user_loader
def load_user(user_id):
    """Load user by ID for Flask-Login."""
    db = get_db()
    if db:
        return User.get_by_id(db, int(user_id))
    return None

# Register Blueprints
from app.blueprints.auth import auth
from app.blueprints.main import main
from app.blueprints.profile import profile

app.register_blueprint(auth, url_prefix='/auth')
app.register_blueprint(main, url_prefix='/')
app.register_blueprint(profile, url_prefix='/profile')

@app.before_request
def before_request():
    g.db = get_db()
    if g.db is None:
        print("Warning: Database connection unavailable. Some features may not work.")

@app.after_request
def after_request(response):
    """Add cache control headers to prevent caching of protected pages."""
    if current_user.is_authenticated:
        # Prevent caching for authenticated users
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate, private'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '0'
    return response

# Setup database connection teardown
@app.teardown_appcontext
def teardown_db(exception=None):
    close_db(exception)