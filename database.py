"""
Database Setup Module
This module handles the SQLite database creation and schema setup.
"""

import sqlite3
from datetime import datetime


def create_connection():
    """
    Create a connection to the SQLite database.
    Returns the connection object.
    """
    try:
        conn = sqlite3.connect('library.db')
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None


def create_tables():
    """
    Create all necessary tables for the library management system.
    """
    conn = create_connection()
    if conn is None:
        return
    
    cursor = conn.cursor()
    
    try:
        # Create books table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                isbn TEXT UNIQUE NOT NULL,
                total_copies INTEGER NOT NULL,
                available_copies INTEGER NOT NULL,
                CHECK (total_copies >= 0),
                CHECK (available_copies >= 0),
                CHECK (available_copies <= total_copies)
            )
        ''')
        
        # Create members table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS members (
                member_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                phone TEXT,
                join_date DATE NOT NULL
            )
        ''')
        
        # Create transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL,
                member_id INTEGER NOT NULL,
                issue_date DATE NOT NULL,
                due_date DATE NOT NULL,
                return_date DATE,
                status TEXT NOT NULL CHECK (status IN ('issued', 'returned')),
                fine REAL DEFAULT 0,
                FOREIGN KEY (book_id) REFERENCES books(book_id),
                FOREIGN KEY (member_id) REFERENCES members(member_id)
            )
        ''')
        
        conn.commit()
        print("Database tables created successfully!")
        
    except sqlite3.Error as e:
        print(f"Error creating tables: {e}")
    
    finally:
        conn.close()


def initialize_database():
    """
    Initialize the database and create all tables.
    Call this function when setting up the system for the first time.
    """
    create_tables()


if __name__ == "__main__":
    initialize_database()
