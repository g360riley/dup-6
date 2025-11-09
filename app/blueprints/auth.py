from flask import Blueprint, render_template, request, redirect, url_for, flash, g, session
from flask_login import login_user, logout_user, login_required, current_user
from app.models import User
import re

auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page."""
    if current_user.is_authenticated:
        return redirect(url_for('main.feed'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')

        # Validation
        errors = []

        if not username or len(username) < 3:
            errors.append('Username must be at least 3 characters long.')

        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            errors.append('Username can only contain letters, numbers, and underscores.')

        if not email or not re.match(r'^[^@]+@[^@]+\.[^@]+$', email):
            errors.append('Please enter a valid email address.')

        if not password or len(password) < 6:
            errors.append('Password must be at least 6 characters long.')

        if password != confirm_password:
            errors.append('Passwords do not match.')

        # Check if username or email already exists
        if g.db:
            existing_user = User.get_by_username(g.db, username)
            if existing_user:
                errors.append('Username already taken.')

            existing_email = User.get_by_email(g.db, email)
            if existing_email:
                errors.append('Email already registered.')

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('auth/register.html', username=username, email=email)

        # Create user
        try:
            user = User.create(g.db, username, email, password)
            flash('Account created successfully! Please log in.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            flash(f'An error occurred: {str(e)}', 'danger')
            return render_template('auth/register.html', username=username, email=email)

    return render_template('auth/register.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    """User login page."""
    if current_user.is_authenticated:
        return redirect(url_for('main.feed'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        remember = request.form.get('remember', False)

        if not username or not password:
            flash('Please enter both username and password.', 'danger')
            return render_template('auth/login.html', username=username)

        if g.db:
            user = User.get_by_username(g.db, username)

            if user and user.check_password(password):
                login_user(user, remember=remember)
                flash(f'Welcome back, {user.username}!', 'success')

                # Redirect to next page if specified, otherwise to feed
                next_page = request.args.get('next')
                if next_page:
                    return redirect(next_page)
                return redirect(url_for('main.feed'))
            else:
                flash('Invalid username or password.', 'danger')
        else:
            flash('Database connection error.', 'danger')

        return render_template('auth/login.html', username=username)

    return render_template('auth/login.html')

@auth.route('/logout')
@login_required
def logout():
    """Logout user."""
    logout_user()
    # Clear the session completely
    session.clear()
    flash('You have been logged out.', 'info')

    # Create response and add cache control headers
    response = redirect(url_for('auth.login'))
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response
