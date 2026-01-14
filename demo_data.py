"""
Demo Data Script for Library Management System
Run this script to populate the database with sample data for testing.
"""

from database import initialize_database
from books import add_book
from members import register_member
from lending import issue_book

def load_demo_data():
    """
    Load sample books, members, and transactions into the database.
    Perfect for testing and demonstrating the system.
    """
    print("\n" + "="*60)
    print("  Loading Demo Data into Library Management System")
    print("="*60)
    
    # Initialize database first
    print("\nInitializing database...")
    initialize_database()
    
    # Add sample books
    print("\nAdding sample books...")
    books_added = [
        add_book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565", 3),
        add_book("To Kill a Mockingbird", "Harper Lee", "978-0061120084", 2),
        add_book("1984", "George Orwell", "978-0451524935", 4),
        add_book("Pride and Prejudice", "Jane Austen", "978-0141439518", 2),
        add_book("The Catcher in the Rye", "J.D. Salinger", "978-0316769174", 3),
        add_book("The Hobbit", "J.R.R. Tolkien", "978-0547928227", 5),
        add_book("Harry Potter and the Sorcerer's Stone", "J.K. Rowling", "978-0439708180", 4),
        add_book("The Da Vinci Code", "Dan Brown", "978-0307474278", 2),
        add_book("The Alchemist", "Paulo Coelho", "978-0062315007", 3),
        add_book("The Little Prince", "Antoine de Saint-Exupéry", "978-0156012195", 2),
    ]
    
    books_count = sum(1 for book in books_added if book)
    print(f"✓ {books_count} books added successfully")
    
    # Add sample members
    print("\nRegistering sample members...")
    members_added = [
        register_member("John Smith", "john.smith@email.com", "01712345678"),
        register_member("Sarah Johnson", "sarah.j@email.com", "01723456789"),
        register_member("Michael Brown", "michael.b@email.com", "01734567890"),
        register_member("Emily Davis", "emily.d@email.com", "01745678901"),
        register_member("David Wilson", "david.w@email.com", "01756789012"),
    ]
    
    members_count = sum(1 for member in members_added if member)
    print(f"✓ {members_count} members registered successfully")
    
    # Issue some books to create sample transactions
    print("\nCreating sample transactions...")
    transactions = [
        issue_book(1, 1),  # The Great Gatsby to John Smith
        issue_book(3, 2),  # 1984 to Sarah Johnson
        issue_book(6, 1),  # The Hobbit to John Smith
        issue_book(7, 3),  # Harry Potter to Michael Brown
    ]
    
    transactions_count = sum(1 for trans in transactions if trans)
    print(f"✓ {transactions_count} books issued successfully")
    
    # Print summary
    print("\n" + "="*60)
    print("  DEMO DATA LOADED SUCCESSFULLY!")
    print("="*60)
    print("\nSummary:")
    print(f"  - {books_count} books in library")
    print(f"  - {members_count} members registered")
    print(f"  - {transactions_count} books currently issued")
    print("\nYou can now run 'python main.py' to explore the system.")
    print("\nSample actions to try:")
    print("  - View all books (Option 1 > 4)")
    print("  - View all members (Option 2 > 5)")
    print("  - View currently issued books (Option 5)")
    print("  - Issue more books (Option 3)")
    print("  - Return a book (Option 4 - use Transaction IDs 1-4)")
    print("="*60)

if __name__ == "__main__":
    load_demo_data()
