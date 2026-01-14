"""
Book Management Module
Handles all operations related to books in the library.
"""

import sqlite3
from database import create_connection


def add_book(title, author, isbn, total_copies):
    """
    Add a new book to the library inventory.
    
    Args:
        title: Book title
        author: Book author
        isbn: International Standard Book Number (must be unique)
        total_copies: Total number of copies owned
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO books (title, author, isbn, total_copies, available_copies)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, author, isbn, total_copies, total_copies))
        
        conn.commit()
        print(f"Book '{title}' added successfully with ID: {cursor.lastrowid}")
        return True
        
    except sqlite3.IntegrityError:
        print(f"Error: A book with ISBN '{isbn}' already exists in the system.")
        return False
    except sqlite3.Error as e:
        print(f"Error adding book: {e}")
        return False
    finally:
        conn.close()


def update_book(book_id, title=None, author=None, isbn=None, total_copies=None):
    """
    Update book information.
    
    Args:
        book_id: ID of the book to update
        title: New title (optional)
        author: New author (optional)
        isbn: New ISBN (optional)
        total_copies: New total copies count (optional)
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    
    try:
        # First, get current book details
        cursor.execute('SELECT total_copies, available_copies FROM books WHERE book_id = ?', (book_id,))
        result = cursor.fetchone()
        
        if result is None:
            print(f"Error: Book with ID {book_id} not found.")
            return False
        
        current_total, current_available = result
        
        # Build update query dynamically
        updates = []
        params = []
        
        if title is not None:
            updates.append("title = ?")
            params.append(title)
        
        if author is not None:
            updates.append("author = ?")
            params.append(author)
        
        if isbn is not None:
            updates.append("isbn = ?")
            params.append(isbn)
        
        if total_copies is not None:
            issued_copies = current_total - current_available
            new_available = total_copies - issued_copies
            
            if new_available < 0:
                print(f"Error: Cannot set total copies to {total_copies}. Currently {issued_copies} copies are issued.")
                return False
            
            updates.append("total_copies = ?")
            params.append(total_copies)
            updates.append("available_copies = ?")
            params.append(new_available)
        
        if not updates:
            print("No updates provided.")
            return False
        
        params.append(book_id)
        query = f"UPDATE books SET {', '.join(updates)} WHERE book_id = ?"
        
        cursor.execute(query, params)
        conn.commit()
        
        print(f"Book ID {book_id} updated successfully.")
        return True
        
    except sqlite3.IntegrityError:
        print(f"Error: ISBN must be unique.")
        return False
    except sqlite3.Error as e:
        print(f"Error updating book: {e}")
        return False
    finally:
        conn.close()


def search_books(search_term, search_by='title'):
    """
    Search for books by title or author.
    
    Args:
        search_term: The term to search for
        search_by: 'title' or 'author'
    
    Returns:
        List of matching books
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        if search_by == 'title':
            cursor.execute('''
                SELECT book_id, title, author, isbn, total_copies, available_copies
                FROM books
                WHERE title LIKE ?
            ''', (f'%{search_term}%',))
        elif search_by == 'author':
            cursor.execute('''
                SELECT book_id, title, author, isbn, total_copies, available_copies
                FROM books
                WHERE author LIKE ?
            ''', (f'%{search_term}%',))
        else:
            print("Invalid search type. Use 'title' or 'author'.")
            return []
        
        results = cursor.fetchall()
        return results
        
    except sqlite3.Error as e:
        print(f"Error searching books: {e}")
        return []
    finally:
        conn.close()


def view_all_books():
    """
    View all books in the library.
    
    Returns:
        List of all books
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT book_id, title, author, isbn, total_copies, available_copies
            FROM books
            ORDER BY title
        ''')
        
        results = cursor.fetchall()
        return results
        
    except sqlite3.Error as e:
        print(f"Error retrieving books: {e}")
        return []
    finally:
        conn.close()


def display_books(books):
    """
    Display books in a formatted table.
    
    Args:
        books: List of book tuples
    """
    if not books:
        print("\nNo books found.")
        return
    
    print("\n" + "="*120)
    print(f"{'ID':<5} {'Title':<35} {'Author':<25} {'ISBN':<15} {'Total':<8} {'Available':<10}")
    print("="*120)
    
    for book in books:
        book_id, title, author, isbn, total, available = book
        print(f"{book_id:<5} {title:<35} {author:<25} {isbn:<15} {total:<8} {available:<10}")
    
    print("="*120)


def get_book_by_id(book_id):
    """
    Get book details by ID.
    
    Args:
        book_id: ID of the book
    
    Returns:
        Book tuple or None
    """
    conn = create_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT book_id, title, author, isbn, total_copies, available_copies
            FROM books
            WHERE book_id = ?
        ''', (book_id,))
        
        return cursor.fetchone()
        
    except sqlite3.Error as e:
        print(f"Error retrieving book: {e}")
        return None
    finally:
        conn.close()
