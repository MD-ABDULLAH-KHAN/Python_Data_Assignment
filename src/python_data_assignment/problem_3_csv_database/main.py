
import csv
import sqlite3

# Connecting to database
conn = sqlite3.connect("src/python_data_assignment/problem_3_csv_database/users.db")
cur = conn.cursor()

# Creating table
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    age INTEGER,
    city TEXT
)
""")

# Removing old data
cur.execute("DELETE FROM users")

# Reading data from CSV file
with open("src/python_data_assignment/problem_3_csv_database/users.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cur.execute(
            "INSERT INTO users (name, email, age, city) VALUES (?, ?, ?, ?)",
            (row["name"], row["email"], int(row["age"]), row["city"])
        )

# Saving data
conn.commit()

print("Data inserted successfully!")

# Displaying records
cur.execute("SELECT * FROM users")
result = cur.fetchall()

print("\nUser Details:")

for row in result:
    print(row)

print("\nTotal users:", len(result))

conn.close()
