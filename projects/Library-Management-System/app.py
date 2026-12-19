
import mysql.connector
from mysql.connector import Error
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date, timedelta
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import os

# =====================================================
# LIBRARY MANAGEMENT SYSTEM
# Python + MySQL + Pandas + Matplotlib + OpenPyXL
# =====================================================

DB_NAME = "library_management_db"

# -----------------------------------------------------
# 1. DATABASE CONNECTION AND TABLE CREATION
# -----------------------------------------------------

def connect_database():

    try:
        # First connect without selecting database
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            port=3306
        )

        cursor = conn.cursor()

        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"
        )

        cursor.close()
        conn.close()

        # Connect with selected database
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin",
            port=3306,
            database=DB_NAME
        )

        cursor = conn.cursor()

        # Books table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                book_id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(150) NOT NULL,
                author VARCHAR(100) NOT NULL,
                category VARCHAR(100) NOT NULL,
                status ENUM('Available','Issued')
                    DEFAULT 'Available'
            )
        """)

        # Book issue records
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS book_issues (
                issue_id INT AUTO_INCREMENT PRIMARY KEY,
                book_id INT NOT NULL,
                student_name VARCHAR(100) NOT NULL,
                issue_date DATE NOT NULL,
                return_date DATE,
                status ENUM('Issued','Returned')
                    DEFAULT 'Issued',
                FOREIGN KEY (book_id)
                    REFERENCES books(book_id)
            )
        """)

        conn.commit()
        cursor.close()

        return conn

    except Error as e:
        print("Database Connection Error:", e)
        return None


conn = connect_database()


# -----------------------------------------------------
# 2. SAMPLE DATA GENERATION
# -----------------------------------------------------

def generate_sample_data():

    if conn is None:
        return

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM books")
    total = cursor.fetchone()[0]

    if total == 0:

        sample_books = [
            ("Python Programming", "Guido Rossum", "Programming"),
            ("Learning Java", "James Gosling", "Programming"),
            ("Web Development", "Jon Duckett", "Web Development"),
            ("Data Science", "Wes McKinney", "Data Science"),
            ("Database Management", "Abraham Silberschatz", "Database"),
            ("Artificial Intelligence", "Stuart Russell", "AI"),
            ("Machine Learning", "Tom Mitchell", "Data Science"),
            ("HTML and CSS", "Jon Duckett", "Web Development"),
            ("C Programming", "Dennis Ritchie", "Programming"),
            ("SQL Fundamentals", "John Viescas", "Database")
        ]

        cursor.executemany("""
            INSERT INTO books (title, author, category)
            VALUES (%s, %s, %s)
        """, sample_books)

        conn.commit()

        # Get generated book IDs
        cursor.execute("SELECT book_id FROM books ORDER BY book_id")
        book_ids = [row[0] for row in cursor.fetchall()]

        # Generate two sample issue records
        today = date.today()

        sample_issues = [
            (book_ids[0], "Rahul Sharma", today - timedelta(days=5)),
            (book_ids[2], "Priya Patel", today - timedelta(days=3)),
            (book_ids[5], "Amit Shah", today - timedelta(days=1))
        ]

        cursor.executemany("""
            INSERT INTO book_issues
            (book_id, student_name, issue_date, status)
            VALUES (%s, %s, %s, 'Issued')
        """, sample_issues)

        # Update book availability
        cursor.executemany("""
            UPDATE books
            SET status = 'Issued'
            WHERE book_id = %s
        """, [(item[0],) for item in sample_issues])

        conn.commit()

        print("\nSample books and issue records generated!")

    cursor.close()


# -----------------------------------------------------
# 3. ADD BOOK
# -----------------------------------------------------

