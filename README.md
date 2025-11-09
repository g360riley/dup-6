# Meme Finder

A Flask-based web application that allows users to browse, search, and save memes from Reddit's r/memes subreddit.

## Features

- **User Authentication**: Register, login, and logout with secure password hashing
- **Session Management**: Flask-Login for managing user sessions
- **Browse Memes**: View memes from r/memes with sorting options (Hot, New, Top, Rising)
- **Search**: Search for specific memes with various filters
- **Save Favorites**: Save your favorite memes to your personal collection
- **Profile Management**: Edit your profile with bio and avatar
- **Responsive Design**: Dark theme UI inspired by Reddit

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Reddit API**: PRAW (Python Reddit API Wrapper)
- **Authentication**: Flask-Login + bcrypt
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Session Management**: Flask sessions

## Project Structure

```
dup-6/
├── app/
│   ├── __init__.py                 # Flask app initialization & config
│   ├── models.py                   # User and SavedMeme models
│   ├── reddit_service.py           # Reddit API integration
│   ├── db_connect.py               # Database connection handling
│   ├── blueprints/
│   │   ├── auth.py                 # Authentication routes
│   │   ├── main.py                 # Main feed & search routes
│   │   └── profile.py              # Profile management routes
│   └── templates/
│       ├── base.html               # Base template
│       ├── index.html              # Landing page
│       ├── feed.html               # Main meme feed
│       ├── search.html             # Search results
│       ├── saved.html              # Saved memes
│       ├── auth/
│       │   ├── login.html          # Login page
│       │   └── register.html       # Registration page
│       └── profile/
│           ├── view.html           # Profile view
│           └── edit.html           # Profile editor
├── .env                            # Environment variables (not in git)
├── .env.example                    # Example environment file
├── schema.sql                      # Database schema
├── setup_database.py               # Database setup script
├── requirements.txt                # Python dependencies
└── app.py                          # Application entry point
```

## Installation & Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment variables

The `.env` file has already been configured with:
- Database connection (MySQL)
- Reddit API credentials
- Flask secret key

### 3. Set up the database

Run the database setup script to create the necessary tables:

```bash
python setup_database.py
```

This will create:
- `users` table - stores user accounts
- `saved_memes` table - stores saved memes for each user

## Running the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Usage

### 1. Register an Account
- Go to the homepage
- Click "Get Started" or "Register"
- Fill in username, email, and password

### 2. Login
- Click "Login" in the navigation
- Enter your username and password

### 3. Browse Memes
- After logging in, you'll be redirected to the feed
- Use the sort dropdown to change between Hot, New, Top, and Rising

### 4. Search for Memes
- Use the search bar in the navigation
- Enter keywords and filter results

### 5. Save Memes
- Click the "Save" button on any meme
- View saved memes by clicking "Saved" in the navigation

### 6. Manage Profile
- Click your username in the navigation
- Select "Edit Profile" to update your bio and avatar

## Database Schema

### Users Table
- id (INT, PRIMARY KEY)
- username (VARCHAR, UNIQUE)
- email (VARCHAR, UNIQUE)
- password_hash (VARCHAR)
- bio (TEXT)
- avatar_url (VARCHAR)
- created_at (TIMESTAMP)

### Saved Memes Table
- id (INT, PRIMARY KEY)
- user_id (INT, FOREIGN KEY)
- reddit_id (VARCHAR)
- title (TEXT)
- url (VARCHAR)
- author (VARCHAR)
- subreddit (VARCHAR)
- score (INT)
- created_at (TIMESTAMP)

## Security Features

- Password hashing with bcrypt
- Session management with Flask-Login
- SQL injection protection (parameterized queries)
- Login required decorators for protected routes