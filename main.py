"""
Library Management System - Main Interface
Command-line interface for managing library operations.
"""

import sys
from database import initialize_database
from books import (add_book, update_book, search_books, view_all_books, 
                   display_books, get_book_by_id)
from members import (register_member, update_member, delete_member, 
                     search_members, view_all_members, display_members, 
                     get_member_by_id)
from lending import (issue_book, return_book, get_member_issued_books, 
                     display_issued_books)
from reports import (list_overdue_books, display_overdue_books, 
                     get_member_borrowing_history, display_borrowing_history,
                     get_most_popular_books, display_popular_books,
                     get_currently_issued_books, display_currently_issued_books,
                     get_fine_collection_summary, display_fine_summary)


def print_header():
    """Print the system header."""
    print("\n" + "="*60)
    print(" "*15 + "LIBRARY MANAGEMENT SYSTEM")
    print("="*60)


def print_menu():
    """Display the main menu."""
    print("\n--- MAIN MENU ---")
    print("1.  Book Management")
    print("2.  Member Management")
    print("3.  Issue Book")
    print("4.  Return Book")
    print("5.  View Currently Issued Books")
    print("6.  View Overdue Books")
    print("7.  View Member Borrowing History")
    print("8.  View Most Popular Books")
    print("9.  View Fine Collection Summary")
    print("0.  Exit System")


def book_management_menu():
    """Handle book management operations."""
    while True:
        print("\n--- BOOK MANAGEMENT ---")
        print("1. Add New Book")
        print("2. Update Book Information")
        print("3. Search Books")
        print("4. View All Books")
        print("5. Back to Main Menu")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            # Add new book
            print("\n--- ADD NEW BOOK ---")
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()
            isbn = input("Enter ISBN: ").strip()
            
            try:
                total_copies = int(input("Enter total number of copies: ").strip())
                if total_copies <= 0:
                    print("Error: Total copies must be greater than 0.")
                    continue
            except ValueError:
                print("Error: Please enter a valid number.")
                continue
            
            add_book(title, author, isbn, total_copies)
        
        elif choice == '2':
            # Update book
            print("\n--- UPDATE BOOK ---")
            try:
                book_id = int(input("Enter book ID to update: ").strip())
            except ValueError:
                print("Error: Please enter a valid book ID.")
                continue
            
            # Show current book details
            book = get_book_by_id(book_id)
            if book:
                print("\nCurrent Book Details:")
                display_books([book])
                
                print("\nEnter new values (press Enter to skip):")
                title = input("New title: ").strip()
                author = input("New author: ").strip()
                isbn = input("New ISBN: ").strip()
                total_copies_str = input("New total copies: ").strip()
                
                title = title if title else None
                author = author if author else None
                isbn = isbn if isbn else None
                total_copies = None
                
                if total_copies_str:
                    try:
                        total_copies = int(total_copies_str)
                        if total_copies <= 0:
                            print("Error: Total copies must be greater than 0.")
                            continue
                    except ValueError:
                        print("Error: Please enter a valid number.")
                        continue
                
                update_book(book_id, title, author, isbn, total_copies)
        
        elif choice == '3':
            # Search books
            print("\n--- SEARCH BOOKS ---")
            print("1. Search by Title")
            print("2. Search by Author")
            search_choice = input("Enter your choice: ").strip()
            
            if search_choice == '1':
                search_term = input("Enter title to search: ").strip()
                results = search_books(search_term, 'title')
                display_books(results)
            elif search_choice == '2':
                search_term = input("Enter author to search: ").strip()
                results = search_books(search_term, 'author')
                display_books(results)
            else:
                print("Invalid choice.")
        
        elif choice == '4':
            # View all books
            print("\n--- ALL BOOKS ---")
            books = view_all_books()
            display_books(books)
        
        elif choice == '5':
            # Back to main menu
            break
        
        else:
            print("Invalid choice. Please try again.")


