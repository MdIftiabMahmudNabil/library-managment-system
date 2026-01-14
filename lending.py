"""
Lending System Module
Handles book issuing and returning operations with automatic fine calculation.
"""

import sqlite3
from datetime import datetime, timedelta
from database import create_connection


LOAN_PERIOD_DAYS = 14
FINE_PER_DAY = 5  # BDT


def issue_book(book_id, member_id):
    """
    Issue a book to a member.
    
    Args:
        book_id: ID of the book to issue
        member_id: ID of the member borrowing the book
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    
    try:
        # Check if book exists and is available
        cursor.execute('''
            SELECT title, available_copies
            FROM books
            WHERE book_id = ?
        ''', (book_id,))
        
        book_result = cursor.fetchone()
        
        if book_result is None:
            print(f"Error: Book with ID {book_id} not found.")
            return False
        
        title, available_copies = book_result
        
        if available_copies <= 0:
            print(f"Error: Book '{title}' is not available. All copies are currently issued.")
            return False
        
        # Check if member exists
        cursor.execute('SELECT name FROM members WHERE member_id = ?', (member_id,))
        member_result = cursor.fetchone()
        
        if member_result is None:
            print(f"Error: Member with ID {member_id} not found.")
            return False
        
        member_name = member_result[0]
        
        # Calculate dates
        issue_date = datetime.now().date()
        due_date = issue_date + timedelta(days=LOAN_PERIOD_DAYS)
        
        # Create transaction
        cursor.execute('''
            INSERT INTO transactions (book_id, member_id, issue_date, due_date, status, fine)
            VALUES (?, ?, ?, ?, 'issued', 0)
        ''', (book_id, member_id, issue_date.isoformat(), due_date.isoformat()))
        
        # Update available copies
        cursor.execute('''
            UPDATE books
            SET available_copies = available_copies - 1
            WHERE book_id = ?
        ''', (book_id,))
        
        conn.commit()
        
        transaction_id = cursor.lastrowid
        print(f"\nBook issued successfully!")
        print(f"Transaction ID: {transaction_id}")
        print(f"Book: {title}")
        print(f"Member: {member_name}")
        print(f"Issue Date: {issue_date}")
        print(f"Due Date: {due_date}")
        print(f"Please return the book by {due_date} to avoid fines.")
        
        return True
        
    except sqlite3.Error as e:
        print(f"Error issuing book: {e}")
        return False
    finally:
        conn.close()


def return_book(transaction_id):
    """
    Process book return and calculate fines if overdue.
    
    Args:
        transaction_id: ID of the transaction
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    
    try:
        # Get transaction details
        cursor.execute('''
            SELECT t.transaction_id, t.book_id, t.member_id, t.due_date, t.status,
                   b.title, m.name
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.transaction_id = ?
        ''', (transaction_id,))
        
        result = cursor.fetchone()
        
        if result is None:
            print(f"Error: Transaction with ID {transaction_id} not found.")
            return False
        
        trans_id, book_id, member_id, due_date_str, status, book_title, member_name = result
        
        if status == 'returned':
            print(f"Error: This book has already been returned.")
            return False
        
        # Calculate fine
        return_date = datetime.now().date()
        due_date = datetime.fromisoformat(due_date_str).date()
        
        fine = 0
        if return_date > due_date:
            days_overdue = (return_date - due_date).days
            fine = days_overdue * FINE_PER_DAY
        
        # Update transaction
        cursor.execute('''
            UPDATE transactions
            SET return_date = ?, status = 'returned', fine = ?
            WHERE transaction_id = ?
        ''', (return_date.isoformat(), fine, transaction_id))
        
        # Update available copies
        cursor.execute('''
            UPDATE books
            SET available_copies = available_copies + 1
            WHERE book_id = ?
        ''', (book_id,))
        
        conn.commit()
        
        print(f"\nBook returned successfully!")
        print(f"Transaction ID: {transaction_id}")
        print(f"Book: {book_title}")
        print(f"Member: {member_name}")
        print(f"Return Date: {return_date}")
        print(f"Due Date: {due_date}")
        
        if fine > 0:
            days_overdue = (return_date - due_date).days
            print(f"\nOVERDUE NOTICE:")
            print(f"Days Overdue: {days_overdue}")
            print(f"Fine Amount: {fine} BDT")
            print(f"Please pay the fine at the library counter.")
        else:
            print(f"No fine. Book returned on time.")
        
        return True
        
    except sqlite3.Error as e:
        print(f"Error returning book: {e}")
        return False
    finally:
        conn.close()


def get_member_issued_books(member_id):
    """
    Get all currently issued books for a member.
    
    Args:
        member_id: ID of the member
    
    Returns:
        List of issued book transactions
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT t.transaction_id, b.title, b.author, t.issue_date, t.due_date
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            WHERE t.member_id = ? AND t.status = 'issued'
            ORDER BY t.due_date
        ''', (member_id,))
        
        return cursor.fetchall()
        
    except sqlite3.Error as e:
        print(f"Error retrieving issued books: {e}")
        return []
    finally:
        conn.close()


def get_book_current_holders(book_id):
    """
    Get all members who currently have this book issued.
    
    Args:
        book_id: ID of the book
    
    Returns:
        List of members with issued copies
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT t.transaction_id, m.name, m.email, t.issue_date, t.due_date
            FROM transactions t
            JOIN members m ON t.member_id = m.member_id
            WHERE t.book_id = ? AND t.status = 'issued'
            ORDER BY t.due_date
        ''', (book_id,))
        
        return cursor.fetchall()
        
    except sqlite3.Error as e:
        print(f"Error retrieving book holders: {e}")
        return []
    finally:
        conn.close()


def display_issued_books(issued_books):
    """
    Display issued books in a formatted table.
    
    Args:
        issued_books: List of issued book tuples
    """
    if not issued_books:
        print("\nNo currently issued books found.")
        return
    
    print("\n" + "="*110)
    print(f"{'Trans ID':<10} {'Title':<35} {'Author':<25} {'Issue Date':<12} {'Due Date':<12}")
    print("="*110)
    
    today = datetime.now().date()
    
    for book in issued_books:
        trans_id, title, author, issue_date, due_date = book
        due_date_obj = datetime.fromisoformat(due_date).date()
        
        # Mark overdue books
        status_mark = " [OVERDUE]" if due_date_obj < today else ""
        
        print(f"{trans_id:<10} {title:<35} {author:<25} {issue_date:<12} {due_date:<12}{status_mark}")
    
    print("="*110)
