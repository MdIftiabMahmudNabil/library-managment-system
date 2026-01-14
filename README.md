# Library Management System

A comprehensive system to manage library operations including book inventory, member registration, book lending/returning, and tracking overdue books with automated fine calculation.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Target Users](#target-users)
3. [Core Features](#core-features)
4. [Technology Stack](#technology-stack)
5. [Database Schema](#database-schema)
6. [Business Rules](#business-rules)
7. [Project Structure](#project-structure)
8. [Installation Guide](#installation-guide)
9. [How to Use](#how-to-use)
10. [Learning Objectives](#learning-objectives)

---

## Project Overview

This Library Management System is designed to simulate real-world library workflows. It helps manage books, members, and lending operations efficiently. The system automatically calculates fines for overdue books and provides comprehensive reports for library administrators.

**Key Capabilities:**
- Track book inventory with multiple copies
- Register and manage library members
- Issue and return books with due date tracking
- Automatic fine calculation for overdue items
- Generate various reports and analytics

---

## Target Users

This system is ideal for:

- **Small Community Libraries** - Manage local book collections
- **School Libraries** - Track student borrowing activities
- **Book Clubs** - Organize shared reading materials
- **Personal Collections** - Manage home libraries with multiple users

---

## Core Features

### 1. Book Management

- Add new books to the library inventory
- Update existing book information (title, author, ISBN, copies)
- Search books by title or author
- View complete book catalog
- Track total copies and available copies automatically

### 2. Member Management

- Register new members with contact information
- Update member details (name, email, phone)
- Delete inactive members (only if no books are issued)
- Search members by name or email
- View all registered members
- Track member join date

### 3. Lending System

- **Issue Books**: Lend books to members with automatic due date calculation (14 days)
- **Return Books**: Process returns with automatic fine calculation
- **Availability Check**: Prevent issuing when all copies are borrowed
- **Automatic Updates**: Available copies decrease on issue, increase on return
- **Fine Calculation**: Charge 5 BDT per day for overdue books

### 4. Reports and Analytics

- **Overdue Books Report**: List all overdue books with member details and calculated fines
- **Member History**: View complete borrowing history for any member
- **Popular Books**: See most frequently borrowed books
- **Currently Issued Books**: Track all books currently in circulation
- **Fine Summary**: View total fines collected and pending

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **Database** | SQLite | Lightweight relational database, perfect for learning SQL |
| **Backend** | Python 3.x | Easy-to-understand business logic implementation |
| **Date Handling** | datetime module | Calculate due dates and overdue periods |
| **Interface** | Command-line (CLI) | Simple text-based interface focusing on functionality |
| **Version Control** | Git/GitHub | Professional development practice |

---

## Database Schema

The system uses three main tables with relationships:

### Table 1: books

Stores information about library books.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| book_id | INTEGER | Primary Key, Auto-increment | Unique identifier for each book |
| title | TEXT | NOT NULL | Book title |
| author | TEXT | NOT NULL | Author name |
| isbn | TEXT | UNIQUE, NOT NULL | International Standard Book Number |
| total_copies | INTEGER | NOT NULL | Total number of copies owned |
| available_copies | INTEGER | NOT NULL | Copies currently available for lending |

### Table 2: members

Stores library member information.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| member_id | INTEGER | Primary Key, Auto-increment | Unique identifier for each member |
| name | TEXT | NOT NULL | Member's full name |
| email | TEXT | UNIQUE, NOT NULL | Member's email address |
| phone | TEXT | - | Contact phone number |
| join_date | DATE | NOT NULL | Registration date |

### Table 3: transactions

Records all book lending and returning activities.

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| transaction_id | INTEGER | Primary Key, Auto-increment | Unique transaction identifier |
| book_id | INTEGER | Foreign Key to books | Reference to borrowed book |
| member_id | INTEGER | Foreign Key to members | Reference to borrowing member |
| issue_date | DATE | NOT NULL | When book was borrowed |
| due_date | DATE | NOT NULL | Expected return date (issue_date + 14 days) |
| return_date | DATE | Nullable | Actual return date (null if not returned) |
| status | TEXT | 'issued' or 'returned' | Current transaction status |
| fine | REAL | Default 0 | Fine amount for overdue returns |

**Relationships:**
- One book can have many transactions (One-to-Many)
- One member can have many transactions (One-to-Many)
- The transactions table creates a Many-to-Many relationship between books and members

---

## Business Rules

The system enforces the following business rules:

1. **Loan Period**: Books can be borrowed for exactly 14 days
2. **Fine Calculation**: 5 BDT (Bangladeshi Taka) per day for overdue books
3. **Availability**: Cannot issue a book if all copies are already borrowed
4. **Unique ISBN**: Each book must have a unique ISBN number
5. **Unique Email**: Each member must have a unique email address
6. **Automatic Updates**: Available copies automatically adjust during issue/return
7. **Deletion Restriction**: Cannot delete members who have currently issued books

---

## Project Structure

```
library_system/
|
|-- database.py             # Database setup and schema creation
|-- books.py                # Book management functions
|-- members.py              # Member management functions
|-- lending.py              # Issue and return book operations
|-- reports.py              # Analytics and reporting functions
|-- main.py                 # Main menu and CLI interface
|-- demo_data.py            # Script to load sample data for testing
|-- .gitignore              # Git ignore file
|-- README.md               # Project documentation (this file)
|-- library.db              # SQLite database file (auto-generated after first run)
```

**File Descriptions:**

- **database.py**: Creates database connection and initializes all tables
- **books.py**: Add, update, search, and view books
- **members.py**: Register, update, delete, and search members
- **lending.py**: Issue books, return books, calculate fines
- **reports.py**: Generate various reports and statistics
- **main.py**: Command-line interface for user interaction
- **demo_data.py**: Loads sample data for quick testing and demonstration
- **.gitignore**: Specifies files to ignore in version control

---

## Installation Guide

### Prerequisites

- Python 3.6 or higher installed on your system
- Basic familiarity with command line/terminal

### Step-by-Step Installation

1. **Download or Clone the Project**
   ```bash
   # If using Git
   git clone <repository-url>
   cd library_system
   
   # Or simply download and extract the ZIP file
   ```

2. **No Additional Dependencies Required**
   
   This project uses only Python standard library modules:
   - sqlite3 (database)
   - datetime (date handling)
   - sys (system operations)

3. **Option A: Start with Demo Data (Recommended for Testing)**
   
   Load the database with sample books and members:
   ```bash
   python demo_data.py
   ```
   
   This creates the database and adds:
   - 10 sample books
   - 5 sample members
   - 4 sample transactions
   
   Then run the application:
   ```bash
   python main.py
   ```

4. **Option B: Start with Empty Database**
   
   Initialize an empty database:
   ```bash
   python database.py
   ```
   
   Then run the application:
   ```bash
   python main.py
   ```

---

## How to Use

### Quick Start with Demo Data

For the fastest way to explore the system:

```bash
# Load sample data
python demo_data.py

# Start the application
python main.py
```

This gives you 10 books, 5 members, and 4 active transactions to work with immediately.

### Starting the System

1. Open your terminal or command prompt
2. Navigate to the project directory
3. Run: `python main.py`
4. The main menu will appear

### Main Menu Options

```
--- MAIN MENU ---
1.  Book Management
2.  Member Management
3.  Issue Book
4.  Return Book
5.  View Currently Issued Books
6.  View Overdue Books
7.  View Member Borrowing History
8.  View Most Popular Books
9.  View Fine Collection Summary
0.  Exit System
```

### Common Workflows

#### Adding a New Book

1. Select option `1` (Book Management)
2. Select option `1` (Add New Book)
3. Enter book title, author, ISBN, and total copies
4. System confirms addition with book ID

#### Registering a Member

1. Select option `2` (Member Management)
2. Select option `1` (Register New Member)
3. Enter name, email, and phone number
4. System confirms registration with member ID

#### Issuing a Book

1. Select option `3` (Issue Book)
2. Enter Book ID and Member ID
3. System shows book and member details for confirmation
4. Type `yes` to confirm
5. System displays issue date, due date, and transaction ID

#### Returning a Book

1. Select option `4` (Return Book)
2. Enter Transaction ID (received when book was issued)
3. System calculates any fines for late returns
4. Displays return confirmation and fine amount (if applicable)

#### Viewing Reports

- **Overdue Books**: Option `6` - Shows all late returns with fines
- **Borrowing History**: Option `7` - Enter member ID to see their history
- **Popular Books**: Option `8` - Shows most borrowed books
- **Fine Summary**: Option `9` - Total fines collected and pending

### Tips for Users

- **Keep Transaction IDs**: Note the transaction ID when issuing books for easy returns
- **Check Availability**: Use "View All Books" to see available copies before issuing
- **Regular Reports**: Check overdue books regularly to contact members
- **Member Lookup**: Use search functions to quickly find books or members

---

## Learning Objectives

### SQL Skills Developed

- **Table Design**: Creating tables with proper data types and constraints
- **Foreign Keys**: Establishing relationships between tables
- **JOIN Operations**: Combining data from multiple tables
- **Complex Queries**: Writing queries with WHERE, ORDER BY, GROUP BY
- **Aggregate Functions**: Using COUNT, SUM, and other aggregations
- **Date Calculations**: Working with date arithmetic in SQL
- **Transaction Management**: Understanding database transactions

### Python Skills Developed

- **Database Integration**: Using sqlite3 module effectively
- **Date Handling**: Working with datetime for business logic
- **Function Design**: Creating modular, reusable functions
- **Error Handling**: Managing exceptions and validation
- **User Interface**: Building interactive CLI applications
- **Code Organization**: Structuring large projects into modules

### System Design Concepts

- **Entity Relationships**: Understanding Many-to-Many relationships
- **Data Integrity**: Enforcing constraints and validation rules
- **Business Logic**: Implementing real-world rules (loan periods, fines)
- **State Management**: Tracking status changes (issued vs returned)
- **Reporting**: Aggregating data for meaningful insights

### Real-World Skills

- **Project Structure**: Organizing code professionally
- **Documentation**: Writing clear README files
- **Version Control**: Using Git for code management
- **User Experience**: Designing intuitive interfaces
- **Testing**: Validating business rules and edge cases

---

## Future Enhancement Ideas

If you want to expand this project, consider adding:

1. **Authentication System**: Admin and librarian login
2. **Book Categories**: Organize books by genre or subject
3. **Reservation System**: Allow members to reserve books
4. **Email Notifications**: Send reminders for due dates
5. **Export Reports**: Generate PDF or Excel reports
6. **Web Interface**: Create a web-based frontend
7. **Barcode Support**: Scan books and member cards
8. **Multiple Branches**: Support for multiple library locations

---

## Troubleshooting

### Common Issues

**Problem**: "database.py: command not found"
**Solution**: Make sure Python is installed and use `python database.py`

**Problem**: "No module named sqlite3"
**Solution**: SQLite3 comes with Python. Reinstall Python from python.org

**Problem**: Database file not found
**Solution**: Run `python database.py` first to create the database

**Problem**: Permission denied when creating database
**Solution**: Ensure you have write permissions in the project directory

---

## License

This project is created for educational purposes. Feel free to use, modify, and distribute as needed.

---

## Contact and Support

For questions or suggestions about this project:
- Review the code comments in each Python file
- Check the troubleshooting section above
- Experiment with the system to understand its behavior

---

**Last Updated**: January 2026

**Version**: 1.0

---

## Quick Reference Card

### Important IDs to Remember
- **Book ID**: Needed for issuing books (get from "View All Books")
- **Member ID**: Needed for issuing books (get from "View All Members")
- **Transaction ID**: Needed for returning books (provided when book is issued)

### Key Numbers
- Loan Period: 14 days
- Fine Rate: 5 BDT per day
- Status Values: "issued" or "returned"

### Command Examples
```bash
# Load demo data (recommended for first-time users)
python demo_data.py

# Or initialize empty database
python database.py

# Run the system
python main.py
```

---

Thank you for using the Library Management System!