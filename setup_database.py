"""
Database setup script for Meme Finder
Run this script to create the necessary database tables.

Usage:
    python setup_database.py
"""

import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

def setup_database():
    """Create database tables from schema.sql"""
    print("Setting up database...")

    # Connect to database
    try:
        connection = pymysql.connect(
            host=os.getenv('DB_HOST'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME')
        )
        print(f"Connected to database: {os.getenv('DB_NAME')}")
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return False

    # Read and execute schema.sql
    try:
        with open('schema.sql', 'r') as f:
            sql_commands = f.read()

        # Split commands by semicolon and execute each one
        cursor = connection.cursor()
        for command in sql_commands.split(';'):
            command = command.strip()
            if command:
                cursor.execute(command)
                print(f"Executed: {command[:50]}...")

        connection.commit()
        print("\nDatabase tables created successfully!")
        print("\nTables created:")
        print("  - users")
        print("  - saved_memes")

    except FileNotFoundError:
        print("Error: schema.sql file not found")
        return False
    except Exception as e:
        print(f"Error executing SQL: {e}")
        connection.rollback()
        return False
    finally:
        cursor.close()
        connection.close()

    return True

if __name__ == '__main__':
    print("=" * 50)
    print("Meme Finder - Database Setup")
    print("=" * 50)
    print()

    if setup_database():
        print("\n" + "=" * 50)
        print("Setup completed successfully!")
        print("=" * 50)
        print("\nYou can now run the application with:")
        print("  python app.py")
    else:
        print("\n" + "=" * 50)
        print("Setup failed. Please check the errors above.")
        print("=" * 50)
