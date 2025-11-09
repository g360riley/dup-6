-- Meme Finder Database Schema
-- Run this script to create the necessary tables

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    bio TEXT,
    avatar_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_email (email)
);

-- Saved memes table
CREATE TABLE IF NOT EXISTS saved_memes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reddit_id VARCHAR(50) NOT NULL,
    title TEXT NOT NULL,
    url VARCHAR(500) NOT NULL,
    author VARCHAR(50),
    subreddit VARCHAR(50),
    score INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_meme (user_id, reddit_id),
    INDEX idx_user_id (user_id),
    INDEX idx_reddit_id (reddit_id)
);
