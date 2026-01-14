"""
Reports and Analytics Module
Provides various reports and analytics for the library system.
"""

import sqlite3
from datetime import datetime
from database import create_connection


def list_overdue_books():
    """
    List all currently overdue books with member details.
    
    Returns:
        List of overdue book transactions
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    today = datetime.now().date().isoformat()
    
    try:
        cursor.execute('''
            SELECT t.transaction_id, b.title, b.author, m.name, m.email, m.phone,
                   t.issue_date, t.due_date,
                   julianday(?) - julianday(t.due_date) as days_overdue
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.status = 'issued' AND t.due_date < ?
            ORDER BY days_overdue DESC
        ''', (today, today))
        
        results = cursor.fetchall()
        return results
        
    except sqlite3.Error as e:
        print(f"Error retrieving overdue books: {e}")
        return []
    finally:
        conn.close()


def display_overdue_books(overdue_books, fine_per_day=5):
    """
    Display overdue books with calculated fines.
    
    Args:
        overdue_books: List of overdue book tuples
        fine_per_day: Fine amount per day (default 5 BDT)
    """
    if not overdue_books:
        print("\nNo overdue books found. All books are returned on time!")
        return
    
    print("\n" + "="*140)
    print(f"{'Trans ID':<10} {'Book Title':<30} {'Member Name':<20} {'Email':<30} {'Days Over':<10} {'Fine (BDT)':<12}")
    print("="*140)
    
    total_fine = 0
    
    for book in overdue_books:
        trans_id, title, author, member_name, email, phone, issue_date, due_date, days_overdue = book
        days_overdue = int(days_overdue)
        fine = days_overdue * fine_per_day
        total_fine += fine
        
        print(f"{trans_id:<10} {title[:28]:<30} {member_name[:18]:<20} {email[:28]:<30} {days_overdue:<10} {fine:<12}")
    
    print("="*140)
    print(f"Total Outstanding Fines: {total_fine} BDT")


def get_member_borrowing_history(member_id):
    """
    Get complete borrowing history for a member.
    
    Args:
        member_id: ID of the member
    
    Returns:
        List of all transactions for the member
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT t.transaction_id, b.title, b.author, t.issue_date, 
                   t.due_date, t.return_date, t.status, t.fine
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            WHERE t.member_id = ?
            ORDER BY t.issue_date DESC
        ''', (member_id,))
        
        return cursor.fetchall()
        
    except sqlite3.Error as e:
        print(f"Error retrieving borrowing history: {e}")
        return []
    finally:
        conn.close()


def display_borrowing_history(history, member_name="Member"):
    """
    Display member's borrowing history.
    
    Args:
        history: List of transaction tuples
        member_name: Name of the member
    """
    if not history:
        print(f"\nNo borrowing history found for {member_name}.")
        return
    
    print(f"\n{'='*130}")
    print(f"Borrowing History for: {member_name}")
    print("="*130)
    print(f"{'Trans ID':<10} {'Book Title':<30} {'Issue Date':<12} {'Due Date':<12} {'Return Date':<12} {'Status':<10} {'Fine':<8}")
    print("="*130)
    
    total_fine = 0
    
    for record in history:
        trans_id, title, author, issue_date, due_date, return_date, status, fine = record
        return_date_display = return_date if return_date else "Not Returned"
        fine_display = f"{fine} BDT" if fine > 0 else "-"
        total_fine += fine if fine else 0
        
        print(f"{trans_id:<10} {title[:28]:<30} {issue_date:<12} {due_date:<12} {return_date_display:<12} {status:<10} {fine_display:<8}")
    
    print("="*130)
    if total_fine > 0:
        print(f"Total Fines Paid: {total_fine} BDT")


def get_most_popular_books(limit=10):
    """
    Get most borrowed books.
    
    Args:
        limit: Number of books to return
    
    Returns:
        List of most popular books
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT b.book_id, b.title, b.author, COUNT(t.transaction_id) as borrow_count
            FROM books b
            LEFT JOIN transactions t ON b.book_id = t.book_id
            GROUP BY b.book_id, b.title, b.author
            HAVING borrow_count > 0
            ORDER BY borrow_count DESC, b.title
            LIMIT ?
        ''', (limit,))
        
        return cursor.fetchall()
        
    except sqlite3.Error as e:
        print(f"Error retrieving popular books: {e}")
        return []
    finally:
        conn.close()