def member_management_menu():
    """Handle member management operations."""
    while True:
        print("\n--- MEMBER MANAGEMENT ---")
        print("1. Register New Member")
        print("2. Update Member Information")
        print("3. Delete Member")
        print("4. Search Members")
        print("5. View All Members")
        print("6. Back to Main Menu")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            # Register new member
            print("\n--- REGISTER NEW MEMBER ---")
            name = input("Enter member name: ").strip()
            email = input("Enter email: ").strip()
            phone = input("Enter phone number: ").strip()
            
            register_member(name, email, phone)
        
        elif choice == '2':
            # Update member
            print("\n--- UPDATE MEMBER ---")
            try:
                member_id = int(input("Enter member ID to update: ").strip())
            except ValueError:
                print("Error: Please enter a valid member ID.")
                continue
            
            # Show current member details
            member = get_member_by_id(member_id)
            if member:
                print("\nCurrent Member Details:")
                display_members([member])
                
                print("\nEnter new values (press Enter to skip):")
                name = input("New name: ").strip()
                email = input("New email: ").strip()
                phone = input("New phone: ").strip()
                
                name = name if name else None
                email = email if email else None
                phone = phone if phone else None
                
                update_member(member_id, name, email, phone)
        
        elif choice == '3':
            # Delete member
            print("\n--- DELETE MEMBER ---")
            try:
                member_id = int(input("Enter member ID to delete: ").strip())
            except ValueError:
                print("Error: Please enter a valid member ID.")
                continue
            
            # Show member details
            member = get_member_by_id(member_id)
            if member:
                display_members([member])
                confirm = input("\nAre you sure you want to delete this member? (yes/no): ").strip().lower()
                if confirm == 'yes':
                    delete_member(member_id)
        
        elif choice == '4':
            # Search members
            print("\n--- SEARCH MEMBERS ---")
            print("1. Search by Name")
            print("2. Search by Email")
            search_choice = input("Enter your choice: ").strip()
            
            if search_choice == '1':
                search_term = input("Enter name to search: ").strip()
                results = search_members(search_term, 'name')
                display_members(results)
            elif search_choice == '2':
                search_term = input("Enter email to search: ").strip()
                results = search_members(search_term, 'email')
                display_members(results)
            else:
                print("Invalid choice.")
        
        elif choice == '5':
            # View all members
            print("\n--- ALL MEMBERS ---")
            members = view_all_members()
            display_members(members)
        
        elif choice == '6':
            # Back to main menu
            break
        
        else:
            print("Invalid choice. Please try again.")


def issue_book_menu():
    """Handle book issuing."""
    print("\n--- ISSUE BOOK ---")
    
    try:
        book_id = int(input("Enter Book ID: ").strip())
        member_id = int(input("Enter Member ID: ").strip())
    except ValueError:
        print("Error: Please enter valid numeric IDs.")
        return
    
    # Show book and member details
    book = get_book_by_id(book_id)
    member = get_member_by_id(member_id)
    
    if book and member:
        print("\nBook Details:")
        display_books([book])
        print("\nMember Details:")
        display_members([member])
        
        confirm = input("\nProceed with issuing this book? (yes/no): ").strip().lower()
        if confirm == 'yes':
            issue_book(book_id, member_id)
    else:
        if not book:
            print(f"Book with ID {book_id} not found.")
        if not member:
            print(f"Member with ID {member_id} not found.")


def return_book_menu():
    """Handle book returning."""
    print("\n--- RETURN BOOK ---")
    
    try:
        transaction_id = int(input("Enter Transaction ID: ").strip())
    except ValueError:
        print("Error: Please enter a valid transaction ID.")
        return
    
    return_book(transaction_id)


def view_member_history_menu():
    """View member borrowing history."""
    print("\n--- MEMBER BORROWING HISTORY ---")
    
    try:
        member_id = int(input("Enter Member ID: ").strip())
    except ValueError:
        print("Error: Please enter a valid member ID.")
        return
    
    member = get_member_by_id(member_id)
    if member:
        member_name = member[1]
        history = get_member_borrowing_history(member_id)
        display_borrowing_history(history, member_name)
        
        # Also show currently issued books
        issued = get_member_issued_books(member_id)
        if issued:
            print(f"\n--- CURRENTLY ISSUED BOOKS ---")
            display_issued_books(issued)
    else:
        print(f"Member with ID {member_id} not found.")


def main():
    """Main function to run the library management system."""
    # Initialize database on first run
    initialize_database()
    
    print_header()
    print("Welcome to the Library Management System!")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            book_management_menu()
        
        elif choice == '2':
            member_management_menu()
        
        elif choice == '3':
            issue_book_menu()
        
        elif choice == '4':
            return_book_menu()
        
        elif choice == '5':
            print("\n--- CURRENTLY ISSUED BOOKS ---")
            issued_books = get_currently_issued_books()
            display_currently_issued_books(issued_books)
        
        elif choice == '6':
            print("\n--- OVERDUE BOOKS ---")
            overdue_books = list_overdue_books()
            display_overdue_books(overdue_books)
        
        elif choice == '7':
            view_member_history_menu()
        
        elif choice == '8':
            print("\n--- MOST POPULAR BOOKS ---")
            try:
                limit = input("Enter number of books to display (default 10): ").strip()
                limit = int(limit) if limit else 10
            except ValueError:
                limit = 10
            
            popular_books = get_most_popular_books(limit)
            display_popular_books(popular_books)
        
        elif choice == '9':
            print("\n--- FINE COLLECTION SUMMARY ---")
            summary = get_fine_collection_summary()
            display_fine_summary(summary)
        
        elif choice == '0':
            print("\nThank you for using the Library Management System!")
            print("Goodbye!")
            sys.exit(0)
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
