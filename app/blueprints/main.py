from flask import Blueprint, render_template, request, redirect, url_for, flash, g, jsonify
from flask_login import login_required, current_user
from app.reddit_service import RedditService
from app.models import SavedMeme

main = Blueprint('main', __name__)

@main.route('/')
def index():
    """Landing page - redirect to feed if logged in, otherwise show welcome page."""
    if current_user.is_authenticated:
        return redirect(url_for('main.feed'))
    return render_template('index.html')

@main.route('/feed')
@login_required
def feed():
    """Main feed page showing memes from r/memes."""
    sort = request.args.get('sort', 'hot')
    time_filter = request.args.get('time', 'day')
    limit = int(request.args.get('limit', 25))

    # Validate sort option
    valid_sorts = ['hot', 'new', 'top', 'rising']
    if sort not in valid_sorts:
        sort = 'hot'

    # Validate time filter
    valid_times = ['hour', 'day', 'week', 'month', 'year', 'all']
    if time_filter not in valid_times:
        time_filter = 'day'

    # Fetch memes from Reddit
    reddit_service = RedditService()
    memes = reddit_service.get_memes(subreddit='memes', limit=limit, sort=sort, time_filter=time_filter)

    # Get list of saved meme reddit_ids for this user
    saved_reddit_ids = set()
    if g.db:
        cursor = g.db.cursor()
        cursor.execute("SELECT reddit_id FROM saved_memes WHERE user_id = %s", (current_user.id,))
        saved_reddit_ids = {row['reddit_id'] for row in cursor.fetchall()}
        cursor.close()

    return render_template('feed.html', memes=memes, sort=sort, time_filter=time_filter, saved_reddit_ids=saved_reddit_ids)

@main.route('/search')
@login_required
def search():
    """Search for memes."""
    query = request.args.get('q', '').strip()
    sort = request.args.get('sort', 'relevance')
    time_filter = request.args.get('time', 'all')
    limit = int(request.args.get('limit', 25))

    if not query:
        flash('Please enter a search query.', 'warning')
        return redirect(url_for('main.feed'))

    # Validate sort option
    valid_sorts = ['relevance', 'hot', 'top', 'new', 'comments']
    if sort not in valid_sorts:
        sort = 'relevance'

    # Validate time filter
    valid_times = ['hour', 'day', 'week', 'month', 'year', 'all']
    if time_filter not in valid_times:
        time_filter = 'all'

    # Search for memes
    reddit_service = RedditService()
    memes = reddit_service.search_memes(query=query, subreddit='memes', limit=limit, sort=sort, time_filter=time_filter)

    # Get list of saved meme reddit_ids for this user
    saved_reddit_ids = set()
    if g.db:
        cursor = g.db.cursor()
        cursor.execute("SELECT reddit_id FROM saved_memes WHERE user_id = %s", (current_user.id,))
        saved_reddit_ids = {row['reddit_id'] for row in cursor.fetchall()}
        cursor.close()

    return render_template('search.html', memes=memes, query=query, sort=sort, time_filter=time_filter, saved_reddit_ids=saved_reddit_ids)

@main.route('/save_meme', methods=['POST'])
@login_required
def save_meme():
    """Save a meme to user's favorites."""
    data = request.get_json()

    reddit_id = data.get('reddit_id')
    title = data.get('title')
    url = data.get('url')
    author = data.get('author')
    subreddit = data.get('subreddit')
    score = data.get('score', 0)

    if not all([reddit_id, title, url]):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400

    if g.db:
        try:
            saved_meme = SavedMeme.save_meme(
                g.db,
                user_id=current_user.id,
                reddit_id=reddit_id,
                title=title,
                url=url,
                author=author,
                subreddit=subreddit,
                score=score
            )

            if saved_meme:
                return jsonify({'success': True, 'message': 'Meme saved successfully!'})
            else:
                return jsonify({'success': False, 'message': 'Meme already saved'})
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500
    else:
        return jsonify({'success': False, 'message': 'Database connection error'}), 500

@main.route('/saved')
@login_required
def saved_memes():
    """View saved memes."""
    if g.db:
        memes = SavedMeme.get_user_saved_memes(g.db, current_user.id)
        return render_template('saved.html', memes=memes)
    else:
        flash('Database connection error.', 'danger')
        return redirect(url_for('main.feed'))

@main.route('/delete_saved_meme/<int:meme_id>', methods=['POST'])
@login_required
def delete_saved_meme(meme_id):
    """Delete a saved meme."""
    if g.db:
        try:
            SavedMeme.delete_saved_meme(g.db, current_user.id, meme_id)
            flash('Meme removed from saved.', 'success')
        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')
    else:
        flash('Database connection error.', 'danger')

    return redirect(url_for('main.saved_memes'))
