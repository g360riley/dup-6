from flask_login import UserMixin
from datetime import datetime
import bcrypt

class User(UserMixin):
    def __init__(self, user_id, username, email, password_hash, bio=None, avatar_url=None, created_at=None):
        self.id = user_id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.bio = bio
        self.avatar_url = avatar_url
        self.created_at = created_at

    @staticmethod
    def hash_password(password):
        """Hash a password for storing."""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password):
        """Check hashed password."""
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))

    @staticmethod
    def get_by_id(db, user_id):
        """Get user by ID."""
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user_data = cursor.fetchone()
        cursor.close()

        if user_data:
            return User(
                user_id=user_data['id'],
                username=user_data['username'],
                email=user_data['email'],
                password_hash=user_data['password_hash'],
                bio=user_data.get('bio'),
                avatar_url=user_data.get('avatar_url'),
                created_at=user_data.get('created_at')
            )
        return None

    @staticmethod
    def get_by_username(db, username):
        """Get user by username."""
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user_data = cursor.fetchone()
        cursor.close()

        if user_data:
            return User(
                user_id=user_data['id'],
                username=user_data['username'],
                email=user_data['email'],
                password_hash=user_data['password_hash'],
                bio=user_data.get('bio'),
                avatar_url=user_data.get('avatar_url'),
                created_at=user_data.get('created_at')
            )
        return None

    @staticmethod
    def get_by_email(db, email):
        """Get user by email."""
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user_data = cursor.fetchone()
        cursor.close()

        if user_data:
            return User(
                user_id=user_data['id'],
                username=user_data['username'],
                email=user_data['email'],
                password_hash=user_data['password_hash'],
                bio=user_data.get('bio'),
                avatar_url=user_data.get('avatar_url'),
                created_at=user_data.get('created_at')
            )
        return None

    @staticmethod
    def create(db, username, email, password):
        """Create a new user."""
        cursor = db.cursor()
        password_hash = User.hash_password(password)

        try:
            cursor.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
                (username, email, password_hash)
            )
            db.commit()
            user_id = cursor.lastrowid
            cursor.close()
            return User(user_id, username, email, password_hash)
        except Exception as e:
            db.rollback()
            cursor.close()
            raise e

    def update_profile(self, db, bio=None, avatar_url=None):
        """Update user profile."""
        cursor = db.cursor()

        try:
            cursor.execute(
                "UPDATE users SET bio = %s, avatar_url = %s WHERE id = %s",
                (bio, avatar_url, self.id)
            )
            db.commit()
            self.bio = bio
            self.avatar_url = avatar_url
            cursor.close()
            return True
        except Exception as e:
            db.rollback()
            cursor.close()
            raise e


class SavedMeme:
    def __init__(self, meme_id, user_id, reddit_id, title, url, author, subreddit, score, created_at=None):
        self.id = meme_id
        self.user_id = user_id
        self.reddit_id = reddit_id
        self.title = title
        self.url = url
        self.author = author
        self.subreddit = subreddit
        self.score = score
        self.created_at = created_at

    @staticmethod
    def save_meme(db, user_id, reddit_id, title, url, author, subreddit, score):
        """Save a meme to user's favorites."""
        cursor = db.cursor()

        try:
            # Check if already saved
            cursor.execute(
                "SELECT id FROM saved_memes WHERE user_id = %s AND reddit_id = %s",
                (user_id, reddit_id)
            )
            if cursor.fetchone():
                cursor.close()
                return None  # Already saved

            cursor.execute(
                """INSERT INTO saved_memes
                   (user_id, reddit_id, title, url, author, subreddit, score)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (user_id, reddit_id, title, url, author, subreddit, score)
            )
            db.commit()
            meme_id = cursor.lastrowid
            cursor.close()
            return SavedMeme(meme_id, user_id, reddit_id, title, url, author, subreddit, score)
        except Exception as e:
            db.rollback()
            cursor.close()
            raise e

    @staticmethod
    def get_user_saved_memes(db, user_id):
        """Get all saved memes for a user."""
        cursor = db.cursor()
        cursor.execute(
            "SELECT * FROM saved_memes WHERE user_id = %s ORDER BY created_at DESC",
            (user_id,)
        )
        memes_data = cursor.fetchall()
        cursor.close()

        memes = []
        for meme in memes_data:
            memes.append(SavedMeme(
                meme_id=meme['id'],
                user_id=meme['user_id'],
                reddit_id=meme['reddit_id'],
                title=meme['title'],
                url=meme['url'],
                author=meme['author'],
                subreddit=meme['subreddit'],
                score=meme['score'],
                created_at=meme.get('created_at')
            ))
        return memes

    @staticmethod
    def delete_saved_meme(db, user_id, meme_id):
        """Delete a saved meme."""
        cursor = db.cursor()

        try:
            cursor.execute(
                "DELETE FROM saved_memes WHERE id = %s AND user_id = %s",
                (meme_id, user_id)
            )
            db.commit()
            cursor.close()
            return True
        except Exception as e:
            db.rollback()
            cursor.close()
            raise e