def add_book():

    print("\n========== ADD NEW BOOK ==========")

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()
    category = input("Enter Category: ").strip()

    if not title or not author or not category:
        print("All fields are required!")
        return

    cursor = conn.cursor()

    query = """
        INSERT INTO books (title, author, category)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (title, author, category))

    conn.commit()

    print("Book Added Successfully!")
    print("Book ID:", cursor.lastrowid)

    cursor.close()


# -----------------------------------------------------
# 4. DISPLAY ALL BOOKS
# -----------------------------------------------------

def display_books():

    print("\n========== ALL BOOK RECORDS ==========")

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM books ORDER BY book_id")

    records = cursor.fetchall()

    if not records:
        print("No books available!")
    else:
        df = pd.DataFrame(records)
        print(df.to_string(index=False))

    cursor.close()


# -----------------------------------------------------
# 5. SEARCH BOOK
# -----------------------------------------------------

def search_book():

    print("\n========== SEARCH BOOK ==========")

    keyword = input("Enter Book ID or Title: ").strip()

    cursor = conn.cursor(dictionary=True)

    if keyword.isdigit():

        cursor.execute(
            "SELECT * FROM books WHERE book_id = %s",
            (int(keyword),)
        )

    else:

        cursor.execute(
            "SELECT * FROM books WHERE title LIKE %s",
            (f"%{keyword}%",)
        )

    records = cursor.fetchall()

    if records:
        print(pd.DataFrame(records).to_string(index=False))
    else:
        print("Book Not Found!")

    cursor.close()


# -----------------------------------------------------
# 6. UPDATE BOOK
# -----------------------------------------------------

def update_book():

    print("\n========== UPDATE BOOK ==========")

    try:
        book_id = int(input("Enter Book ID: "))
    except ValueError:
        print("Invalid Book ID!")
        return

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM books WHERE book_id = %s",
        (book_id,)
    )

    book = cursor.fetchone()

    if not book:
        print("Book Not Found!")
        cursor.close()
        return

    print("Current Details:", book)

    title = input("Enter New Title: ").strip()
    author = input("Enter New Author: ").strip()
    category = input("Enter New Category: ").strip()

    # Keep existing value when input is empty
    title = title if title else book["title"]
    author = author if author else book["author"]
    category = category if category else book["category"]

    cursor.execute("""
        UPDATE books
        SET title=%s, author=%s, category=%s
        WHERE book_id=%s
    """, (title, author, category, book_id))

    conn.commit()

    print("Book Updated Successfully!")

    cursor.close()


# -----------------------------------------------------
# 7. DELETE BOOK
# -----------------------------------------------------

def delete_book():

    print("\n========== DELETE BOOK ==========")

    try:
        book_id = int(input("Enter Book ID: "))
    except ValueError:
        print("Invalid Book ID!")
        return

    cursor = conn.cursor()

    # Do not delete books having issue history
    cursor.execute("""
        SELECT COUNT(*)
        FROM book_issues
        WHERE book_id = %s
    """, (book_id,))

    issue_count = cursor.fetchone()[0]

    if issue_count > 0:
        print("Cannot delete! This book has issue history.")
        cursor.close()
        return

    cursor.execute(
        "DELETE FROM books WHERE book_id = %s",
        (book_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Book Deleted Successfully!")
    else:
        print("Book ID Not Found!")

    cursor.close()


# -----------------------------------------------------
# 8. ISSUE BOOK
# -----------------------------------------------------

def issue_book():

    print("\n========== ISSUE BOOK ==========")

    try:
        book_id = int(input("Enter Book ID: "))
    except ValueError:
        print("Invalid Book ID!")
        return

    student_name = input("Enter Student Name: ").strip()

    if not student_name:
        print("Student name is required!")
        return

    cursor = conn.cursor()

    cursor.execute("""
        SELECT status FROM books
        WHERE book_id = %s
    """, (book_id,))

    result = cursor.fetchone()

    if result is None:
        print("Book Not Found!")
        cursor.close()
        return

    if result[0] == "Issued":
        print("Sorry! This Book Is Already Issued.")
        cursor.close()
        return

    cursor.execute("""
        INSERT INTO book_issues
        (book_id, student_name, issue_date, status)
        VALUES (%s, %s, %s, 'Issued')
    """, (book_id, student_name, date.today()))

    cursor.execute("""
        UPDATE books
        SET status = 'Issued'
        WHERE book_id = %s
    """, (book_id,))

    conn.commit()

    print("Book Issued Successfully!")

    cursor.close()


# -----------------------------------------------------
# 9. RETURN BOOK
# -----------------------------------------------------

def return_book():

    print("\n========== RETURN BOOK ==========")

    try:
        issue_id = int(input("Enter Issue ID: "))
    except ValueError:
        print("Invalid Issue ID!")
        return

    cursor = conn.cursor()

    cursor.execute("""
        SELECT book_id FROM book_issues
        WHERE issue_id = %s AND status = 'Issued'
    """, (issue_id,))

    result = cursor.fetchone()

    if not result:
        print("Active Issue Record Not Found!")
        cursor.close()
        return

    book_id = result[0]

    cursor.execute("""
        UPDATE book_issues
        SET status = 'Returned', return_date = %s
        WHERE issue_id = %s
    """, (date.today(), issue_id))

    cursor.execute("""
        UPDATE books
        SET status = 'Available'
        WHERE book_id = %s
    """, (book_id,))

    conn.commit()

    print("Book Returned Successfully!")

    cursor.close()


# -----------------------------------------------------
# 10. DISPLAY ISSUE DETAILS
# -----------------------------------------------------

def issue_details():

    print("\n========== BOOK ISSUE DETAILS ==========")

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            i.issue_id,
            i.book_id,
            b.title,
            i.student_name,
            i.issue_date,
            i.return_date,
            i.status
        FROM book_issues i
        INNER JOIN books b
        ON i.book_id = b.book_id
        ORDER BY i.issue_id DESC
    """)

    records = cursor.fetchall()

    if records:
        df = pd.DataFrame(records)
        print(df.to_string(index=False))
    else:
        print("No Issue Records Found!")

    cursor.close()


# -----------------------------------------------------
# 11. BOOK STATUS REPORT
# -----------------------------------------------------

