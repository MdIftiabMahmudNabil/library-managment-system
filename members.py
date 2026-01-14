"""
Member Management Module
Handles all operations related to library members.
"""

import sqlite3
from datetime import datetime
from database import create_connection


def register_member(name, email, phone):
    """
    Register a new library member.
    
    Args:
        name: Member's full name
        email: Member's email (must be unique)
        phone: Member's phone number
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    join_date = datetime.now().date().isoformat()
    
    try:
        cursor.execute('''
            INSERT INTO members (name, email, phone, join_date)
            VALUES (?, ?, ?, ?)
        ''', (name, email, phone, join_date))
        
        conn.commit()
        print(f"Member '{name}' registered successfully with ID: {cursor.lastrowid}")
        return True
        
    except sqlite3.IntegrityError:
        print(f"Error: A member with email '{email}' already exists in the system.")
        return False
    except sqlite3.Error as e:
        print(f"Error registering member: {e}")
        return False
    finally:
        conn.close()


def update_member(member_id, name=None, email=None, phone=None):
    """
    Update member information.
    
    Args:
        member_id: ID of the member to update
        name: New name (optional)
        email: New email (optional)
        phone: New phone (optional)
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    
    try:
        # Check if member exists
        cursor.execute('SELECT member_id FROM members WHERE member_id = ?', (member_id,))
        if cursor.fetchone() is None:
            print(f"Error: Member with ID {member_id} not found.")
            return False
        
        # Build update query dynamically
        updates = []
        params = []
        
        if name is not None:
            updates.append("name = ?")
            params.append(name)
        
        if email is not None:
            updates.append("email = ?")
            params.append(email)
        
        if phone is not None:
            updates.append("phone = ?")
            params.append(phone)
        
        if not updates:
            print("No updates provided.")
            return False
        
        params.append(member_id)
        query = f"UPDATE members SET {', '.join(updates)} WHERE member_id = ?"
        
        cursor.execute(query, params)
        conn.commit()
        
        print(f"Member ID {member_id} updated successfully.")
        return True
        
    except sqlite3.IntegrityError:
        print(f"Error: Email must be unique.")
        return False
    except sqlite3.Error as e:
        print(f"Error updating member: {e}")
        return False
    finally:
        conn.close()


def delete_member(member_id):
    """
    Delete a member from the system.
    Only allowed if member has no currently issued books.
    
    Args:
        member_id: ID of the member to delete
    
    Returns:
        True if successful, False otherwise
    """
    conn = create_connection()
    if conn is None:
        return False
    
    cursor = conn.cursor()
    
    try:
        # Check if member has any issued books
        cursor.execute('''
            SELECT COUNT(*) FROM transactions
            WHERE member_id = ? AND status = 'issued'
        ''', (member_id,))
        
        issued_count = cursor.fetchone()[0]
        
        if issued_count > 0:
            print(f"Error: Cannot delete member. They have {issued_count} book(s) currently issued.")
            return False
        
        # Delete the member
        cursor.execute('DELETE FROM members WHERE member_id = ?', (member_id,))
        
        if cursor.rowcount == 0:
            print(f"Error: Member with ID {member_id} not found.")
            return False
        
        conn.commit()
        print(f"Member ID {member_id} deleted successfully.")
        return True
        
    except sqlite3.Error as e:
        print(f"Error deleting member: {e}")
        return False
    finally:
        conn.close()


def search_members(search_term, search_by='name'):
    """
    Search for members by name or email.
    
    Args:
        search_term: The term to search for
        search_by: 'name' or 'email'
    
    Returns:
        List of matching members
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        if search_by == 'name':
            cursor.execute('''
                SELECT member_id, name, email, phone, join_date
                FROM members
                WHERE name LIKE ?
            ''', (f'%{search_term}%',))
        elif search_by == 'email':
            cursor.execute('''
                SELECT member_id, name, email, phone, join_date
                FROM members
                WHERE email LIKE ?
            ''', (f'%{search_term}%',))
        else:
            print("Invalid search type. Use 'name' or 'email'.")
            return []
        
        results = cursor.fetchall()
        return results
        
    except sqlite3.Error as e:
        print(f"Error searching members: {e}")
        return []
    finally:
        conn.close()


def view_all_members():
    """
    View all members in the library.
    
    Returns:
        List of all members
    """
    conn = create_connection()
    if conn is None:
        return []
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT member_id, name, email, phone, join_date
            FROM members
            ORDER BY name
        ''')
        
        results = cursor.fetchall()
        return results
        
    except sqlite3.Error as e:
        print(f"Error retrieving members: {e}")
        return []
    finally:
        conn.close()


def display_members(members):
    """
    Display members in a formatted table.
    
    Args:
        members: List of member tuples
    """
    if not members:
        print("\nNo members found.")
        return
    
    print("\n" + "="*100)
    print(f"{'ID':<5} {'Name':<30} {'Email':<35} {'Phone':<15} {'Join Date':<12}")
    print("="*100)
    
    for member in members:
        member_id, name, email, phone, join_date = member
        phone_display = phone if phone else "N/A"
        print(f"{member_id:<5} {name:<30} {email:<35} {phone_display:<15} {join_date:<12}")
    
    print("="*100)


def get_member_by_id(member_id):
    """
    Get member details by ID.
    
    Args:
        member_id: ID of the member
    
    Returns:
        Member tuple or None
    """
    conn = create_connection()
    if conn is None:
        return None
    
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            SELECT member_id, name, email, phone, join_date
            FROM members
            WHERE member_id = ?
        ''', (member_id,))
        
        return cursor.fetchone()
        
    except sqlite3.Error as e:
        print(f"Error retrieving member: {e}")
        return None
    finally:
        conn.close()