def display_popular_books(books):
    """
    Display most popular books.
    
    Args:
        books: List of book tuples with borrow count
    """
    if not books:
        print("\nNo borrowing data available yet.")
        return
    
    print("\n" + "="*100)
    print(f"{'Rank':<6} {'Book Title':<40} {'Author':<30} {'Times Borrowed':<15}")
    print("="*100)
    
    for idx, book in enumerate(books, 1):
        book_id, title, author, borrow_count = book
        print(f"{idx:<6} {title:<40} {author:<30} {borrow_count:<15}")
    
    print("="*100)


def get_currently_issued_books():
    """
    Get all currently issued books.
    
    Returns:
        List of currently issued books
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT t.transaction_id, b.title, b.author, m.name, m.email,
                   t.issue_date, t.due_date
            FROM transactions t
            JOIN books b ON t.book_id = b.book_id
            JOIN members m ON t.member_id = m.member_id
            WHERE t.status = 'issued'
            ORDER BY t.due_date
        ''')
        
        return cursor.fetchall()
        
    except sqlite3.Error as e:
        print(f"Error retrieving issued books: {e}")
        return []
    finally:
        conn.close()


def display_currently_issued_books(issued_books):
    """
    Display all currently issued books.
    
    Args:
        issued_books: List of issued book tuples
    """
    if not issued_books:
        print("\nNo books are currently issued.")
        return
    
    print("\n" + "="*130)
    print(f"{'Trans ID':<10} {'Book Title':<30} {'Author':<20} {'Member':<20} {'Issue Date':<12} {'Due Date':<12}")
    print("="*130)
    
    today = datetime.now().date()
    
    for book in issued_books:
        trans_id, title, author, member_name, email, issue_date, due_date = book
        due_date_obj = datetime.fromisoformat(due_date).date()
        
        # Mark overdue
        status_mark = " [OVERDUE]" if due_date_obj < today else ""
        
        print(f"{trans_id:<10} {title[:28]:<30} {author[:18]:<20} {member_name[:18]:<20} {issue_date:<12} {due_date:<12}{status_mark}")
    
    print("="*130)
    print(f"Total Books Currently Issued: {len(issued_books)}")


def get_fine_collection_summary():
    """
    Get summary of all fines collected.
    
    Returns:
        Dictionary with fine statistics
    """
    conn = create_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor()
    
    try:
        # Total fines collected
        cursor.execute('''
            SELECT SUM(fine) as total_fines, COUNT(*) as fine_count
            FROM transactions
            WHERE fine > 0 AND status = 'returned'
        ''')
        
        result = cursor.fetchone()
        total_fines = result[0] if result[0] else 0
        fine_count = result[1] if result[1] else 0
        
        # Pending fines (overdue books not yet returned)
        today = datetime.now().date().isoformat()
        cursor.execute('''
            SELECT COUNT(*) as overdue_count,
                   SUM((julianday(?) - julianday(due_date)) * 5) as pending_fines
            FROM transactions
            WHERE status = 'issued' AND due_date < ?
        ''', (today, today))
        
        pending_result = cursor.fetchone()
        overdue_count = pending_result[0] if pending_result[0] else 0
        pending_fines = pending_result[1] if pending_result[1] else 0
        
        return {
            'total_fines_collected': total_fines,
            'transactions_with_fines': fine_count,
            'overdue_books': overdue_count,
            'pending_fines': pending_fines
        }
        
    except sqlite3.Error as e:
        print(f"Error calculating fine summary: {e}")
        return None
    finally:
        conn.close()


def display_fine_summary(summary):
    """
    Display fine collection summary.
    
    Args:
        summary: Dictionary with fine statistics
    """
    if summary is None:
        print("\nError retrieving fine summary.")
        return
    
    print("\n" + "="*60)
    print("FINE COLLECTION SUMMARY")
    print("="*60)
    print(f"Total Fines Collected:        {summary['total_fines_collected']:.2f} BDT")
    print(f"Transactions with Fines:      {summary['transactions_with_fines']}")
    print(f"Currently Overdue Books:      {summary['overdue_books']}")
    print(f"Pending Fines (Not Yet Paid): {summary['pending_fines']:.2f} BDT")
    print("="*60)
    print(f"Total Expected Revenue:       {summary['total_fines_collected'] + summary['pending_fines']:.2f} BDT")
    print("="*60)