def book_status():

    print("\n========== BOOK STATUS REPORT ==========")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM books
        GROUP BY status
    """)

    records = cursor.fetchall()

    total = sum(row[1] for row in records)

    print("Total Books:", total)

    for status, count in records:
        print(f"{status}: {count}")

    cursor.close()


# -----------------------------------------------------
# 12. BOOK STATUS PIE CHART
# -----------------------------------------------------

def book_pie_chart():

    print("\n========== BOOK AVAILABILITY CHART ==========")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM books
        GROUP BY status
    """)

    records = cursor.fetchall()

    cursor.close()

    if not records:
        print("No Data Available!")
        return

    status = [row[0] for row in records]
    counts = [row[1] for row in records]

    plt.figure(figsize=(8, 6))

    plt.pie(
        counts,
        labels=status,
        autopct="%1.1f%%",
        startangle=90,
        explode=[0.05] * len(counts),
        shadow=True
    )

    plt.title("Library Book Availability Report")
    plt.legend(status, loc="best")
    plt.axis("equal")

    plt.tight_layout()
    plt.show()


# -----------------------------------------------------
# 13. EXPORT DATA TO EXCEL
# -----------------------------------------------------

def export_excel(query, filename, sheet_name):

    try:

        df = pd.read_sql(query, conn)

        if df.empty:
            print("No Data Available For Excel Export!")
            return

        with pd.ExcelWriter(
            filename,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

            worksheet = writer.sheets[sheet_name]

            # Format Excel heading
            for cell in worksheet[1]:

                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="2874A6"
                )

                cell.alignment = Alignment(
                    horizontal="center"
                )

            # Automatic column width
            for column in worksheet.columns:

                max_length = 0
                column_letter = get_column_letter(
                    column[0].column
                )

                for cell in column:

                    if cell.value is not None:
                        max_length = max(
                            max_length,
                            len(str(cell.value))
                        )

                worksheet.column_dimensions[
                    column_letter
                ].width = min(max_length + 4, 40)

            worksheet.freeze_panes = "A2"
            worksheet.auto_filter.ref = worksheet.dimensions

        print(f"Excel Generated Successfully: {filename}")

    except Exception as e:
        print("Excel Export Error:", e)


# -----------------------------------------------------
# 14. EXPORT ALL BOOKS
# -----------------------------------------------------

def export_all_books():

    query = """
        SELECT
            book_id,
            title,
            author,
            category,
            status
        FROM books
        ORDER BY book_id
    """

    export_excel(
        query,
        "library_all_books.xlsx",
        "All Books"
    )


# -----------------------------------------------------
# 15. EXPORT ISSUED BOOK DETAILS
# -----------------------------------------------------

def export_issued_books():

    query = """
        SELECT
            i.issue_id,
            b.book_id,
            b.title AS book_title,
            b.author,
            b.category,
            i.student_name,
            i.issue_date,
            i.return_date,
            i.status AS issue_status
        FROM book_issues i
        INNER JOIN books b
        ON i.book_id = b.book_id
        ORDER BY i.issue_id DESC
    """

    export_excel(
        query,
        "library_issued_books.xlsx",
        "Issue Details"
    )


# -----------------------------------------------------
# 16. EXPORT CURRENTLY ISSUED BOOKS
# -----------------------------------------------------

def export_current_issues():

    query = """
        SELECT
            i.issue_id,
            b.book_id,
            b.title,
            i.student_name,
            i.issue_date,
            i.status
        FROM book_issues i
        INNER JOIN books b
        ON i.book_id = b.book_id
        WHERE i.status = 'Issued'
        ORDER BY i.issue_date DESC
    """

    export_excel(
        query,
        "library_currently_issued.xlsx",
        "Currently Issued"
    )


# -----------------------------------------------------
# 17. MAIN MENU
# -----------------------------------------------------

def main_menu():

    if conn is None:
        print("Unable to connect to MySQL!")
        return

    generate_sample_data()

    while True:

        print("\n")
        print("=" * 55)
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("=" * 55)

        print("""
        1.  Add New Book
        2.  Display All Books
        3.  Search Book
        4.  Update Book
        5.  Delete Book

        6.  Issue Book
        7.  Return Book
        8.  Display Issue Details

        9.  Book Status Report
        10. Show Book Availability Pie Chart

        11. Export All Books To Excel
        12. Export Issue History To Excel
        13. Export Currently Issued Books To Excel

        0.  Exit Application
        """)

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            display_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            update_book()

        elif choice == "5":
            delete_book()

        elif choice == "6":
            issue_book()

        elif choice == "7":
            return_book()

        elif choice == "8":
            issue_details()

        elif choice == "9":
            book_status()

        elif choice == "10":
            book_pie_chart()

        elif choice == "11":
            export_all_books()

        elif choice == "12":
            export_issued_books()

        elif choice == "13":
            export_current_issues()

        elif choice == "0":
            print("\nThank You For Using Library Management System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# -----------------------------------------------------
# 18. APPLICATION ENTRY POINT
# -----------------------------------------------------

if __name__ == "__main__":

    try:
        main_menu()

    except KeyboardInterrupt:
        print("\nApplication Interrupted.")

    except Error as e:
        print("MySQL Error:", e)

    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print("MySQL Connection Closed.")
