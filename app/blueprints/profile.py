from flask import Blueprint, render_template, request, redirect, url_for, flash, g
from flask_login import login_required, current_user

profile = Blueprint('profile', __name__)

@profile.route('/')
@login_required
def view():
    """View user profile."""
    return render_template('profile/view.html', user=current_user)

@profile.route('/edit', methods=['GET', 'POST'])
@login_required
def edit():
    """Edit user profile."""
    if request.method == 'POST':
        bio = request.form.get('bio', '').strip()
        avatar_url = request.form.get('avatar_url', '').strip()

        # Validate bio length
        if len(bio) > 500:
            flash('Bio must be 500 characters or less.', 'danger')
            return render_template('profile/edit.html', user=current_user)

        # Validate avatar URL (basic validation)
        if avatar_url and not avatar_url.startswith(('http://', 'https://')):
            flash('Avatar URL must be a valid HTTP/HTTPS URL.', 'danger')
            return render_template('profile/edit.html', user=current_user)

        if g.db:
            try:
                current_user.update_profile(g.db, bio=bio if bio else None, avatar_url=avatar_url if avatar_url else None)
                flash('Profile updated successfully!', 'success')
                return redirect(url_for('profile.view'))
            except Exception as e:
                flash(f'Error updating profile: {str(e)}', 'danger')
        else:
            flash('Database connection error.', 'danger')

    return render_template('profile/edit.html', user=current_user)
