
import requests
import sqlite3

# API URL to get books related to Python
url = "https://openlibrary.org/search.json"

params = {
    "q": "python",
    "limit": 10
}

# Fetch data from API
try:
    response = requests.get(url, params=params, timeout=20)

    if response.status_code == 200:
        data = response.json()
        books = data["docs"]

        print("Data fetched successfully from API!")

        # Connect to SQLite database
        conn = sqlite3.connect("src/python_data_assignment/problem_1_books_api/books.db")
        cursor = conn.cursor()

        # Create books table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author TEXT,
                publication_year INTEGER
            )
        """)

        # Clear old records so that data is not duplicated
        cursor.execute("DELETE FROM books")

        # Insert book details into database
        for book in books:

            title = book.get("title", "Unknown")

            author_list = book.get("author_name", [])
            if author_list:
                author = ", ".join(author_list)
            else:
                author = "Unknown"

            year = book.get("first_publish_year")

            cursor.execute("""
                INSERT INTO books (title, author, publication_year)
                VALUES (?, ?, ?)
            """, (title, author, year))

        # Save changes
        conn.commit()

        print("Book data inserted into database successfully!")

        # Display books from database
        cursor.execute("SELECT * FROM books")
        records = cursor.fetchall()

        print("\n------ BOOK DETAILS ------")

        for book in records:
            print("\nBook ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Publication Year:", book[3] if book[3] is not None else "Unknown")

        print("\nTotal books:", len(records))

        # Close database connection
        conn.close()

    else:
        print("Failed to fetch data from API.")
        print("Status Code:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Error while connecting to API:", e)

except Exception as e:
    print("An error occurred:", e)
