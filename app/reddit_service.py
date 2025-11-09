import praw
import os
from dotenv import load_dotenv

load_dotenv()

class RedditService:
    def __init__(self):
        """Initialize Reddit API client."""
        self.reddit = praw.Reddit(
            client_id=os.getenv('REDDIT_CLIENT_ID'),
            client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
            user_agent=os.getenv('REDDIT_USER_AGENT'),
            username=os.getenv('REDDIT_USERNAME'),
            password=os.getenv('REDDIT_PASSWORD')
        )

    def get_memes(self, subreddit='memes', limit=25, sort='hot', time_filter='day'):
        """
        Fetch memes from a subreddit.

        Args:
            subreddit: The subreddit to fetch from (default: 'memes')
            limit: Number of posts to fetch (default: 25)
            sort: Sort type - 'hot', 'new', 'top', 'rising' (default: 'hot')
            time_filter: Time filter for 'top' sort - 'hour', 'day', 'week', 'month', 'year', 'all' (default: 'day')

        Returns:
            List of meme dictionaries
        """
        try:
            sub = self.reddit.subreddit(subreddit)
            memes = []

            if sort == 'hot':
                posts = sub.hot(limit=limit)
            elif sort == 'new':
                posts = sub.new(limit=limit)
            elif sort == 'top':
                posts = sub.top(time_filter=time_filter, limit=limit)
            elif sort == 'rising':
                posts = sub.rising(limit=limit)
            else:
                posts = sub.hot(limit=limit)

            for post in posts:
                # Only include image posts
                if post.url.endswith(('.jpg', '.jpeg', '.png', '.gif')) or 'i.redd.it' in post.url or 'imgur.com' in post.url:
                    meme = {
                        'id': post.id,
                        'title': post.title,
                        'url': post.url,
                        'author': str(post.author) if post.author else '[deleted]',
                        'subreddit': str(post.subreddit),
                        'score': post.score,
                        'num_comments': post.num_comments,
                        'created_utc': post.created_utc,
                        'permalink': f"https://reddit.com{post.permalink}",
                        'thumbnail': post.thumbnail if hasattr(post, 'thumbnail') else None
                    }
                    memes.append(meme)

            return memes
        except Exception as e:
            print(f"Error fetching memes: {e}")
            return []

    def search_memes(self, query, subreddit='memes', limit=25, sort='relevance', time_filter='all'):
        """
        Search for memes with a query.

        Args:
            query: Search query string
            subreddit: The subreddit to search in (default: 'memes')
            limit: Number of results to fetch (default: 25)
            sort: Sort type - 'relevance', 'hot', 'top', 'new', 'comments' (default: 'relevance')
            time_filter: Time filter - 'hour', 'day', 'week', 'month', 'year', 'all' (default: 'all')

        Returns:
            List of meme dictionaries
        """
        try:
            sub = self.reddit.subreddit(subreddit)
            memes = []

            posts = sub.search(query, sort=sort, time_filter=time_filter, limit=limit)

            for post in posts:
                # Only include image posts
                if post.url.endswith(('.jpg', '.jpeg', '.png', '.gif')) or 'i.redd.it' in post.url or 'imgur.com' in post.url:
                    meme = {
                        'id': post.id,
                        'title': post.title,
                        'url': post.url,
                        'author': str(post.author) if post.author else '[deleted]',
                        'subreddit': str(post.subreddit),
                        'score': post.score,
                        'num_comments': post.num_comments,
                        'created_utc': post.created_utc,
                        'permalink': f"https://reddit.com{post.permalink}",
                        'thumbnail': post.thumbnail if hasattr(post, 'thumbnail') else None
                    }
                    memes.append(meme)

            return memes
        except Exception as e:
            print(f"Error searching memes: {e}")
            return []

    def get_post_by_id(self, post_id):
        """
        Get a specific post by ID.

        Args:
            post_id: Reddit post ID

        Returns:
            Meme dictionary or None
        """
        try:
            post = self.reddit.submission(id=post_id)

            meme = {
                'id': post.id,
                'title': post.title,
                'url': post.url,
                'author': str(post.author) if post.author else '[deleted]',
                'subreddit': str(post.subreddit),
                'score': post.score,
                'num_comments': post.num_comments,
                'created_utc': post.created_utc,
                'permalink': f"https://reddit.com{post.permalink}",
                'thumbnail': post.thumbnail if hasattr(post, 'thumbnail') else None
            }

            return meme
        except Exception as e:
            print(f"Error fetching post: {e}")
            return None
